#!/usr/bin/env python3
"""Project gate for agent changes (eric-skills preset; copy to <repo>/.agents/check).

Usage: .agents/check [FILE ...]          check the given files (default: everything changed)
       .agents/check --update-baseline   rewrite the basedpyright baseline after fixing or
                                         accepting errors

The eric-skills Stop hook calls this with the files changed during a session and sets
AGENT_GATE_BASE to the commit that was HEAD when the session started; by hand it
compares with HEAD. It fails when any of these report a problem:

1. ruff with .agents/ruff.toml, limited to lines changed since the base, so existing
   code is not blocked while every new or edited line meets the preset;
2. basedpyright over PYRIGHT_SCOPE, minus errors in .basedpyright/baseline.json, so a
   new error anywhere fails, including a call site the change broke in an untouched
   file or a deleted module;
3. the project's EXTRA_CHECKS.

A tool that cannot run (missing, bad config, crash, unparsable output) fails the check
instead of passing. basedpyright reads a temporary copy of the baseline, so a normal
run never writes the tracked file. Tools are found in the repository's .venv, the main
checkout's .venv (for worktrees), ~/.local/share/eric-skills/tools, then PATH.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# --- project settings ---------------------------------------------------------------
# Path prefixes basedpyright checks; () skips type checking.
PYRIGHT_SCOPE: tuple[str, ...] = ()
# Commands run when any Python file changed. A leading "python" means the project's
# interpreter.
EXTRA_CHECKS: tuple[tuple[str, ...], ...] = ()
# -------------------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".agents"
BASELINE = ROOT / ".basedpyright" / "baseline.json"
# A project whose pyproject.toml already has [tool.pyright] (read by Pylance) keeps the
# gate's stricter settings here; basedpyright rejects both tables in one pyproject.
PYRIGHT_CONFIG = ROOT / "basedpyright.json"
BASE = os.environ.get("AGENT_GATE_BASE", "HEAD")
SHARED_TOOLS = Path.home() / ".local" / "share" / "eric-skills" / "tools" / "bin"


class ToolFailure(Exception):
    """A checker could not produce a verdict; the check must fail, not pass."""


def git(*args: str) -> str:
    """Run git in the repository root and return its stdout; raise on failure."""
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def tool(name: str) -> str:
    """Path to a checker, searched in the project, main checkout, shared tools, then PATH."""
    main_checkout = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir").strip()).parent
    for directory in (ROOT / ".venv" / "bin", main_checkout / ".venv" / "bin", SHARED_TOOLS):
        if (directory / name).exists():
            return str(directory / name)
    found = shutil.which(name) or (sys.executable if name == "python" else None)
    if found is None:
        raise ToolFailure(f"{name} not found in .venv, {SHARED_TOOLS} or PATH")
    return found


def run_tool(args: list[str]) -> tuple[int, str]:
    """Run a checker; exit 0 means clean and 1 means findings, anything else is a failure."""
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if result.returncode not in (0, 1):
        raise ToolFailure(f"{Path(args[0]).name} exited {result.returncode}: {result.stderr.strip()[-2000:]}")
    return result.returncode, result.stdout


def changed_lines(path: str) -> set[int] | None:
    """Line numbers touched since BASE; None means the file is new since BASE."""
    if subprocess.run(["git", "cat-file", "-e", f"{BASE}:{path}"], cwd=ROOT, capture_output=True).returncode:
        return None
    lines: set[int] = set()
    for start, count in re.findall(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", git("diff", "-U0", BASE, "--", path), re.M):
        first, n = int(start), int(count or 1)
        lines.update(range(first, first + n))
    return lines


def run_ruff(files: list[str]) -> list[str]:
    """Ruff findings on lines changed since BASE (all lines of new files)."""
    code, out = run_tool([tool("ruff"), "check", "--config", str(AGENTS / "ruff.toml"), "--output-format", "json", *files])
    try:
        items = json.loads(out or "[]")
    except ValueError as error:
        raise ToolFailure(f"ruff output is not JSON: {error}") from error
    if code == 1 and not items:
        raise ToolFailure("ruff reported findings but printed none")
    problems = []
    for item in items:
        rel = str(Path(item["filename"]).resolve().relative_to(ROOT))
        touched = changed_lines(rel)
        row = item["location"]["row"]
        if touched is None or row in touched:
            problems.append(f"{rel}:{row}: {item['code']} {item['message']}")
    return problems


def pyright_command() -> list[str]:
    """basedpyright with the project's gate config when it has a separate one."""
    command = [tool("basedpyright")]
    return [*command, "-p", str(PYRIGHT_CONFIG)] if PYRIGHT_CONFIG.exists() else command


def run_pyright() -> list[str]:
    """basedpyright errors not recorded in the baseline."""
    with tempfile.TemporaryDirectory() as tmp:
        args = [*pyright_command(), "--outputjson"]
        if BASELINE.exists():
            # basedpyright prunes fixed errors from the baseline it reads, so give it a copy.
            copy = Path(tmp) / "baseline.json"
            shutil.copyfile(BASELINE, copy)
            args += ["--baselinefile", str(copy)]
        _, out = run_tool(args)
    try:
        report = json.loads(out)
    except ValueError as error:
        raise ToolFailure(f"basedpyright output is not JSON: {error}") from error
    return [
        f"{Path(d['file']).relative_to(ROOT)}:{d['range']['start']['line'] + 1}: "
        f"{d.get('rule', 'pyright')} {d['message'].splitlines()[0]}"
        for d in report["generalDiagnostics"] if d["severity"] == "error"
    ]


def run_extra(command: tuple[str, ...]) -> list[str]:
    """Output lines of a failing project command; empty when it succeeds."""
    args = [tool("python"), *command[1:]] if command[0] == "python" else list(command)
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if result.returncode == 0:
        return []
    output = (result.stdout + result.stderr).strip().splitlines()
    return output[-40:] or [f"{' '.join(command)} exited {result.returncode} with no output"]


def main(argv: list[str]) -> int:
    """Run every check on the changed files; 0 means clean, 1 means findings or a failure."""
    try:
        if argv == ["--update-baseline"]:
            run_tool([*pyright_command(), "--writebaseline"])
            print(f"Rewrote {BASELINE.relative_to(ROOT)}")
            return 0
        files = argv or sorted(set(git("diff", "--name-only", BASE).splitlines())
                               | set(git("ls-files", "--others", "--exclude-standard").splitlines()))
        py = [f for f in files if f.endswith(".py")]
        existing = [f for f in py if (ROOT / f).is_file()]
        sections: dict[str, list[str]] = {}
        if existing:
            sections["ruff (changed lines)"] = run_ruff(existing)
        if PYRIGHT_SCOPE and any(f.startswith(PYRIGHT_SCOPE) for f in py):
            sections["basedpyright (new errors)"] = run_pyright()
        if py:
            for command in EXTRA_CHECKS:
                sections[" ".join(command)] = run_extra(command)
    except ToolFailure as failure:
        print(f"== check could not run: {failure}")
        return 1
    failed = False
    for name, problems in sections.items():
        if problems:
            failed = True
            print(f"== {name}: {len(problems)}")
            print("\n".join(problems[:40]))
            if len(problems) > 40:
                print(f"... {len(problems) - 40} more")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
