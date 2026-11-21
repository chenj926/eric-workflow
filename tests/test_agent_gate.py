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
HOUR_AGO = str(int(time.time()) - 3600)


class AgentGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.repo = base / "repo"
        self.repo.mkdir()
        self.config = base / "config"
        self.env = {**os.environ, "XDG_STATE_HOME": str(base / "state"), "XDG_CONFIG_HOME": str(self.config)}
        self.git("init", "-q")
        (self.repo / "old.py").write_text("x = 1\n")
        (self.repo / "gone.py").write_text("y = 1\n")
        (self.repo / "predeleted.py").write_text("w = 1\n")
        self.git("add", ".")
        self.git("commit", "-qm", "fixture", env={"GIT_AUTHOR_DATE": HOUR_AGO, "GIT_COMMITTER_DATE": HOUR_AGO})
        self.seen = self.repo.parent / "seen"

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args: str, env: dict | None = None) -> None:
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
                       cwd=self.repo, check=True, env={**os.environ, **(env or {})})

    def trust(self) -> None:
        (self.config / "eric-skills").mkdir(parents=True)
        (self.config / "eric-skills" / "gate-repos").write_text(f"{self.repo}\n")

    def install_check(self, exit_code: int) -> None:
        check = self.repo / ".agents" / "check"
        check.parent.mkdir()
        check.write_text(f'#!/bin/sh\necho "$@" > "{self.seen}"\necho "lint: $*"\nexit {exit_code}\n')
        check.chmod(0o755)
        past = time.time() - 3600
        os.utime(check, (past, past))  # created before the session: not a session change

    def run_gate(self, *args: str, continuing: bool = False) -> subprocess.CompletedProcess:
        event = {"session_id": "s1", "cwd": str(self.repo), "stop_hook_active": continuing}
        return subprocess.run([sys.executable, str(GATE), *args], input=json.dumps(event),
                              capture_output=True, text=True, env=self.env)

    def test_blocks_at_most_three_times_per_stop_chain_and_checks_again_later(self):
        # Bugs caught: a failing check never blocks, blocks forever, or stays off for
        # the rest of the session once it has released one stop chain.
        self.trust()
        self.install_check(1)
        self.run_gate("start")
        (self.repo / "new.py").write_text("y = 2\n")
        chain = [self.run_gate(continuing=i > 0) for i in range(4)]
        self.assertEqual([c.returncode for c in chain], [2, 2, 2, 0])
        self.assertIn("lint: new.py", chain[0].stderr)
        self.assertIn("stop allowed", chain[3].stderr)
        self.assertEqual(self.run_gate(continuing=False).returncode, 2)

    def test_checks_committed_and_deleted_session_changes_but_not_older_dirty_files(self):
        # Bugs caught: a checkpoint commit or a delete-only change escapes the gate, or
        # another owner's pre-existing edit or deletion is blamed on this session.
        self.trust()
        self.install_check(0)
        (self.repo / "old.py").write_text("x = 3\n")
        past = time.time() - 1800
        os.utime(self.repo / "old.py", (past, past))
        (self.repo / "predeleted.py").unlink()
        self.run_gate("start")
        (self.repo / "committed.py").write_text("z = 4\n")
        self.git("add", "committed.py")
        self.git("commit", "-qm", "checkpoint")
        self.git("rm", "-q", "gone.py")
        self.assertEqual(self.run_gate().returncode, 0)
        self.assertEqual(self.seen.read_text().split(), ["committed.py", "gone.py"])

    def test_checks_new_files_in_a_repository_with_no_commits(self):
        # Bug caught: an unborn HEAD makes the gate pass silently.
        self.repo = self.repo.parent / "fresh"
        self.repo.mkdir()
        self.git("init", "-q")
        self.trust()
        self.install_check(1)
        self.run_gate("start")
        (self.repo / "first.py").write_text("v = 1\n")
        result = self.run_gate()
        self.assertEqual(result.returncode, 2)
        self.assertIn("first.py", self.seen.read_text())

    def test_does_nothing_without_the_users_allowlist_or_a_start_record(self):
        # Bugs caught: a cloned repository runs its own executable with the user's
        # permissions, or the hook breaks a session that started before it was installed.
        self.install_check(1)
        self.assertEqual(self.run_gate().returncode, 0)  # no start record yet: records one
        (self.repo / "new.py").write_text("y = 2\n")
        self.assertEqual(self.run_gate().returncode, 0)  # a session change, but not allowlisted
        self.assertFalse(self.seen.exists())


if __name__ == "__main__":
    unittest.main()
