"""Check the plugin's SessionStart hooks for Claude Code and Codex.

The hooks inject hooks/session-primer.md as session context. These tests parse both
hook files, check that the Codex manifest points at its own file inside the plugin
root, and run the POSIX commands to confirm they print the primer unchanged.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PRIMER = REPO_ROOT / "hooks" / "session-primer.md"


def primer_handlers(path: Path) -> list[dict]:
    hooks = json.loads(path.read_text(encoding="utf-8"))["hooks"]["SessionStart"]
    return [h for group in hooks for h in group["hooks"] if "session-primer.md" in h["command"]]


class SessionStartHookTests(unittest.TestCase):
    def test_codex_manifest_points_to_its_own_hook_file_inside_root(self):
        manifest = json.loads((REPO_ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        hook_path = (REPO_ROOT / manifest["hooks"]).resolve()
        self.assertTrue(manifest["hooks"].startswith("./"))
        self.assertTrue(hook_path.is_relative_to(REPO_ROOT))
        self.assertEqual(hook_path.name, "codex-hooks.json")

    def test_both_hook_files_cover_startup_clear_and_compact(self):
        for name in ("hooks.json", "codex-hooks.json"):
            groups = json.loads((REPO_ROOT / "hooks" / name).read_text(encoding="utf-8"))["hooks"]["SessionStart"]
            matchers = {part for group in groups for part in group["matcher"].split("|")}
            self.assertEqual(matchers, {"startup", "clear", "compact"}, name)

    @unittest.skipUnless(shutil.which("bash"), "bash is required to run the hook command")
    def test_posix_commands_print_the_primer(self):
        expected = PRIMER.read_text(encoding="utf-8")
        cases = {
            "hooks.json": {"CLAUDE_PLUGIN_ROOT": str(REPO_ROOT)},
            "codex-hooks.json": {"PLUGIN_ROOT": str(REPO_ROOT)},
        }
        for name, env_vars in cases.items():
            handlers = primer_handlers(REPO_ROOT / "hooks" / name)
            self.assertEqual(len(handlers), 1, name)
            for handler in handlers:
                result = subprocess.run(
                    ["bash", "-c", handler["command"]],
                    cwd=os.path.expanduser("~"),
                    env={**os.environ, **env_vars},
                    capture_output=True,
                    text=True,
                    check=True,
                )
                self.assertEqual(result.stdout, expected, name)

    def test_primer_names_only_existing_skills(self):
        text = PRIMER.read_text(encoding="utf-8")
        skills = {p.name for p in (REPO_ROOT / "skills").iterdir() if p.is_dir()}
        named = set(re.findall(r"`([a-z0-9-]+)`", text))
        self.assertTrue(named, "primer should name skills")
        self.assertLessEqual(named, skills)
        self.assertEqual(skills - named, set(), "every skill should appear in the primer")


if __name__ == "__main__":
    unittest.main()
