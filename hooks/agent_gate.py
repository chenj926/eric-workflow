#!/usr/bin/env python3
"""Run the project's check on files changed during this session before the agent stops.

A project opts in by providing an executable `.agents/check` at its repository root.
The hook calls it with the changed files as arguments; the check decides which of them
it inspects. A failing check blocks the stop (exit code 2, reason on stderr, which both
Claude Code and Codex feed back to the agent) for at most MAX_BLOCKS rounds per
session, after which the stop is allowed so a check the agent cannot satisfy never
traps it.

`agent_gate.py start` runs at session start and records when the session began, so
"changed during this session" means files that differ from HEAD and were modified
after that time. Without a start record the hook records one and lets this stop pass.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

MAX_BLOCKS = 3
CHECK_TIMEOUT_S = 300
OUTPUT_TAIL_LINES = 60


def _state_path(session_id: str) -> Path:
    base = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local" / "state"))
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", session_id) or "default"
    return base / "eric-skills" / "gate" / f"{safe}.json"


def _load(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {}


def _save(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state))


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=True
    ).stdout


def changed_files(root: Path, since: float) -> list[str]:
    """Files that differ from HEAD (tracked or untracked) and were modified after `since`."""
    names = set(_git(root, "diff", "--name-only", "HEAD").splitlines())
    names |= set(_git(root, "ls-files", "--others", "--exclude-standard").splitlines())
    recent = []
    for name in sorted(names):
        path = root / name
        if path.is_file() and path.stat().st_mtime >= since:
            recent.append(name)
    return recent


def gate(event: dict, now: float) -> tuple[int, str]:
    """Return (exit code, message). Exit 2 blocks the stop; the message is the reason."""
    session = str(event.get("session_id") or "default")
    state_path = _state_path(session)
    state = _load(state_path)
    if "start" not in state:
        _save(state_path, {"start": now, "blocks": 0})
        return 0, ""
    try:
        root = Path(_git(Path(event.get("cwd") or "."), "rev-parse", "--show-toplevel").strip())
    except (subprocess.CalledProcessError, OSError):
        return 0, ""
    check = root / ".agents" / "check"
    if not os.access(check, os.X_OK):
        return 0, ""
    files = changed_files(root, state["start"])
    if not files:
        return 0, ""
    if state.get("blocks", 0) >= MAX_BLOCKS:
        return 0, (
            f"Project check still failing after {MAX_BLOCKS} rounds; "
            "stop allowed. Report the failures as open."
        )
    try:
        result = subprocess.run(
            [str(check), *files], cwd=root, capture_output=True, text=True,
            timeout=CHECK_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        return 0, f".agents/check timed out after {CHECK_TIMEOUT_S}s; stop allowed."
    if result.returncode == 0:
        state["blocks"] = 0
        _save(state_path, state)
        return 0, ""
    state["blocks"] = state.get("blocks", 0) + 1
    _save(state_path, state)
    tail = "\n".join((result.stdout + result.stderr).strip().splitlines()[-OUTPUT_TAIL_LINES:])
    return 2, (
        f"Project check (.agents/check) failed on files changed this session "
        f"(round {state['blocks']} of {MAX_BLOCKS}):\n{tail}\n\n"
        "Fix these before finishing. If a failure is in a file you did not change, "
        "leave it and say so in your report."
    )


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except ValueError:
        event = {}
    if sys.argv[1:] == ["start"]:
        path = _state_path(str(event.get("session_id") or "default"))
        if "start" not in _load(path):
            _save(path, {"start": time.time(), "blocks": 0})
        return 0
    code, message = gate(event, time.time())
    if message:
        print(message, file=sys.stderr)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
