#!/usr/bin/env python3
"""Run the project's check on files changed during this session before the agent stops.

A repository opts in twice: it provides an executable `.agents/check` at its root, and
the user lists the repository's main checkout path in
`${XDG_CONFIG_HOME:-~/.config}/eric-skills/gate-repos` (one absolute path per line).
The second step exists because the hook runs with the user's permissions: a cloned
repository must not be able to run its own executable just because an agent edited a
file in it. Worktrees share their main checkout's entry.

The hook passes the changed paths as arguments and the session's base revision in
AGENT_GATE_BASE. "Changed" means added, modified or deleted relative to the commit that
was HEAD when the session started, so checkpoint commits made during the session are
still checked; files that already differed and were not touched after the session
started (another owner's dirty work) are left out.

A failing check blocks the stop (exit code 2, reason on stderr; Claude Code and Codex
both feed it back to the agent). Blocks are capped at MAX_BLOCKS per stop chain: a new
stop that is not a continuation of a blocked one starts again from zero, so a check the
agent cannot satisfy never traps it and never switches the gate off for later turns.

`agent_gate.py start` runs at session start and records when the session began.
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
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"


def _state_dir() -> Path:
    return Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local" / "state")) / "eric-skills" / "gate"


def _allowlist() -> Path:
    return Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "eric-skills" / "gate-repos"


def _state_path(session_id: str) -> Path:
    return _state_dir() / f"{re.sub(r'[^A-Za-z0-9_.-]', '_', session_id) or 'default'}.json"


def _load(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {}


def _save(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state))


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout


def trusted(root: Path) -> bool:
    """True when the user listed this repository's main checkout in the allowlist."""
    main = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()).parent
    try:
        listed = {Path(line.strip()).resolve() for line in _allowlist().read_text().splitlines() if line.strip()}
    except OSError:
        return False
    return main.resolve() in listed or root.resolve() in listed


def session_base(root: Path, since: float) -> str:
    """The commit that was HEAD when the session started, or the empty tree.

    Commit dates have one-second resolution, so step back a second: an earlier base
    only adds candidates, and the modification-time filter drops untouched ones.
    """
    base = _git(root, "rev-list", "-1", f"--before={int(since) - 1}", "HEAD").strip()
    return base or EMPTY_TREE


def changed_files(root: Path, base: str, since: float) -> list[str]:
    """Paths added, modified or deleted since `base` that this session touched."""
    changed: list[str] = []
    for line in _git(root, "diff", "--name-status", "--no-renames", base).splitlines():
        status, _, name = line.partition("\t")
        path = root / name
        if status == "D" or (path.is_file() and path.stat().st_mtime >= since):
            changed.append(name)
    for name in _git(root, "ls-files", "--others", "--exclude-standard").splitlines():
        path = root / name
        if path.is_file() and path.stat().st_mtime >= since:
            changed.append(name)
    return sorted(set(changed))


def gate(event: dict, now: float) -> tuple[int, str]:
    """Return (exit code, message). Exit 2 blocks the stop; the message is the reason."""
    state_path = _state_path(str(event.get("session_id") or "default"))
    state = _load(state_path)
    if "start" not in state:
        _save(state_path, {"start": now, "blocks": 0})
        return 0, ""
    try:
        root = Path(_git(Path(event.get("cwd") or "."), "rev-parse", "--show-toplevel").strip())
        check = root / ".agents" / "check"
        if not os.access(check, os.X_OK) or not trusted(root):
            return 0, ""
        base = session_base(root, state["start"])
        files = changed_files(root, base, state["start"])
    except (subprocess.CalledProcessError, OSError):
        return 0, ""
    if not files:
        return 0, ""
    continuing = bool(event.get("stop_hook_active"))
    blocks = state.get("blocks", 0) if continuing else 0
    if blocks >= MAX_BLOCKS:
        return 0, f"Project check still failing after {MAX_BLOCKS} rounds; stop allowed. Report the failures as open."
    try:
        result = subprocess.run(
            [str(check), *files], cwd=root, capture_output=True, text=True,
            timeout=CHECK_TIMEOUT_S, env={**os.environ, "AGENT_GATE_BASE": base},
        )
    except subprocess.TimeoutExpired:
        if continuing:
            return 0, f".agents/check timed out after {CHECK_TIMEOUT_S}s again; stop allowed."
        state["blocks"] = blocks + 1
        _save(state_path, state)
        return 2, (f".agents/check timed out after {CHECK_TIMEOUT_S}s. Run it yourself on the changed "
                   "files, or report the check as not run.")
    if result.returncode == 0:
        state["blocks"] = 0
        _save(state_path, state)
        return 0, ""
    state["blocks"] = blocks + 1
    _save(state_path, state)
    tail = "\n".join((result.stdout + result.stderr).strip().splitlines()[-OUTPUT_TAIL_LINES:])
    return 2, (
        f"Project check (.agents/check) failed on files changed this session "
        f"(round {state['blocks']} of {MAX_BLOCKS}):\n{tail}\n\n"
        "Fix these before finishing. If a failure is in a file you did not change, "
        "leave it and say so in your report."
    )


def main() -> int:
    """Hook entry point: `start` records the session start; otherwise gate the stop."""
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
