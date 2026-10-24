#!/usr/bin/env python3
"""Copy packaged skills into an explicitly selected skills directory."""

from __future__ import annotations

import argparse
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from typing import Sequence


class InstallError(Exception):
    """An invalid package or destination state that prevents installation."""


@dataclass(frozen=True)
class InstallPlanItem:
    name: str
    source: Path
    destination: Path
    already_installed: bool


def _validate_skill_name(name: str) -> None:
    if (
        not name
        or name in {".", ".."}
        or "/" in name
        or "\\" in name
        or Path(name).is_absolute()
        or PureWindowsPath(name).drive
    ):
        raise InstallError(
            f"invalid skill name {name!r}: provide one skill directory name, "
            "without path separators"
        )


def _directory_manifest(
    root: Path, *, description: str
) -> dict[str, tuple[str, Path]]:
    """Return directory and file entries, refusing links and special files."""
    entries: dict[str, tuple[str, Path]] = {}

    def visit(directory: Path, relative_directory: Path) -> None:
        try:
            children = sorted(directory.iterdir(), key=lambda path: path.name)
        except OSError as error:
            raise InstallError(
                f"cannot read {description} directory '{directory}': {error}"
            ) from error

        for child in children:
            relative_path = relative_directory / child.name
            relative_name = relative_path.as_posix()
            if child.is_symlink():
                raise InstallError(
                    f"{description} contains a symlink at '{child}'; "
                    "symlinks are not supported"
                )
            if child.is_dir():
                entries[relative_name] = ("directory", child)
                visit(child, relative_path)
            elif child.is_file():
                entries[relative_name] = ("file", child)
            else:
                raise InstallError(
                    f"{description} contains an unsupported filesystem entry "
                    f"at '{child}'"
                )

    visit(root, Path())
    return entries


def _same_file_contents(first: Path, second: Path) -> bool:
    with first.open("rb") as first_file, second.open("rb") as second_file:
        while True:
            first_chunk = first_file.read(1024 * 1024)
            second_chunk = second_file.read(1024 * 1024)
            if first_chunk != second_chunk:
                return False
            if not first_chunk:
                return True


def _trees_are_identical(
    source_entries: dict[str, tuple[str, Path]],
    destination_entries: dict[str, tuple[str, Path]],
) -> bool:
    if source_entries.keys() != destination_entries.keys():
        return False

    for relative_name, (source_kind, source_path) in source_entries.items():
        destination_kind, destination_path = destination_entries[relative_name]
        if source_kind != destination_kind:
            return False
        if source_kind == "file" and not _same_file_contents(
            source_path, destination_path
        ):
            return False
    return True


def _discover_skill_names(skills_directory: Path) -> list[str]:
    if skills_directory.is_symlink():
        raise InstallError(
            f"source skills directory '{skills_directory}' is a symlink"
        )
    if not skills_directory.is_dir():
        raise InstallError(
            f"source skills directory '{skills_directory}' does not exist"
        )

    try:
        children = sorted(skills_directory.iterdir(), key=lambda path: path.name)
    except OSError as error:
        raise InstallError(
            f"cannot list source skills directory '{skills_directory}': {error}"
        ) from error

    names: list[str] = []
    for child in children:
        if child.is_symlink():
            raise InstallError(
                f"source skills directory contains a symlink at '{child}'"
            )
        if not child.is_dir():
            raise InstallError(
                f"expected a skill directory at '{child}', found a non-directory"
            )
        _validate_skill_name(child.name)
        names.append(child.name)

    if not names:
        raise InstallError(f"no skills found in '{skills_directory}'")
    return names


def _validate_source_root(skills_directory: Path) -> None:
    if skills_directory.is_symlink():
        raise InstallError(
            f"source skills directory '{skills_directory}' is a symlink"
        )
    if not skills_directory.is_dir():
        raise InstallError(
            f"source skills directory '{skills_directory}' does not exist"
        )


def _validate_destination_root(destination: Path) -> None:
    if destination.is_symlink() and not destination.is_dir():
        raise InstallError(
            f"destination '{destination}' is a dangling symlink or does not point "
            "to a directory"
        )
    if destination.exists() and not destination.is_dir():
        raise InstallError(f"destination '{destination}' exists and is not a directory")

    if not destination.exists():
        for ancestor in destination.parents:
            if ancestor.exists() or ancestor.is_symlink():
                if not ancestor.is_dir():
                    raise InstallError(
                        f"cannot create destination '{destination}': "
                        f"parent '{ancestor}' is not a directory"
                    )
                break


def _is_same_or_descendant(path: Path, directory: Path) -> bool:
    return path == directory or directory in path.parents


def _validate_no_source_overlap(
    destination: Path,
    sources: Sequence[tuple[str, Path, dict[str, tuple[str, Path]]]],
) -> None:
    """Reject output paths that could make a copy traverse its own source."""
    try:
        resolved_destination = destination.resolve()
        resolved_sources = [
            (name, source.resolve(), (destination / name).resolve())
            for name, source, _entries in sources
        ]
    except (OSError, RuntimeError) as error:
        raise InstallError(
            f"cannot resolve source and destination paths for overlap checks: {error}"
        ) from error

    for name, resolved_source, resolved_target in resolved_sources:
        if _is_same_or_descendant(resolved_destination, resolved_source):
            raise InstallError(
                f"destination directory '{destination}' overlaps source skill "
                f"'{name}' at '{resolved_source}'; choose a destination outside "
                "the selected skill"
            )
        if _is_same_or_descendant(resolved_target, resolved_source):
            raise InstallError(
                f"planned destination for skill '{name}' ('{resolved_target}') "
                f"overlaps its source directory '{resolved_source}'; choose a "
                "destination outside the selected skill"
            )


def install(
    package_root: Path,
    destination: Path,
    selected_skills: Sequence[str] | None = None,
    *,
    dry_run: bool = False,
) -> list[InstallPlanItem]:
    """Preflight and install selected skills from ``package_root/skills``.

    Existing destination directories are treated as identical when they have
    the same relative files and directories with the same file contents.
    The destination root and every planned skill target must stay outside each
    selected source directory. This also rejects an install back into the
    package's own ``skills/`` directory.
    """
    package_root = Path(package_root)
    destination = Path(destination)
    skills_directory = package_root / "skills"
    _validate_source_root(skills_directory)

    if selected_skills:
        names: list[str] = []
        for name in selected_skills:
            _validate_skill_name(name)
            if name not in names:
                names.append(name)
    else:
        names = _discover_skill_names(skills_directory)

    sources: list[tuple[str, Path, dict[str, tuple[str, Path]]]] = []
    for name in names:
        source = skills_directory / name
        if source.is_symlink():
            raise InstallError(f"source skill '{name}' is a symlink at '{source}'")
        if not source.is_dir():
            raise InstallError(
                f"unknown skill {name!r}: no source directory exists at '{source}'"
            )

        source_entries = _directory_manifest(
            source, description=f"source skill '{name}'"
        )
        skill_definition = source_entries.get("SKILL.md")
        if skill_definition is None or skill_definition[0] != "file":
            raise InstallError(
                f"source skill '{name}' must contain a regular 'SKILL.md' file"
            )
        sources.append((name, source, source_entries))

    _validate_no_source_overlap(destination, sources)
    _validate_destination_root(destination)

    # Check every selected destination before creating the destination root or
    # copying any skill, so a conflict cannot leave a partial installation.
    plan: list[InstallPlanItem] = []
    for name, source, source_entries in sources:
        target = destination / name
        if target.is_symlink():
            raise InstallError(
                f"destination skill '{name}' is a symlink at '{target}'; "
                "refusing to follow it"
            )
        if target.exists():
            if not target.is_dir():
                raise InstallError(
                    f"destination path '{target}' already exists and is not a directory"
                )
            destination_entries = _directory_manifest(
                target, description=f"destination skill '{name}'"
            )
            if not _trees_are_identical(source_entries, destination_entries):
                raise InstallError(
                    f"destination skill '{name}' already exists with different "
                    f"contents at '{target}'; remove or move it before installing"
                )
            plan.append(
                InstallPlanItem(name, source, target, already_installed=True)
            )
        else:
            plan.append(InstallPlanItem(name, source, target, already_installed=False))

    if dry_run:
        return plan

    try:
        destination.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        raise InstallError(
            f"cannot create destination directory '{destination}': {error}"
        ) from error

    for item in plan:
        if item.already_installed:
            continue
        if item.destination.is_symlink() or item.destination.exists():
            raise InstallError(
                f"destination path '{item.destination}' changed after preflight; "
                "refusing to overwrite it"
            )
        try:
            shutil.copytree(item.source, item.destination, copy_function=shutil.copy2)
        except OSError as error:
            raise InstallError(
                f"could not install skill '{item.name}' to '{item.destination}': "
                f"{error}"
            ) from error

    return plan


def _package_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Install packaged skills into an explicitly selected directory."
    )
    parser.add_argument(
        "--dest",
        required=True,
        help="destination skills directory (required; never inferred)",
    )
    parser.add_argument(
        "--skill",
        action="append",
        default=[],
        metavar="NAME",
        help="install only this skill; repeat to select several (default: all)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="show the preflighted actions without creating or copying anything",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    arguments = _build_parser().parse_args(argv)
    try:
        plan = install(
            _package_root(),
            Path(arguments.dest),
            arguments.skill,
            dry_run=arguments.dry_run,
        )
    except InstallError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    except OSError as error:
        location = f" at '{error.filename}'" if error.filename else ""
        detail = error.strerror or str(error)
        print(f"error: filesystem operation failed{location}: {detail}", file=sys.stderr)
        return 1

    for item in plan:
        if item.already_installed:
            print(f"Already installed (identical): {item.name}")
        elif arguments.dry_run:
            print(f"Would install: {item.name} -> {item.destination}")
        else:
            print(f"Installed: {item.name} -> {item.destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
