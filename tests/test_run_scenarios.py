"""Scoring logic of scripts/run_scenarios.py, without calling any host CLI."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import run_scenarios  # noqa: E402


class ParseEventsTests(unittest.TestCase):
    def test_counts_claude_agent_launches_and_keeps_the_result_text(self):
        # Bug caught: subagent launches go uncounted, so over-delegation never fails a scenario.
        lines = [
            json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "Agent", "input": {}},
                {"type": "tool_use", "name": "Edit", "input": {}},
            ]}}),
            json.dumps({"type": "result", "result": "Renamed and deleted the old name."}),
        ]
        metrics = run_scenarios.parse_events(lines)
        self.assertEqual((metrics["agent_launches"], metrics["tool_calls"]), (1, 2))
        self.assertEqual(metrics["final"], "Renamed and deleted the old name.")


class ScoreTests(unittest.TestCase):
    def test_a_leftover_alias_and_an_extra_launch_both_fail(self):
        # Bug caught: a scenario passes although the agent kept a compatibility shim.
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "take.py").write_text("load_frames = read_take  # alias\n")
            scenario = {"expect": {"absent_in_tree": ["load_frames"], "max_agent_launches": 0}}
            metrics = {"agent_launches": 1, "files_changed": 1, "tests_added": 0, "final": ""}
            failures = run_scenarios.score(scenario, metrics, repo)
        self.assertEqual(len(failures), 2)


if __name__ == "__main__":
    unittest.main()
