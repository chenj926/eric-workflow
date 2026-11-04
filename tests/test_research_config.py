# Adapted from the personal research-workflow fork.
# Copyright (c) 2026 Humanive; see ../LICENSES/MIT-Humanive.txt.

import copy
import io
import json
import os
import shutil
import subprocess
import sys
import unittest
import uuid
from pathlib import Path
from types import TracebackType
from typing import Any, cast
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "deep-research-planning" / "scripts"))

import config as workflow_config  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[1]


class WorkspaceTemporaryDirectory:
    """Create an ordinary-ACL scratch directory under the writable workspace."""

    path: Path

    def __enter__(self) -> Path:
        self.path = REPO_ROOT / f".workflow_config_test_{uuid.uuid4().hex}"
        self.path.mkdir()
        return self.path

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool:
        if self.path.resolve().parent != REPO_ROOT.resolve():
            raise RuntimeError("scratch path escaped the workspace")
        shutil.rmtree(self.path)
        return False


def temp_directory() -> WorkspaceTemporaryDirectory:
    return WorkspaceTemporaryDirectory()


def ready_config() -> dict[str, Any]:
    # Generic tests retain a legacy explicit profile against a small runtime.
    # This fixture stays dynamic so tests can inject invalid JSON values.
    config = copy.deepcopy(cast(dict[str, Any], workflow_config.DEFAULT_CONFIG))
    config["workflow"].update(
        max_iterations=8,
        max_agent_calls=11,
        acceptance_criteria=["all required checks pass", "reviewer confirms evidence"],
    )
    config["agents"]["profiles"]["evaluate"].update(
        model="recommended_evaluator", reasoning_effort="high"
    )
    return config


def automatic_config() -> dict[str, Any]:
    config = ready_config()
    config["agents"]["profiles"]["evaluate"].update(model="auto", reasoning_effort="auto")
    return config


def runtime_descriptor() -> dict[str, Any]:
    return {
        "host": "synthetic-test-host",
        "models": [
            {"id": "sol-v2", "reasoning_efforts": ["low", "high"]},
            {"id": "model-b", "reasoning_efforts": []},
        ],
        "aliases": {
            "latest_available_sol": "sol-v2",
            "recommended_evaluator": "sol-v2",
        },
        "capabilities": {
            "fresh_context": True,
            "independent_agents": True,
            "max_concurrent_agents": 3,
            "max_delegation_depth": 1,
        },
    }


def routing_runtime_descriptor() -> dict[str, Any]:
    # Invented IDs and catalog evidence exercise routing without asserting availability.
    return {
        "host": "fictional-routing-test-host",
        "models": [
            {"id": "fictional-simple-alpha", "reasoning_efforts": ["max"]},
            {"id": "fictional-complex-beta", "reasoning_efforts": ["max"]},
            {"id": "fictional-complex-gamma", "reasoning_efforts": ["xhigh"]},
        ],
        "aliases": {
            "latest_luna": "fictional-simple-alpha",
            "latest_terra": "fictional-complex-beta",
            "latest_sol": "fictional-complex-gamma",
        },
        "capabilities": {
            "fresh_context": True,
            "independent_agents": True,
            "max_concurrent_agents": 3,
            "max_delegation_depth": 1,
        },
    }


def output_value(root: object, *keys: str) -> object:
    current = root
    for key in keys:
        if not isinstance(current, dict):
            raise AssertionError(f"expected object while looking up {key!r}")
        raw_mapping = cast(dict[object, object], current)
        if any(not isinstance(item, str) for item in raw_mapping):
            raise AssertionError("output object contains a non-string key")
        mapping = cast(dict[str, object], raw_mapping)
        if key not in mapping:
            raise AssertionError(f"output object is missing {key!r}")
        current = mapping[key]
    return current


def output_object(root: object, *keys: str) -> dict[str, object]:
    value = output_value(root, *keys)
    if not isinstance(value, dict):
        raise AssertionError(f"expected object at {'.'.join(keys)}")
    raw_mapping = cast(dict[object, object], value)
    if any(not isinstance(key, str) for key in raw_mapping):
        raise AssertionError("output object contains a non-string key")
    return cast(dict[str, object], raw_mapping)


class ConfigFileTests(unittest.TestCase):
    def test_init_writes_default_and_refuses_to_overwrite(self):
        with temp_directory() as temporary:
            target = Path(temporary) / "workflow.json"
            workflow_config.init_config(target)
            self.assertEqual(workflow_config.load_json(target), workflow_config.DEFAULT_CONFIG)
            before = target.read_bytes()
            with self.assertRaisesRegex(workflow_config.ConfigError, "refusing to overwrite"):
                workflow_config.init_config(target)
            self.assertEqual(target.read_bytes(), before)

    def test_load_accepts_utf8_and_optional_bom(self):
        with temp_directory() as temporary:
            target = Path(temporary) / "config.json"
            payload = json.dumps(ready_config(), ensure_ascii=False).encode("utf-8")
            target.write_bytes(b"\xef\xbb\xbf" + payload)
            self.assertEqual(workflow_config.load_json(target), ready_config())

    def test_load_rejects_malformed_json_and_duplicate_keys_at_any_depth(self):
        with temp_directory() as temporary:
            target = Path(temporary) / "config.json"
            target.write_text('{"version": 1,', encoding="utf-8")
            with self.assertRaisesRegex(workflow_config.ConfigError, "invalid JSON"):
                workflow_config.load_json(target)
            target.write_text('{"outer":{"same":1,"same":2}}', encoding="utf-8")
            with self.assertRaisesRegex(workflow_config.ConfigError, "duplicate JSON object key"):
                workflow_config.load_json(target)


class ConfigValidationTests(unittest.TestCase):
    def test_default_template_validates_with_auto_fields(self):
        template = workflow_config.load_json(workflow_config.DEFAULT_CONFIG_PATH)
        self.assertEqual(template, workflow_config.DEFAULT_CONFIG)
        self.assertEqual(template["agents"]["profiles"]["evaluate"]["model"], "auto")
        self.assertEqual(template["agents"]["profiles"]["evaluate"]["reasoning_effort"], "auto")
        workflow_config.validate_config(workflow_config.DEFAULT_CONFIG)

    def test_light_preset_validates_and_keeps_independent_evaluation(self):
        light_path = Path(workflow_config.DEFAULT_CONFIG_PATH).with_name("workflow.light.json")
        light = workflow_config.load_json(light_path)
        workflow_config.validate_config(light)
        self.assertEqual(light["workflow"]["min_iterations"], 1)
        self.assertIn("evaluate", light["agents"]["required_roles_per_iteration"])
        self.assertTrue(light["agents"]["independence"]["evaluate_fresh_context"])

    def test_rejects_unknown_keys_and_boolean_in_integer_fields(self):
        config = ready_config()
        config["workflow"]["max_iteratons"] = 8
        with self.assertRaisesRegex(workflow_config.ConfigError, "unknown key"):
            workflow_config.validate_config(config)
        config = ready_config()
        config["workflow"]["min_iterations"] = True
        with self.assertRaisesRegex(workflow_config.ConfigError, "positive integer"):
            workflow_config.validate_config(config)
        config = ready_config()
        config["version"] = 1.0
        with self.assertRaisesRegex(workflow_config.ConfigError, "integer 1"):
            workflow_config.validate_config(config)

    def test_rejects_invalid_bounds_and_acceptance_criteria(self):
        config = ready_config()
        config["workflow"]["max_iterations"] = 4
        with self.assertRaisesRegex(workflow_config.ConfigError, "at least"):
            workflow_config.validate_config(config)
        config = ready_config()
        config["workflow"]["acceptance_criteria"] = ["same", "same"]
        with self.assertRaisesRegex(workflow_config.ConfigError, "duplicates"):
            workflow_config.validate_config(config)
        config = ready_config()
        config["agents"]["delegation"]["max_depth"] = -1
        with self.assertRaisesRegex(workflow_config.ConfigError, "nonnegative integer"):
            workflow_config.validate_config(config)

    def test_rejects_empty_profile_fields_and_broken_invariants(self):
        config = ready_config()
        config["agents"]["profiles"]["evaluate"]["model"] = "  "
        with self.assertRaisesRegex(workflow_config.ConfigError, "nonempty string"):
            workflow_config.validate_config(config)
        config = ready_config()
        config["agents"]["independence"]["evaluate_cannot_review_own_work"] = False
        with self.assertRaisesRegex(workflow_config.ConfigError, "must be true"):
            workflow_config.validate_config(config)
        config = ready_config()
        config["agents"]["required_roles_per_iteration"] = ["explore"]
        with self.assertRaisesRegex(workflow_config.ConfigError, "include 'evaluate'"):
            workflow_config.validate_config(config)

    def test_evaluate_profile_requires_all_base_runtime_fields(self):
        for field in workflow_config.PROFILE_KEYS:
            config = ready_config()
            del config["agents"]["profiles"]["evaluate"][field]
            with self.subTest(field=field):
                with self.assertRaisesRegex(workflow_config.ConfigError, "missing required key"):
                    workflow_config.validate_config(config)

    def test_shared_task_budget_must_be_true(self):
        config = ready_config()
        config["agents"]["delegation"]["shared_task_budget"] = False
        with self.assertRaisesRegex(workflow_config.ConfigError, "shared_task_budget must be true"):
            workflow_config.validate_config(config)

    def test_configured_concurrency_must_be_positive_integer_or_runtime_available(self):
        config = ready_config()
        config["agents"]["delegation"]["concurrency"] = 0
        with self.assertRaisesRegex(workflow_config.ConfigError, "positive integer"):
            workflow_config.validate_config(config)
        config["agents"]["delegation"]["concurrency"] = True
        with self.assertRaisesRegex(workflow_config.ConfigError, "positive integer"):
            workflow_config.validate_config(config)


class ConfigResolutionTests(unittest.TestCase):
    def test_automatic_complex_default_prefers_supported_terra_then_sol(self):
        config = automatic_config()
        runtime = routing_runtime_descriptor()
        output = workflow_config.resolve_config(config, runtime)
        profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-beta", "max"))

        runtime["models"][1]["reasoning_efforts"] = ["high", "auto"]
        output = workflow_config.resolve_config(config, runtime)
        profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-gamma", "xhigh"))

        del runtime["aliases"]["latest_terra"]
        output = workflow_config.resolve_config(config, runtime)
        self.assertEqual(output_value(output, "resolution", "roles", "evaluate", "resolved_profile", "model"), "fictional-complex-gamma")

        runtime["models"][2]["reasoning_efforts"] = ["high"]
        with self.assertRaisesRegex(workflow_config.ConfigError, "latest_terra/max.*latest_sol/xhigh.*neither"):
            workflow_config.resolve_config(config, runtime)

    def test_auto_effort_uses_declared_family_for_aliases_and_concrete_ids(self):
        for alias, model_id, effort in (
            ("latest_luna", "fictional-simple-alpha", "max"),
            ("latest_terra", "fictional-complex-beta", "max"),
            ("latest_sol", "fictional-complex-gamma", "xhigh"),
        ):
            for model in (alias, model_id):
                with self.subTest(model=model):
                    config = automatic_config()
                    config["agents"]["profiles"]["evaluate"]["model"] = model
                    output = workflow_config.resolve_config(config, routing_runtime_descriptor())
                    profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
                    self.assertEqual((profile["model"], profile["reasoning_effort"]), (model_id, effort))

        config = automatic_config()
        config["agents"]["profiles"]["evaluate"]["model"] = "recommended_evaluator"
        runtime = routing_runtime_descriptor()
        runtime["aliases"]["recommended_evaluator"] = "fictional-complex-gamma"
        profile = output_object(
            workflow_config.resolve_config(config, runtime),
            "resolution", "roles", "evaluate", "resolved_profile",
        )
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-gamma", "xhigh"))

    def test_auto_effort_fails_for_unknown_or_unsupported_family(self):
        config = automatic_config()
        runtime = routing_runtime_descriptor()
        config["agents"]["profiles"]["evaluate"]["model"] = "fictional-simple-alpha"
        del runtime["aliases"]["latest_luna"]
        with self.assertRaisesRegex(workflow_config.ConfigError, "cannot determine the family.*explicit reasoning effort"):
            workflow_config.resolve_config(config, runtime)

        # A model ID that happens to look like an alias does not declare a family.
        runtime["models"][0]["id"] = "latest_luna"
        config["agents"]["profiles"]["evaluate"]["model"] = "latest_luna"
        with self.assertRaisesRegex(workflow_config.ConfigError, "cannot determine the family"):
            workflow_config.resolve_config(config, runtime)

        runtime = routing_runtime_descriptor()
        runtime["models"][2]["reasoning_efforts"] = ["high"]
        config["agents"]["profiles"]["evaluate"]["model"] = "latest_sol"
        with self.assertRaisesRegex(workflow_config.ConfigError, "xhigh.*unsupported.*fictional-complex-gamma"):
            workflow_config.resolve_config(config, runtime)

    def test_runtime_rejects_canonical_family_aliases_targeting_the_same_model(self):
        for first, second in (
            ("latest_luna", "latest_terra"),
            ("latest_luna", "latest_sol"),
            ("latest_terra", "latest_sol"),
        ):
            runtime = routing_runtime_descriptor()
            model_id = runtime["aliases"][first]
            runtime["aliases"][second] = model_id
            # Exercise auto model selection as well as both alias and concrete-ID
            # requests. Luna and Terra remain conflicting even though both use max.
            for model in ("auto", first, second, model_id):
                with self.subTest(first=first, second=second, model=model):
                    config = automatic_config()
                    config["agents"]["profiles"]["evaluate"]["model"] = model
                    with self.assertRaisesRegex(
                        workflow_config.ConfigError,
                        f"conflicting family aliases.*{first}.*{second}.*same model.*distinct model IDs",
                    ):
                        workflow_config.resolve_config(config, runtime)

    def test_noncanonical_alias_can_share_a_canonical_family_target(self):
        runtime = routing_runtime_descriptor()
        runtime["aliases"]["recommended_evaluator"] = runtime["aliases"]["latest_terra"]
        config = automatic_config()
        for model in ("auto", "latest_terra", "recommended_evaluator", "fictional-complex-beta"):
            with self.subTest(model=model):
                config["agents"]["profiles"]["evaluate"]["model"] = model
                output = workflow_config.resolve_config(config, runtime)
                profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
                self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-beta", "max"))

    def test_selected_simple_profile_inherits_automatic_effort(self):
        config = automatic_config()
        config["agents"]["profiles"]["explore"] = {"model": "latest_luna"}
        output = workflow_config.resolve_config(config, routing_runtime_descriptor(), ["explore"])
        profile = output_object(output, "resolution", "roles", "explore", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-simple-alpha", "max"))

    def test_dispatch_model_override_is_role_local_and_reverts_on_next_resolution(self):
        config = ready_config()
        config["agents"]["profiles"]["evaluate"].update(model="latest_sol", reasoning_effort="xhigh")
        runtime = routing_runtime_descriptor()
        overrides = {"explore": {"model": "latest_luna"}}
        before = copy.deepcopy((config, runtime, overrides))
        output = workflow_config.resolve_config(config, runtime, ["explore"], dispatch_overrides=overrides)
        profile = output_object(output, "resolution", "roles", "explore", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-simple-alpha", "max"))
        self.assertEqual(output_value(output, "resolution", "dispatch_overrides"), overrides)
        self.assertEqual((config, runtime, overrides), before)

        output = workflow_config.resolve_config(config, runtime, ["explore"])
        profile = output_object(output, "resolution", "roles", "explore", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-gamma", "xhigh"))
        self.assertEqual(output_value(output, "resolution", "dispatch_overrides"), {})

        output = workflow_config.resolve_config(
            config, runtime, ["explore"], dispatch_overrides={"evaluate": {"model": "latest_luna"}}
        )
        self.assertEqual(output_value(output, "resolution", "roles", "evaluate", "resolved_profile", "model"), "fictional-simple-alpha")
        self.assertEqual(output_value(output, "resolution", "roles", "explore", "resolved_profile", "model"), "fictional-complex-gamma")

    def test_dispatch_explicit_effort_wins_and_null_remains_supported(self):
        config = automatic_config()
        runtime = routing_runtime_descriptor()
        runtime["models"][2]["reasoning_efforts"].append("high")
        output = workflow_config.resolve_config(
            config, runtime, dispatch_overrides={"evaluate": {"model": "latest_sol", "reasoning_effort": "high"}}
        )
        profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-gamma", "high"))
        output = workflow_config.resolve_config(
            config, runtime, dispatch_overrides={"evaluate": {"model": "latest_sol", "reasoning_effort": None}}
        )
        self.assertIsNone(output_value(output, "resolution", "roles", "evaluate", "resolved_profile", "reasoning_effort"))
        with self.assertRaisesRegex(workflow_config.ConfigError, "unsupported"):
            workflow_config.resolve_config(
                config, runtime, dispatch_overrides={"evaluate": {"model": "latest_sol", "reasoning_effort": "max"}}
            )

        # With an automatic model, an explicit effort selects an available complex
        # family that supports it instead of failing on the first candidate.
        output = workflow_config.resolve_config(
            config, runtime, dispatch_overrides={"evaluate": {"reasoning_effort": "xhigh"}}
        )
        profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-gamma", "xhigh"))
        with self.assertRaisesRegex(workflow_config.ConfigError, "ultra.*unsupported.*automatic complex models"):
            workflow_config.resolve_config(
                config, runtime, dispatch_overrides={"evaluate": {"reasoning_effort": "ultra"}}
            )

    def test_dispatch_overrides_reject_inactive_unknown_and_invalid_fields(self):
        config = automatic_config()
        runtime = routing_runtime_descriptor()
        for overrides, message in (
            ({"explore": {"model": "latest_luna"}}, "not selected"),
            ({"unknown": {}}, "unknown key"),
            ({"evaluate": {"effort": "max"}}, "unknown key"),
            ({"evaluate": {"model": ""}}, "nonempty string"),
            ({"evaluate": {"local_max_iterations": True}}, "positive integer"),
            ({"evaluate": []}, "must be an object"),
            ([], "must be an object"),
        ):
            with self.subTest(overrides=overrides):
                with self.assertRaisesRegex(workflow_config.ConfigError, message):
                    workflow_config.resolve_config(config, runtime, dispatch_overrides=overrides)

    def test_complex_profiles_resolve_either_supported_family_and_effort(self):
        for alias, effort, expected in (
            ("latest_terra", "max", "fictional-complex-beta"),
            ("latest_sol", "xhigh", "fictional-complex-gamma"),
        ):
            with self.subTest(alias=alias, effort=effort):
                config = ready_config()
                config["agents"]["profiles"]["evaluate"].update(model=alias, reasoning_effort=effort)
                output = workflow_config.resolve_config(config, routing_runtime_descriptor())
                profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
                self.assertEqual((profile["model"], profile["reasoning_effort"]), (expected, effort))

    def test_simple_role_selects_its_own_pair_instead_of_inheriting_sol_effort(self):
        config = ready_config()
        config["agents"]["profiles"]["evaluate"].update(model="latest_sol", reasoning_effort="xhigh")
        config["agents"]["profiles"]["explore"] = {"model": "latest_luna", "reasoning_effort": "max"}
        runtime = routing_runtime_descriptor()
        output = workflow_config.resolve_config(config, runtime, ["explore"])
        profile = output_object(output, "resolution", "roles", "explore", "resolved_profile")
        self.assertEqual(
            (profile["model"], profile["reasoning_effort"]), ("fictional-simple-alpha", "max")
        )

        del config["agents"]["profiles"]["explore"]["reasoning_effort"]
        with self.assertRaisesRegex(workflow_config.ConfigError, "xhigh.*unsupported.*fictional-simple-alpha"):
            workflow_config.resolve_config(config, runtime, ["explore"])

    def test_sol_max_override_preserves_the_task_xhigh_default(self):
        config = automatic_config()
        config["agents"]["profiles"]["evaluate"]["model"] = "latest_sol"
        runtime = routing_runtime_descriptor()
        runtime["models"][2]["reasoning_efforts"].append("max")
        before = copy.deepcopy(config)

        output = workflow_config.resolve_config(
            config, runtime, dispatch_overrides={"evaluate": {"reasoning_effort": "max"}}
        )
        profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-gamma", "max"))
        self.assertEqual(config, before)

        output = workflow_config.resolve_config(config, runtime)
        profile = output_object(output, "resolution", "roles", "evaluate", "resolved_profile")
        self.assertEqual((profile["model"], profile["reasoning_effort"]), ("fictional-complex-gamma", "xhigh"))

        runtime["models"][2]["reasoning_efforts"].remove("max")
        with self.assertRaisesRegex(workflow_config.ConfigError, "max.*unsupported"):
            workflow_config.resolve_config(
                config, runtime, dispatch_overrides={"evaluate": {"reasoning_effort": "max"}}
            )

    def test_resolves_exact_alias_and_field_by_field_inheritance(self):
        config = ready_config()
        config["agents"]["profiles"]["explore"] = {
            "model": "model-b",
            "reasoning_effort": None,
        }
        output = workflow_config.resolve_config(config, runtime_descriptor(), ["explore"])
        roles = output_object(output, "resolution", "roles")
        self.assertEqual(list(roles), ["evaluate", "explore"])
        self.assertEqual(output_value(roles, "evaluate", "resolved_profile", "model"), "sol-v2")
        self.assertEqual(output_object(roles, "explore", "effective_profile"), {
            "model": "model-b",
            "reasoning_effort": None,
            "local_max_iterations": 2,
        })
        self.assertEqual(output_object(roles, "explore", "resolved_profile"), {
            "model": "model-b",
            "reasoning_effort": None,
            "local_max_iterations": 2,
        })
        self.assertEqual(output_value(output, "resolution", "delegation", "effective_max_depth"), 1)
        self.assertEqual(output_value(output, "resolution", "delegation", "effective_max_concurrent_agents"), 3)
        self.assertEqual(output_value(output, "runtime_evidence", "host"), "synthetic-test-host")

    def test_required_roles_are_resolved_and_selected_roles_are_deduplicated(self):
        config = ready_config()
        config["agents"]["required_roles_per_iteration"] = ["evaluate", "reproduce"]
        config["agents"]["selectable_roles"] = ["explore"]
        output = workflow_config.resolve_config(config, runtime_descriptor(), ["explore"])
        self.assertEqual(list(output_object(output, "resolution", "roles")), ["evaluate", "reproduce", "explore"])
        output = workflow_config.resolve_config(config, runtime_descriptor(), ["reproduce", "explore"])
        self.assertEqual(list(output_object(output, "resolution", "roles")), ["evaluate", "reproduce", "explore"])
        with self.assertRaisesRegex(workflow_config.ConfigError, "neither required nor listed"):
            workflow_config.resolve_config(config, runtime_descriptor(), ["implement"])

    def test_unset_optional_effort_inherits_evaluate_effort(self):
        config = ready_config()
        config["agents"]["profiles"]["explore"] = {"model": "sol-v2"}
        output = workflow_config.resolve_config(config, runtime_descriptor(), ["explore"])
        self.assertEqual(output_value(output, "resolution", "roles", "explore", "effective_profile", "reasoning_effort"), "high")
        self.assertEqual(output_value(output, "resolution", "roles", "explore", "resolved_profile", "reasoning_effort"), "high")

    def test_explicit_null_effort_skips_effort_capability_check(self):
        config = ready_config()
        config["agents"]["profiles"]["evaluate"]["reasoning_effort"] = None
        runtime = runtime_descriptor()
        runtime["models"][0]["reasoning_efforts"] = []
        output = workflow_config.resolve_config(config, runtime)
        self.assertIsNone(output_value(output, "resolution", "roles", "evaluate", "resolved_profile", "reasoning_effort"))

    def test_default_resolution_ignores_unselected_optional_profiles(self):
        config = ready_config()
        config["agents"]["profiles"]["implement"] = {"model": "not-installed"}
        output = workflow_config.resolve_config(config, runtime_descriptor())
        self.assertEqual(list(output_object(output, "resolution", "roles")), ["evaluate"])
        with self.assertRaisesRegex(workflow_config.ConfigError, "unavailable"):
            workflow_config.resolve_config(config, runtime_descriptor(), ["implement"])

    def test_rejects_unresolved_auto_bounds_and_insufficient_shared_call_budget(self):
        config = ready_config()
        config["workflow"]["max_agent_calls"] = "auto"
        with self.assertRaisesRegex(workflow_config.ConfigError, "max_agent_calls is 'auto'"):
            workflow_config.resolve_config(config, runtime_descriptor())
        config = ready_config()
        config["workflow"]["max_iterations"] = "auto"
        with self.assertRaisesRegex(workflow_config.ConfigError, "max_iterations is 'auto'"):
            workflow_config.resolve_config(config, runtime_descriptor())
        config = ready_config()
        config["workflow"]["max_agent_calls"] = 4
        with self.assertRaisesRegex(workflow_config.ConfigError, "at least workflow.min_iterations"):
            workflow_config.resolve_config(config, runtime_descriptor())
        config = ready_config()
        config["workflow"]["acceptance_criteria"] = "auto"
        with self.assertRaisesRegex(workflow_config.ConfigError, "acceptance_criteria is 'auto'"):
            workflow_config.resolve_config(config, runtime_descriptor())

    def test_shared_call_budget_caps_reported_concurrency(self):
        config = ready_config()
        config["workflow"]["max_agent_calls"] = 5
        runtime = runtime_descriptor()
        runtime["capabilities"]["max_concurrent_agents"] = 20
        output = workflow_config.resolve_config(config, runtime)
        self.assertEqual(
            output_value(output, "resolution", "delegation", "effective_max_concurrent_agents"), 5
        )

    def test_call_budget_must_cover_additional_required_roles(self):
        config = ready_config()
        config["agents"]["required_roles_per_iteration"].append("reproduce")
        config["workflow"]["max_agent_calls"] = 5
        with self.assertRaisesRegex(workflow_config.ConfigError, "cannot cover all required roles"):
            workflow_config.resolve_config(config, runtime_descriptor())

    def test_configured_concurrency_caps_runtime_and_call_budgets(self):
        config = ready_config()
        config["agents"]["delegation"]["concurrency"] = 2
        runtime = runtime_descriptor()
        runtime["capabilities"]["max_concurrent_agents"] = 4
        output = workflow_config.resolve_config(config, runtime)
        delegation = output_object(output, "resolution", "delegation")
        self.assertEqual(delegation["configured_concurrency"], 2)
        self.assertEqual(delegation["effective_max_concurrent_agents"], 2)

        config["agents"]["delegation"]["concurrency"] = 20
        config["workflow"]["max_agent_calls"] = 5
        output = workflow_config.resolve_config(config, runtime)
        self.assertEqual(output_value(output, "resolution", "delegation", "effective_max_concurrent_agents"), 4)

        runtime["capabilities"]["max_concurrent_agents"] = 30
        output = workflow_config.resolve_config(config, runtime)
        self.assertEqual(output_value(output, "resolution", "delegation", "effective_max_concurrent_agents"), 5)

    def test_resolve_rejects_zero_effective_delegation_depth(self):
        config = ready_config()
        config["agents"]["delegation"]["max_depth"] = 0
        with self.assertRaisesRegex(workflow_config.ConfigError, "effective delegation depth must be at least 1"):
            workflow_config.resolve_config(config, runtime_descriptor())

        config = ready_config()
        runtime = runtime_descriptor()
        runtime["capabilities"]["max_delegation_depth"] = 0
        with self.assertRaisesRegex(workflow_config.ConfigError, "effective delegation depth must be at least 1"):
            workflow_config.resolve_config(config, runtime)

    def test_rejects_unsupported_alias_and_effort_without_fallback(self):
        config = ready_config()
        config["agents"]["profiles"]["evaluate"]["model"] = "latest_available_sol"
        runtime = runtime_descriptor()
        runtime["aliases"] = {}
        with self.assertRaisesRegex(workflow_config.ConfigError, "provide an exact runtime alias"):
            workflow_config.resolve_config(config, runtime)
        config = ready_config()
        config["agents"]["profiles"]["evaluate"]["reasoning_effort"] = "max"
        with self.assertRaisesRegex(workflow_config.ConfigError, "unsupported"):
            workflow_config.resolve_config(config, runtime_descriptor())

    def test_fails_if_runtime_cannot_provide_independent_fresh_evaluation(self):
        config = ready_config()
        runtime = runtime_descriptor()
        runtime["capabilities"]["fresh_context"] = False
        with self.assertRaisesRegex(workflow_config.ConfigError, "fresh-context support"):
            workflow_config.resolve_config(config, runtime)
        runtime = runtime_descriptor()
        runtime["capabilities"]["independent_agents"] = False
        with self.assertRaisesRegex(workflow_config.ConfigError, "cannot fall back to self-review"):
            workflow_config.resolve_config(config, runtime)

    def test_rejects_malformed_runtime_and_bad_runtime_limits(self):
        config = ready_config()
        runtime = runtime_descriptor()
        runtime["capabilities"]["max_concurrent_agents"] = True
        with self.assertRaisesRegex(workflow_config.ConfigError, "positive integer"):
            workflow_config.resolve_config(config, runtime)
        runtime = runtime_descriptor()
        runtime["aliases"]["broken"] = "missing-id"
        with self.assertRaisesRegex(workflow_config.ConfigError, "points to unavailable"):
            workflow_config.resolve_config(config, runtime)
        runtime = runtime_descriptor()
        runtime["unexpected"] = "typo"
        with self.assertRaisesRegex(workflow_config.ConfigError, "unknown key"):
            workflow_config.resolve_config(config, runtime)


class CommandLineTests(unittest.TestCase):
    def test_cli_applies_json_overrides_for_one_resolution(self):
        with temp_directory() as temporary:
            config_path = temporary / "config.json"
            runtime_path = temporary / "runtime.json"
            override_path = temporary / "overrides.json"
            config = automatic_config()
            runtime = routing_runtime_descriptor()
            overrides = {"explore": {"model": "latest_luna", "local_max_iterations": 3}}
            config_path.write_text(json.dumps(config), encoding="utf-8")
            runtime_path.write_text(json.dumps(runtime), encoding="utf-8")
            override_path.write_text(json.dumps(overrides), encoding="utf-8")
            command = [
                sys.executable, str(Path(workflow_config.__file__)), "resolve", str(config_path),
                "--runtime", str(runtime_path), "--roles", "explore", "--overrides", str(override_path),
            ]
            result = subprocess.run(command, capture_output=True, encoding="utf-8", check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            output = json.loads(result.stdout)
            self.assertEqual(output["resolution"]["dispatch_overrides"], overrides)
            profile = output["resolution"]["roles"]["explore"]["resolved_profile"]
            self.assertEqual(
                (profile["model"], profile["reasoning_effort"], profile["local_max_iterations"]),
                ("fictional-simple-alpha", "max", 3),
            )
            self.assertEqual(json.loads(config_path.read_text(encoding="utf-8")), config)
            self.assertEqual(json.loads(runtime_path.read_text(encoding="utf-8")), runtime)

            # The same JSON is rejected if its role is not selected, not ignored.
            command.remove("--roles")
            command.remove("explore")
            result = subprocess.run(command, capture_output=True, encoding="utf-8", check=False)
            self.assertEqual(result.returncode, 2)
            self.assertIn("not selected", result.stderr)

            override_path.write_text("null", encoding="utf-8")
            result = subprocess.run(command, capture_output=True, encoding="utf-8", check=False)
            self.assertEqual(result.returncode, 2)
            self.assertIn("dispatch_overrides must be an object", result.stderr)

    def test_cli_preserves_non_english_criteria_with_legacy_console_encoding(self):
        with temp_directory() as temporary:
            config_path = temporary / "config.json"
            runtime_path = temporary / "runtime.json"
            config = ready_config()
            config["workflow"]["acceptance_criteria"] = ["\u7814\u7a76\u8ba1\u5212\u6709\u8bc1\u636e\u652f\u6301"]
            config_path.write_text(json.dumps(config, ensure_ascii=False), encoding="utf-8")
            runtime_path.write_text(json.dumps(runtime_descriptor()), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(Path(workflow_config.__file__)), "resolve",
                 str(config_path), "--runtime", str(runtime_path)],
                env={**os.environ, "PYTHONIOENCODING": "cp1252"},
                capture_output=True, encoding="utf-8", check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["resolution"]["workflow"]["acceptance_criteria"],
                             config["workflow"]["acceptance_criteria"])

    def test_init_validate_and_resolve_commands(self):
        with temp_directory() as temporary:
            root = Path(temporary)
            config_path = root / "workflow.json"
            runtime_path = root / "runtime.json"
            stdout = io.StringIO()
            with patch("sys.stdout", stdout):
                self.assertEqual(workflow_config.main(["init", str(config_path)]), 0)
            self.assertIn("initialized", stdout.getvalue())

            stdout = io.StringIO()
            with patch("sys.stdout", stdout):
                self.assertEqual(workflow_config.main(["validate", str(config_path)]), 0)
            self.assertEqual(stdout.getvalue().strip(), "valid")

            config_path.write_text(json.dumps(ready_config()), encoding="utf-8")
            runtime_path.write_text(json.dumps(runtime_descriptor()), encoding="utf-8")
            stdout = io.StringIO()
            with patch("sys.stdout", stdout):
                self.assertEqual(
                    workflow_config.main(
                        ["resolve", str(config_path), "--runtime", str(runtime_path)]
                    ),
                    0,
                )
            self.assertEqual(json.loads(stdout.getvalue())["resolution"]["workflow"]["max_agent_calls"], 11)


if __name__ == "__main__":
    unittest.main()
