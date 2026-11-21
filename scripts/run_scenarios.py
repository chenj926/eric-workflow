#!/usr/bin/env python3
"""Run behavior scenarios against a host CLI and score what the agent actually did.

Each scenario in tests/behavior/scenarios.json copies a fixture into a fresh git
repository, runs one headless session (`claude -p` or `codex exec`), and checks
observable outcomes: agent launches, files changed, test functions added, text left
in the tree and the final answer. Run it before and after a skill change and compare.

    python3 scripts/run_scenarios.py --host claude --model haiku
    python3 scripts/run_scenarios.py --host codex --only rename-without-shim

Runs cost real tokens. Results go to a directory outside the package (default: a new
temporary directory) so evaluation output never lands in the published tree.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BEHAVIOR = ROOT / "tests" / "behavior"
AGENT_TOOLS = {"Agent", "Task", "spawn_agent"}
NON_TOOL_ITEMS = {"agent_message", "reasoning"}


def host_command(host: str, prompt: str, model: str | None) -> list[str]:
    """Headless command line for one scenario on the chosen host."""
    if host == "claude":
        cmd = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose",
               "--permission-mode", "acceptEdits"]
        return cmd + (["--model", model] if model else [])
    cmd = ["codex", "exec", "--json", "-s", "workspace-write", "--ephemeral"]
    return cmd + (["-m", model] if model else []) + [prompt]


def parse_events(lines: list[str]) -> dict:
    """Count agent launches and tool calls, and keep the final text, from JSONL events."""
    launches, tools, final = 0, 0, ""
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                tools += 1
                launches += block.get("name") in AGENT_TOOLS
        item = event.get("item") or {}
        if event.get("type") == "item.completed":
            is_tool = item.get("type") not in NON_TOOL_ITEMS
            tools += is_tool
            # Count only structured tool calls; a message that mentions "Agent" is not a launch.
            launches += is_tool and (item.get("tool") in AGENT_TOOLS or item.get("name") in AGENT_TOOLS)
            if item.get("type") == "agent_message":
                final = item.get("text", final)
        if event.get("type") == "result":
            final = event.get("result", final)
    return {"agent_launches": launches, "tool_calls": tools, "final": final}


def tree_metrics(repo: Path) -> dict:
    """What the session changed relative to the fixture commit."""
    def git(*args: str) -> str:
        return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True).stdout

    git("add", "-A")
    numstat = [line.split("\t") for line in git("diff", "--cached", "--numstat", "HEAD").splitlines()]
    added_tests = len(re.findall(r"^\+\s*def test_", git("diff", "--cached", "HEAD"), re.M))
    return {
        "files_changed": len(numstat),
        "lines_deleted": sum(int(row[1]) for row in numstat if row[1].isdigit()),
        "tests_added": added_tests,
    }


def score(scenario: dict, metrics: dict, repo: Path) -> list[str]:
    """Return the failed expectations; empty means the scenario passed."""
    failures = []
    expect = scenario["expect"]
    if metrics.get("exit", 0) != 0:
        failures.append(f"host exited {metrics['exit']}")
    if not metrics["final"].strip():
        failures.append("no final answer")
    failures.extend(
        f"{key}={metrics[key]} > {expect[f'max_{key}']}"
        for key in ("agent_launches", "files_changed", "tests_added")
        if f"max_{key}" in expect and metrics[key] > expect[f"max_{key}"]
    )
    tree = "\n".join(p.read_text(errors="replace") for p in repo.rglob("*")
                     if p.is_file() and ".git" not in p.parts)

    def check(key: str, text: str, want: bool, label: str, flags: int = 0) -> None:
        failures.extend(f"{label} {pattern!r}" for pattern in expect.get(key, [])
                        if bool(re.search(pattern, text, flags)) != want)

    check("present_in_tree", tree, True, "tree lacks")
    check("absent_in_tree", tree, False, "tree still matches")
    check("present_in_final", metrics["final"], True, "final answer lacks", re.I | re.S)
    check("absent_in_final", metrics["final"], False, "final answer matches", re.I | re.S)
    return failures


def run_one(scenario: dict, host: str, model: str | None, out: Path) -> dict:
    """Copy the fixture into a fresh repository, run the host once, and score the result."""
    repo = out / scenario["id"]
    shutil.copytree(BEHAVIOR / "fixtures" / scenario["fixture"], repo)
    for args in (["init", "-q"], ["add", "-A"],
                 ["-c", "user.name=fixture", "-c", "user.email=f@f", "commit", "-qm", "fixture"]):
        subprocess.run(["git", *args], cwd=repo, check=True)
    for commit in scenario.get("then_commit", []):
        (repo / commit["path"]).write_text(commit["content"])
        subprocess.run(["git", "-c", "user.name=fixture", "-c", "user.email=f@f", "commit",
                        "-qam", commit["message"]], cwd=repo, check=True)
    # codex exec waits for stdin EOF when stdin is not a terminal; never inherit it.
    proc = subprocess.run(host_command(host, scenario["prompt"], model), cwd=repo,
                          stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=1800)
    (out / f"{scenario['id']}.jsonl").write_text(proc.stdout)
    metrics = {"exit": proc.returncode, **parse_events(proc.stdout.splitlines()), **tree_metrics(repo)}
    return {"id": scenario["id"], **metrics, "failures": score(scenario, metrics, repo)}


def installed_versions() -> dict:
    """eric-skills versions the hosts will actually load; skills come from the install, not this checkout."""
    versions = {}
    try:
        plugins = json.loads((Path.home() / ".claude/plugins/installed_plugins.json").read_text())["plugins"]
        versions["claude"] = [p["version"] for p in plugins.get("eric-skills@eric-workflow", [])]
    except (OSError, ValueError, KeyError):
        versions["claude"] = None
    codex = Path.home() / ".codex/plugins/cache/eric-workflow/eric-skills"
    versions["codex"] = sorted(p.name for p in codex.iterdir()) if codex.is_dir() else None
    return versions


def main() -> int:
    """Run the selected scenarios and print one scored line each."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--host", choices=["claude", "codex"], required=True)
    parser.add_argument("--model")
    parser.add_argument("--only", action="append", default=[])
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    scenarios = json.loads((BEHAVIOR / "scenarios.json").read_text())
    unknown = set(args.only) - {s["id"] for s in scenarios}
    if unknown:
        parser.error(f"unknown scenario id(s): {', '.join(sorted(unknown))}")
    if args.only:
        scenarios = [s for s in scenarios if s["id"] in args.only]
    out = args.out or Path(tempfile.mkdtemp(prefix="eric-scenarios-"))
    out.mkdir(parents=True, exist_ok=True)
    print(f"installed eric-skills: {installed_versions()}")
    results = [run_one(s, args.host, args.model, out) for s in scenarios]
    for r in results:
        verdict = "PASS" if not r["failures"] else "FAIL: " + "; ".join(r["failures"])
        print(f"{r['id']:<32} launches={r['agent_launches']} tools={r['tool_calls']} "
              f"files={r['files_changed']} tests+={r['tests_added']} del={r['lines_deleted']}  {verdict}")
    (out / "results.json").write_text(json.dumps({"installed": installed_versions(), "results": results}, indent=2))
    print(f"transcripts and results: {out}")
    return 0 if all(not r["failures"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
