"""Fail-closed behavior of presets/agents-check.py, the shared project gate."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PRESET = Path(__file__).resolve().parents[1] / "presets" / "agents-check.py"


class PresetCheckTests(unittest.TestCase):
    def test_a_missing_checker_fails_the_check_instead_of_passing(self):
        # Bug caught: a machine without ruff reports a clean check for any change.
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            (repo / ".agents").mkdir(parents=True)
            shutil.copy(PRESET, repo / ".agents" / "check")
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            (repo / "new.py").write_text("x = 1\n")
            git_dir = str(Path(shutil.which("git") or "/usr/bin/git").parent)
            env = {**os.environ, "HOME": tmp, "PATH": git_dir}
            result = subprocess.run([sys.executable, ".agents/check", "new.py"], cwd=repo,
                                    capture_output=True, text=True, env=env)
        self.assertEqual(result.returncode, 1)
        self.assertIn("ruff not found", result.stdout)


if __name__ == "__main__":
    unittest.main()
