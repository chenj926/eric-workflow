"""Behavior of hooks/agent_gate.py, the Stop hook that runs a project's .agents/check.

Each test builds a throwaway git repository and calls the gate the way a host would:
JSON event on stdin, exit code 2 plus stderr to block the stop.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

GATE = Path(__file__).resolve().parents[1] / "hooks" / "agent_gate.py"


class AgentGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.repo = base / "repo"
        self.repo.mkdir()
        self.env = {**os.environ, "XDG_STATE_HOME": str(base / "state")}
        for args in (["init", "-q"], ["config", "user.email", "t@t"], ["config", "user.name", "t"]):
            subprocess.run(["git", *args], cwd=self.repo, check=True)
        (self.repo / "old.py").write_text("x = 1\n")
        subprocess.run(["git", "add", "."], cwd=self.repo, check=True)
        subprocess.run(["git", "commit", "-qm", "init"], cwd=self.repo, check=True)

    def tearDown(self):
        self.tmp.cleanup()

    def run_gate(self, *args: str) -> subprocess.CompletedProcess:
        event = {"session_id": "s1", "cwd": str(self.repo)}
        return subprocess.run(
            [sys.executable, str(GATE), *args], input=json.dumps(event),
            capture_output=True, text=True, env=self.env,
        )

    def install_check(self, body: str) -> None:
        check = self.repo / ".agents" / "check"
        check.parent.mkdir()
        check.write_text("#!/bin/sh\n" + body)
        check.chmod(0o755)
        os.utime(check, (0, 0))  # created before the session: not a session change

    def test_blocks_with_check_output_and_releases_after_three_rounds(self):
        # Bug caught: a failing check never blocks, or blocks forever.
        self.install_check('echo "lint: $*"; exit 1\n')
        self.run_gate("start")
        (self.repo / "new.py").write_text("y = 2\n")
        codes = [self.run_gate() for _ in range(4)]
        self.assertEqual([c.returncode for c in codes], [2, 2, 2, 0])
        self.assertIn("lint: new.py", codes[0].stderr)
        self.assertIn("stop allowed", codes[3].stderr)

    def test_only_files_modified_after_session_start_are_checked(self):
        # Bug caught: the gate blocks on another owner's pre-existing dirty file.
        self.install_check('echo "$*" > "$HOME_OUT"; exit 0\n'.replace("$HOME_OUT", str(self.repo / "seen")))
        (self.repo / "old.py").write_text("x = 3\n")
        past = time.time() - 3600
        os.utime(self.repo / "old.py", (past, past))
        self.run_gate("start")
        (self.repo / "mine.py").write_text("z = 4\n")
        result = self.run_gate()
        self.assertEqual(result.returncode, 0)
        self.assertEqual((self.repo / "seen").read_text().split(), ["mine.py"])

    def test_passes_without_opt_in_or_start_record(self):
        # Bug caught: the hook breaks sessions in repos that never opted in.
        (self.repo / "new.py").write_text("y = 2\n")
        self.assertEqual(self.run_gate().returncode, 0)  # no start record yet
        self.assertEqual(self.run_gate().returncode, 0)  # no .agents/check


if __name__ == "__main__":
    unittest.main()
