#!/usr/bin/env python3
"""Check this collection's simple skill headers and local Markdown resources.

Entrypoints here deliberately use two unquoted, single-line scalar fields. This
checks that format; it is not a general YAML parser or a behavioral skill test.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


def check(root: Path) -> list[str]:
    errors: list[str] = []
    skills = root / "skills"
    if not skills.is_dir():
        return [f"Missing skill directory: {skills}"]
    entries = sorted(skills.iterdir())
    if not entries:
        errors.append("No skills found")
    for directory in entries:
        label = directory.relative_to(root)
        if directory.is_symlink() or not directory.is_dir():
            errors.append(f"{label}: expected a regular skill directory")
            continue
        entry = directory / "SKILL.md"
        if not entry.is_file():
            errors.append(f"{label}: missing SKILL.md")
            continue
        lines = entry.read_text(encoding="utf-8").splitlines()
        if (
            len(lines) < 5
            or lines[0] != "---"
            or lines[3] != "---"
            or lines[1] != f"name: {directory.name}"
            or not lines[2].startswith("description: ")
            or not lines[2][13:].strip()
        ):
            errors.append(f"{label}: expected name and description scalar header")
        elif ": " in lines[2][13:] or " #" in lines[2][13:]:
            # Hosts parse frontmatter as YAML; an unquoted ": " or " #" breaks it.
            errors.append(f"{label}: description contains ': ' or ' #', which breaks YAML parsing")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", directory.name):
            errors.append(f"{label}: invalid skill name")
        if len(directory.name) > 64:
            errors.append(f"{label}: skill name exceeds 64 characters")
        for path in directory.rglob("*"):
            if path.is_symlink():
                errors.append(f"{path.relative_to(root)}: symlink is not portable")

    # Check Markdown file links, including README and maintenance documents. No
    # network calls: external URL availability belongs to source verification.
    for page in sorted(root.rglob("*.md")):
        if any(part in {".git", ".work"} for part in page.relative_to(root).parts):
            continue
        for raw in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", page.read_text(encoding="utf-8")):
            target = raw.strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            linked = (page.parent / unquote(parsed.path)).resolve()
            relative_page = page.relative_to(root)
            if not linked.is_relative_to(root.resolve()):
                errors.append(f"{relative_page}: link leaves repository: {target}")
            elif not linked.exists():
                errors.append(f"{relative_page}: missing local target: {target}")
            if page.is_relative_to(skills):
                skill_root = skills / page.relative_to(skills).parts[0]
                if not linked.is_relative_to(skill_root.resolve()):
                    errors.append(f"{relative_page}: skill depends on external local file: {target}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    try:
        errors = check(root)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Package inspection failed: {error}", file=sys.stderr)
        return 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(list((root / 'skills').glob('*/SKILL.md')))} skills and local Markdown links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
