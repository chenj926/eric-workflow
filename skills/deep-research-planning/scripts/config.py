"""Configuration validation and model resolution for Deep Research & Planning.

CLI:
    python config.py init PATH
    python config.py validate PATH
    python config.py resolve PATH --runtime RUNTIME.json [--roles explore implement] [--overrides OVERRIDES.json]

``init`` creates a default template and refuses to overwrite. ``validate`` checks
the portable v1 contract, including cross-field invariants. ``resolve`` requires
concrete workflow bounds and host-supplied capability evidence, resolves exact
aliases and automatic family defaults to model IDs and efforts, and prints a
JSON descriptor. It never launches an agent, guesses which model an alias means,
or silently substitutes unsupported settings.

Python API:
    load_json(path) -> object
    validate_config(config) -> None
    resolve_config(config, runtime, roles=None, *, dispatch_overrides=None) -> descriptor
    init_config(path) -> None

Resolution output has ``config``, ``runtime_evidence``, and ``resolution`` keys.
The latter contains concrete workflow bounds, per-role requested/effective/
resolved profiles, and capability-bounded delegation settings. Runtime evidence
is limited to the caller-provided host/model/alias/capability descriptor; do not
put credentials or other secrets in that descriptor.
"""

from __future__ import annotations

import argparse
import io
import json
import sys
from pathlib import Path
from typing import TypeAlias, TypedDict, cast

ROLE_NAMES = ("evaluate", "explore", "implement", "reproduce")
OPTIONAL_ROLE_NAMES = ("explore", "implement", "reproduce")
PROFILE_KEYS = ("model", "reasoning_effort", "local_max_iterations")
FAMILY_DEFAULT_EFFORTS = {"latest_luna": "max", "latest_terra": "max", "latest_sol": "xhigh"}
COMPLEX_FAMILIES = ("latest_terra", "latest_sol")
JsonObject: TypeAlias = dict[str, object]


class RuntimeModel(TypedDict):
    id: str
    reasoning_efforts: list[str]


class RuntimeWorkflow(TypedDict):
    min_iterations: int
    max_iterations: int
    max_agent_calls: int
    acceptance_criteria: list[str]


class ConfigError(ValueError):
    """Invalid, unreadable, or unresolvable workflow configuration."""


def _no_duplicate_keys(pairs: list[tuple[str, object]]) -> JsonObject:
    result: JsonObject = {}
    for key, value in pairs:
        if key in result:
            raise ConfigError(f"duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def _reject_json_constant(value: str) -> None:
    raise ConfigError(f"non-standard JSON constant is not allowed: {value}")


def load_json(path: str | Path) -> object:
    """Read strict UTF-8 JSON, accepting an optional UTF-8 BOM."""
    source = Path(path)
    try:
        raw = source.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        raise ConfigError(f"cannot read {source}: {exc}") from exc
    try:
        return cast(
            object,
            json.loads(
                raw,
                object_pairs_hook=_no_duplicate_keys,
                parse_constant=_reject_json_constant,
            ),
        )
    except ConfigError:
        raise
    except json.JSONDecodeError as exc:
        raise ConfigError(
            f"invalid JSON in {source} at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ) from exc


DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[1] / "assets" / "workflow.default.json"
def _object(
    value: object, path: str, required: set[str], allowed: set[str] | None = None
) -> JsonObject:
    if not isinstance(value, dict):
        raise ConfigError(f"{path} must be an object")
    raw_mapping = cast(dict[object, object], value)
    if any(not isinstance(key, str) for key in raw_mapping):
        raise ConfigError(f"{path} object keys must be strings")
    mapping = cast(JsonObject, raw_mapping)
    missing = required - mapping.keys()
    if missing:
        raise ConfigError(f"{path} is missing required key(s): {', '.join(sorted(missing))}")
    unknown = mapping.keys() - (required if allowed is None else allowed)
    if unknown:
        raise ConfigError(f"{path} has unknown key(s): {', '.join(sorted(unknown))}")
    return mapping


DEFAULT_CONFIG = _object(load_json(DEFAULT_CONFIG_PATH), "default config", {"version", "workflow", "agents"})


def _string(value: object, path: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ConfigError(f"{path} must be a nonempty string")
    return value


def _integer(value: object, path: str, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        qualifier = "positive" if minimum == 1 else "nonnegative"
        raise ConfigError(f"{path} must be a {qualifier} integer")
    return value


def _boolean(value: object, path: str) -> bool:
    if not isinstance(value, bool):
        raise ConfigError(f"{path} must be a boolean")
    return value


def _string_list(value: object, path: str, *, nonempty: bool) -> list[str]:
    if not isinstance(value, list):
        raise ConfigError(f"{path} must be an array of strings")
    if nonempty and not value:
        raise ConfigError(f"{path} must contain at least one string")
    strings = [
        _string(item, f"{path}[{index}]")
        for index, item in enumerate(cast(list[object], value))
    ]
    if len(strings) != len(set(strings)):
        raise ConfigError(f"{path} must not contain duplicates")
    return strings


def _objects(value: object, path: str, keys: set[str]) -> list[JsonObject]:
    if not isinstance(value, list):
        raise ConfigError(f"{path} must be an array")
    return [_object(item, f"{path}[{index}]", keys) for index, item in enumerate(cast(list[object], value))]


def _string_mapping(value: object, path: str) -> dict[str, str]:
    if not isinstance(value, dict):
        raise ConfigError(f"{path} must be an object mapping strings to strings")
    result: dict[str, str] = {}
    for key, item in cast(dict[object, object], value).items():
        string_key = _string(key, f"{path} key")
        result[string_key] = _string(item, f"{path}.{string_key}")
    return result


def _validate_profile(value: object, path: str, *, required: set[str]) -> JsonObject:
    profile = _object(value, path, required, set(PROFILE_KEYS))
    for key, field_value in profile.items():
        field_path = f"{path}.{key}"
        if key == "model":
            _string(field_value, field_path)
        elif key == "reasoning_effort":
            if field_value is not None:
                _string(field_value, field_path)
        elif key == "local_max_iterations":
            _integer(field_value, field_path, 1)
    return profile


def validate_config(config: object) -> None:
    """Validate the v1 configuration structure and cross-field invariants."""
    root = _object(config, "config", {"version", "workflow", "agents"})
    if isinstance(root["version"], bool) or not isinstance(root["version"], int) or root["version"] != 1:
        raise ConfigError("version must be integer 1")

    workflow = _object(
        root["workflow"],
        "workflow",
        {"min_iterations", "max_iterations", "max_agent_calls", "acceptance_criteria"},
    )
    minimum = _integer(workflow["min_iterations"], "workflow.min_iterations", 1)
    maximum = workflow["max_iterations"]
    if maximum != "auto":
        maximum = _integer(maximum, "workflow.max_iterations", 1)
        if maximum < minimum:
            raise ConfigError("workflow.max_iterations must be at least workflow.min_iterations")
    max_calls = workflow["max_agent_calls"]
    if max_calls != "auto":
        _integer(max_calls, "workflow.max_agent_calls", 1)
    criteria = workflow["acceptance_criteria"]
    if criteria != "auto":
        _string_list(criteria, "workflow.acceptance_criteria", nonempty=True)

    agents = _object(
        root["agents"],
        "agents",
        {
            "required_roles_per_iteration",
            "selectable_roles",
            "auto_select_roles",
            "profiles",
            "inherit_unset_from",
            "delegation",
            "independence",
        },
    )
    required_roles = _string_list(
        agents["required_roles_per_iteration"], "agents.required_roles_per_iteration", nonempty=True
    )
    if any(role not in ROLE_NAMES for role in required_roles):
        raise ConfigError(f"agents.required_roles_per_iteration roles must be from: {', '.join(ROLE_NAMES)}")
    if "evaluate" not in required_roles:
        raise ConfigError("agents.required_roles_per_iteration must include 'evaluate' in v1")
    selectable = _string_list(agents["selectable_roles"], "agents.selectable_roles", nonempty=False)
    if any(role not in OPTIONAL_ROLE_NAMES for role in selectable):
        raise ConfigError(f"agents.selectable_roles roles must be from: {', '.join(OPTIONAL_ROLE_NAMES)}")
    _boolean(agents["auto_select_roles"], "agents.auto_select_roles")
    if agents["inherit_unset_from"] != "evaluate":
        raise ConfigError("agents.inherit_unset_from must be 'evaluate'")

    profiles = _object(agents["profiles"], "agents.profiles", set(ROLE_NAMES))
    for role in ROLE_NAMES:
        required_profile_fields: set[str] = set(PROFILE_KEYS) if role == "evaluate" else set()
        _validate_profile(
            profiles[role], f"agents.profiles.{role}", required=required_profile_fields
        )

    delegation = _object(
        agents["delegation"],
        "agents.delegation",
        {"max_depth", "shared_task_budget", "concurrency"},
    )
    _integer(delegation["max_depth"], "agents.delegation.max_depth", 0)
    if delegation["shared_task_budget"] is not True:
        raise ConfigError("agents.delegation.shared_task_budget must be true in v1")
    concurrency = delegation["concurrency"]
    if concurrency != "runtime_available":
        _integer(concurrency, "agents.delegation.concurrency", 1)

    independence = _object(
        agents["independence"],
        "agents.independence",
        {
            "evaluate_fresh_context",
            "evaluate_cannot_review_own_work",
            "preserve_required_facts",
        },
    )
    for key in (
        "evaluate_fresh_context",
        "evaluate_cannot_review_own_work",
        "preserve_required_facts",
    ):
        if _boolean(independence[key], f"agents.independence.{key}") is not True:
            raise ConfigError(f"agents.independence.{key} must be true in v1")


def _validate_runtime(
    runtime: object,
) -> tuple[JsonObject, dict[str, RuntimeModel], dict[str, str], JsonObject]:
    root = _object(runtime, "runtime", {"host", "models", "aliases", "capabilities"})
    _string(root["host"], "runtime.host")
    models: dict[str, RuntimeModel] = {}
    for index, model in enumerate(_objects(root["models"], "runtime.models", {"id", "reasoning_efforts"})):
        path = f"runtime.models[{index}]"
        model_id = _string(model["id"], f"{path}.id")
        efforts = _string_list(model["reasoning_efforts"], f"{path}.reasoning_efforts", nonempty=False)
        if model_id in models:
            raise ConfigError(f"runtime.models contains duplicate model id {model_id!r}")
        models[model_id] = {"id": model_id, "reasoning_efforts": efforts}

    aliases = _string_mapping(root["aliases"], "runtime.aliases")
    for alias, target in aliases.items():
        if alias in models:
            raise ConfigError(f"runtime alias {alias!r} conflicts with a concrete model id")
        if target not in models:
            raise ConfigError(f"runtime alias {alias!r} points to unavailable model id {target!r}")
    family_by_model: dict[str, str] = {}
    for family in FAMILY_DEFAULT_EFFORTS:
        target = aliases.get(family)
        if target is not None:
            previous_family = family_by_model.get(target)
            if previous_family is not None:
                raise ConfigError(
                    f"conflicting family aliases {previous_family!r} and {family!r} identify "
                    f"the same model {target!r}; canonical family aliases must map to distinct model IDs"
                )
            family_by_model[target] = family

    capabilities = _object(
        root["capabilities"],
        "runtime.capabilities",
        {
            "fresh_context",
            "independent_agents",
            "max_concurrent_agents",
            "max_delegation_depth",
        },
    )
    _boolean(capabilities["fresh_context"], "runtime.capabilities.fresh_context")
    _boolean(capabilities["independent_agents"], "runtime.capabilities.independent_agents")
    _integer(capabilities["max_concurrent_agents"], "runtime.capabilities.max_concurrent_agents", 1)
    _integer(capabilities["max_delegation_depth"], "runtime.capabilities.max_delegation_depth", 0)
    return root, models, aliases, capabilities


def _runtime_ready_workflow(workflow: JsonObject) -> RuntimeWorkflow:
    # Structural checks are owned by validate_config; this is the readiness gate.
    minimum = _integer(workflow["min_iterations"], "workflow.min_iterations", 1)
    maximum_value = workflow["max_iterations"]
    if maximum_value == "auto":
        raise ConfigError("workflow.max_iterations is 'auto'; set a concrete value before resolving")
    maximum = _integer(maximum_value, "workflow.max_iterations", 1)
    max_calls_value = workflow["max_agent_calls"]
    if max_calls_value == "auto":
        raise ConfigError("workflow.max_agent_calls is 'auto'; set a finite value before resolving")
    max_calls = _integer(max_calls_value, "workflow.max_agent_calls", 1)
    if maximum < minimum:
        raise ConfigError("workflow.max_iterations must be at least workflow.min_iterations")
    if max_calls < minimum:
        raise ConfigError("workflow.max_agent_calls must be at least workflow.min_iterations")
    criteria_value = workflow["acceptance_criteria"]
    if criteria_value == "auto":
        raise ConfigError("workflow.acceptance_criteria is 'auto'; record distinct criteria before resolving")
    criteria = _string_list(criteria_value, "workflow.acceptance_criteria", nonempty=True)
    return {
        "min_iterations": minimum,
        "max_iterations": maximum,
        "max_agent_calls": max_calls,
        "acceptance_criteria": criteria,
    }


def _automatic_model(
    role: str, models: dict[str, RuntimeModel], aliases: dict[str, str], effort_value: object
) -> tuple[str, str]:
    """Resolve the bounded-work default; the primary selects other task routes.

    This helper has no task semantics or cost model. Long-horizon coupled work
    selects latest_sol and its justified effort in a profile or dispatch override.
    """
    has_complex_pair = False
    for family in COMPLEX_FAMILIES:
        model_id = aliases.get(family)
        effort = FAMILY_DEFAULT_EFFORTS[family]
        if model_id is not None and effort in models[model_id]["reasoning_efforts"]:
            has_complex_pair = True
            if effort_value in ("auto", None) or effort_value in models[model_id]["reasoning_efforts"]:
                return model_id, effort
    if has_complex_pair:
        raise ConfigError(
            f"reasoning effort {effort_value!r} for role {role!r} is unsupported by the available "
            "automatic complex models; select a supported model and effort"
        )
    raise ConfigError(
        f"automatic model for role {role!r} requires a supported latest_terra/max "
        "or latest_sol/xhigh pair in runtime.aliases and runtime.models; neither pair is available"
    )


def _automatic_effort(requested_model: str, model_id: str, role: str, aliases: dict[str, str]) -> str:
    """Infer the family effort from declared alias targets, never from an ID's spelling."""
    for family, effort in FAMILY_DEFAULT_EFFORTS.items():
        if aliases.get(family) == model_id:
            return effort
    raise ConfigError(
        f"cannot determine the family for model {requested_model!r} in role {role!r}; "
        "declare its concrete ID using a latest_luna, latest_terra, or latest_sol runtime alias, "
        "or set a supported explicit reasoning effort"
    )


def resolve_config(
    config: object,
    runtime: object,
    roles: list[str] | tuple[str, ...] | None = None,
    *,
    dispatch_overrides: object | None = None,
) -> JsonObject:
    """Resolve selected profiles and optional role-local overrides against runtime evidence."""
    validate_config(config)
    config_root = _object(config, "config", {"version", "workflow", "agents"})
    workflow_config = _object(
        config_root["workflow"],
        "workflow",
        {"min_iterations", "max_iterations", "max_agent_calls", "acceptance_criteria"},
    )
    workflow = _runtime_ready_workflow(workflow_config)
    runtime_root, models, aliases, capabilities = _validate_runtime(runtime)
    if not _boolean(capabilities["fresh_context"], "runtime.capabilities.fresh_context"):
        raise ConfigError("runtime lacks fresh-context support required for independent evaluation")
    if not _boolean(capabilities["independent_agents"], "runtime.capabilities.independent_agents"):
        raise ConfigError("runtime lacks independent-agent support; evaluation cannot fall back to self-review")

    agents = _object(
        config_root["agents"],
        "agents",
        {
            "required_roles_per_iteration",
            "selectable_roles",
            "auto_select_roles",
            "profiles",
            "inherit_unset_from",
            "delegation",
            "independence",
        },
    )
    required_roles = _string_list(
        agents["required_roles_per_iteration"], "agents.required_roles_per_iteration", nonempty=True
    )
    selectable_roles = _string_list(agents["selectable_roles"], "agents.selectable_roles", nonempty=False)
    minimum_calls = workflow["min_iterations"] * len(required_roles)
    if workflow["max_agent_calls"] < minimum_calls:
        raise ConfigError("workflow.max_agent_calls cannot cover all required roles across minimum iterations")
    selected_optional = [] if roles is None else list(roles)
    seen: set[str] = set()
    permitted_roles = set(required_roles) | set(selectable_roles)
    for role in selected_optional:
        _string(role, "--roles entry")
        if role in seen:
            raise ConfigError(f"--roles contains duplicate role {role!r}")
        seen.add(role)
        if role not in permitted_roles:
            raise ConfigError(f"role {role!r} is neither required nor listed in agents.selectable_roles")
    selected_roles = ["evaluate"]
    selected_roles.extend(role for role in required_roles if role != "evaluate")
    selected_roles.extend(role for role in selected_optional if role not in selected_roles)
    raw_overrides = _object(
        {} if dispatch_overrides is None else dispatch_overrides,
        "dispatch_overrides",
        set(),
        set(ROLE_NAMES),
    )
    overrides: dict[str, JsonObject] = {}
    for role, value in raw_overrides.items():
        if role not in selected_roles:
            raise ConfigError(f"dispatch override for role {role!r} is not selected")
        profile = _validate_profile(value, f"dispatch_overrides.{role}", required=set())
        overrides[role] = dict(profile)
    profiles = _object(agents["profiles"], "agents.profiles", set(ROLE_NAMES))
    base = _object(profiles["evaluate"], "agents.profiles.evaluate", set(PROFILE_KEYS))
    resolved_roles: dict[str, object] = {}
    for role in selected_roles:
        requested = _object(profiles[role], f"agents.profiles.{role}", set(), set(PROFILE_KEYS))
        effective = {**base, **requested}
        override = overrides.get(role, {})
        if "model" in override and "reasoning_effort" not in override:
            # An invocation's model choice must not carry a different family's inherited effort.
            effective["reasoning_effort"] = "auto"
        effective.update(override)
        requested_model = _string(effective["model"], f"agents.profiles.{role}.model")
        effort_value = effective["reasoning_effort"]
        automatic_model_effort: str | None = None
        if requested_model == "auto":
            model_id, automatic_model_effort = _automatic_model(role, models, aliases, effort_value)
        elif requested_model in models:
            model_id = requested_model
        elif requested_model in aliases:
            model_id = aliases[requested_model]
        else:
            raise ConfigError(
                f"model {requested_model!r} for role {role!r} is unavailable; provide an exact runtime alias or concrete model id"
            )
        if effort_value == "auto":
            effort: str | None = automatic_model_effort or _automatic_effort(
                requested_model, model_id, role, aliases
            )
        else:
            effort = None if effort_value is None else _string(
                effort_value, f"agents.profiles.{role}.reasoning_effort"
            )
        if effort is not None and effort not in models[model_id]["reasoning_efforts"]:
            raise ConfigError(
                f"reasoning effort {effort!r} for role {role!r} is unsupported by runtime model {model_id!r}"
            )
        resolved_profile: JsonObject = {**effective, "model": model_id, "reasoning_effort": effort}
        resolved_roles[role] = {
            "requested_profile": dict(requested),
            "effective_profile": effective,
            "resolved_profile": resolved_profile,
        }

    delegation = _object(
        agents["delegation"],
        "agents.delegation",
        {"max_depth", "shared_task_budget", "concurrency"},
    )
    configured_max_depth = _integer(delegation["max_depth"], "agents.delegation.max_depth", 0)
    runtime_max_depth = _integer(capabilities["max_delegation_depth"], "runtime.capabilities.max_delegation_depth", 0)
    effective_max_depth = min(configured_max_depth, runtime_max_depth)
    if effective_max_depth < 1:
        raise ConfigError(
            "effective delegation depth must be at least 1 to provide the required independent evaluator"
        )
    configured_concurrency_value = delegation["concurrency"]
    runtime_concurrency = _integer(
        capabilities["max_concurrent_agents"], "runtime.capabilities.max_concurrent_agents", 1
    )
    configured_concurrency: int | str
    if configured_concurrency_value == "runtime_available":
        configured_concurrency = "runtime_available"
    else:
        configured_concurrency = _integer(
            configured_concurrency_value, "agents.delegation.concurrency", 1
        )
    configured_concurrency_cap = (
        runtime_concurrency if configured_concurrency == "runtime_available" else configured_concurrency
    )
    return {
        "config": config_root,
        "runtime_evidence": runtime_root,
        "resolution": {
            "workflow": workflow,
            "dispatch_overrides": overrides,
            "roles": resolved_roles,
            "delegation": {
                "shared_task_budget": delegation["shared_task_budget"],
                "configured_max_depth": configured_max_depth,
                "effective_max_depth": effective_max_depth,
                "configured_concurrency": configured_concurrency,
                "effective_max_concurrent_agents": min(
                    configured_concurrency_cap,
                    runtime_concurrency,
                    workflow["max_agent_calls"],
                ),
            },
        },
    }


def init_config(path: str | Path) -> None:
    """Write the canonical asset template with exclusive creation; preserve existing files."""
    target = Path(path)
    try:
        with target.open("x", encoding="utf-8", newline="\n") as stream:
            json.dump(load_json(DEFAULT_CONFIG_PATH), stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    except FileExistsError as exc:
        raise ConfigError(f"refusing to overwrite existing file: {target}") from exc
    except OSError as exc:
        raise ConfigError(f"cannot create {target}: {exc}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate or resolve a CogFree workflow config")
    subparsers = parser.add_subparsers(dest="command", required=True)
    init_parser = subparsers.add_parser("init", help="write a default config without overwriting")
    init_parser.add_argument("path")
    validate_parser = subparsers.add_parser("validate", help="validate a workflow config")
    validate_parser.add_argument("path")
    resolve_parser = subparsers.add_parser("resolve", help="resolve config against runtime evidence")
    resolve_parser.add_argument("path")
    resolve_parser.add_argument("--runtime", required=True, help="JSON runtime descriptor path")
    resolve_parser.add_argument("--roles", nargs="+", choices=OPTIONAL_ROLE_NAMES)
    resolve_parser.add_argument("--overrides", help="JSON role-profile overrides for this resolution")
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            init_config(args.path)
            print(f"initialized {args.path}")
            return 0
        config = load_json(args.path)
        if args.command == "validate":
            validate_config(config)
            print("valid")
            return 0
        runtime = load_json(args.runtime)
        dispatch_overrides = load_json(args.overrides) if args.overrides is not None else None
        if args.overrides is not None and dispatch_overrides is None:
            raise ConfigError("dispatch_overrides must be an object")
        output = resolve_config(config, runtime, args.roles, dispatch_overrides=dispatch_overrides)
        json.dump(output, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
        return 0
    except ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    # Windows redirected streams can otherwise use cp1252 for non-English tasks.
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")
    raise SystemExit(main())
