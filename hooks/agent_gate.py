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
was HEAD when the session started (recorded by `start`), so checkpoint commits made
during the session are still checked. Paths that already differed at session start
(another owner's dirty work) count only if they were modified again afterwards; a
deletion that predates the session never counts. If the changed files cannot be
determined, the stop is blocked once with the reason instead of passing silently.

A failing check blocks the stop (exit code 2, reason on stderr; Claude Code and Codex
both feed it back to the agent). Blocks are capped at MAX_BLOCKS per stop chain: a new
stop that is not a continuation of a blocked one starts again from zero, so a check the
agent cannot satisfy never traps it and never switches the gate off for later turns.

`agent_gate.py start` runs at session start and records the time, the HEAD of the
session's repository and the paths that already differed from it.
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
    """True when the user listed this repository (its main checkout or this worktree)."""
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()).resolve()
    try:
        listed = [Path(line.strip()).resolve() for line in _allowlist().read_text().splitlines() if line.strip()]
    except OSError:
        return False
    return any(common == entry / ".git" or root.resolve() == entry for entry in listed)


def _head(root: Path) -> str:
    """HEAD's commit, or the empty tree in a repository with no commits yet."""
    result = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=root, capture_output=True, text=True)
    return result.stdout.strip() or EMPTY_TREE


def _differing(root: Path, base: str) -> dict[str, str]:
    """Path -> status letter for every path that differs from `base`, untracked as 'A'."""
    paths = {}
    for line in _git(root, "diff", "--name-status", "--no-renames", base).splitlines():
        status, _, name = line.partition("\t")
        paths[name] = status
    for name in _git(root, "ls-files", "--others", "--exclude-standard").splitlines():
        paths[name] = "A"
    return paths


def snapshot(cwd: Path) -> dict:
    """Session-start record for the repository containing `cwd`, if any."""
    try:
        root = Path(_git(cwd, "rev-parse", "--show-toplevel").strip())
    except (subprocess.CalledProcessError, OSError):
        return {}
    head = _head(root)
    return {str(root): {"head": head, "dirty": sorted(_differing(root, head))}}


def session_base(root: Path, since: float) -> str:
    """Fallback base for a repository the session did not start in: last commit before it."""
    if _head(root) == EMPTY_TREE:
        return EMPTY_TREE
    base = _git(root, "rev-list", "-1", f"--before={int(since) - 1}", "HEAD").strip()
    return base or EMPTY_TREE


def changed_files(root: Path, base: str, since: float, preexisting: set[str]) -> list[str]:
    """Paths this session added, modified or deleted relative to `base`."""
    changed = []
    for name, status in _differing(root, base).items():
        path = root / name
        if status == "D":
            if name not in preexisting:
                changed.append(name)
        elif path.is_file() and path.stat().st_mtime >= since:
            changed.append(name)
    return sorted(changed)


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
    except (subprocess.CalledProcessError, OSError):
        return 0, ""  # not a repository the user opted in
    continuing = bool(event.get("stop_hook_active"))
    try:
        recorded = state.get("repos", {}).get(str(root))
        base = recorded["head"] if recorded else session_base(root, state["start"])
        files = changed_files(root, base, state["start"], set(recorded["dirty"]) if recorded else set())
    except (subprocess.CalledProcessError, OSError) as error:
        if continuing:
            return 0, ""
        return 2, (f"The project gate could not determine this session's changed files ({error}). "
                   "Run .agents/check yourself on the files you changed, or report it as not run.")
    if not files:
        return 0, ""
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
            _save(path, {"start": time.time(), "blocks": 0, "repos": snapshot(Path(event.get("cwd") or "."))})
        return 0
    code, message = gate(event, time.time())
    if message:
        print(message, file=sys.stderr)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
