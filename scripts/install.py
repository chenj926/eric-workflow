#!/usr/bin/env python3
"""Copy packaged skills into an explicitly selected skills directory."""

from __future__ import annotations

import argparse
import errno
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
    backup_destination: Path | None = None
    replace_existing: bool = False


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


def _paths_overlap(first: Path, second: Path) -> bool:
    return _is_same_or_descendant(first, second) or _is_same_or_descendant(
        second, first
    )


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
        if _paths_overlap(resolved_target, resolved_source):
            raise InstallError(
                f"planned destination for skill '{name}' ('{resolved_target}') "
                f"overlaps its source directory '{resolved_source}'; choose a "
                "destination outside the selected skill"
            )


def _validate_backup_directory(
    backup_directory: Path,
    destination: Path,
    sources: Sequence[tuple[str, Path, dict[str, tuple[str, Path]]]],
) -> None:
    """Validate backup roots and reject overlap through resolved path aliases."""
    if backup_directory.is_symlink():
        raise InstallError(
            f"backup directory '{backup_directory}' is a symlink; "
            "choose a regular directory path"
        )
    _validate_destination_root(backup_directory)

    try:
        resolved_backup = backup_directory.resolve()
        resolved_destination = destination.resolve()
        resolved_sources = [
            (name, source.resolve()) for name, source, _entries in sources
        ]
    except (OSError, RuntimeError) as error:
        raise InstallError(
            "cannot resolve backup, source, and destination paths for overlap "
            f"checks: {error}"
        ) from error

    if _paths_overlap(resolved_backup, resolved_destination):
        raise InstallError(
            f"backup directory '{backup_directory}' overlaps active destination "
            f"'{destination}'; choose separate directory trees"
        )
    for name, resolved_source in resolved_sources:
        if _paths_overlap(resolved_backup, resolved_source):
            raise InstallError(
                f"backup directory '{backup_directory}' overlaps source skill "
                f"'{name}' at '{resolved_source}'; choose a directory outside "
                "the selected source trees"
            )


def _device_for_new_directory(path: Path) -> int:
    """Return the device that will contain a directory that may not exist yet."""
    existing = path
    while not existing.exists() and not existing.is_symlink():
        parent = existing.parent
        if parent == existing:
            break
        existing = parent
    try:
        return existing.stat().st_dev
    except OSError as error:
        raise InstallError(
            f"cannot check filesystem for backup directory '{path}': {error}"
        ) from error


def _validate_backup_filesystems(plan: Sequence[InstallPlanItem]) -> None:
    """Ensure each original tree can be preserved with a same-filesystem rename."""
    for item in plan:
        backup = item.backup_destination
        if backup is None:
            continue
        try:
            source_device = item.destination.stat().st_dev
        except OSError as error:
            raise InstallError(
                f"cannot check existing skill '{item.name}' at "
                f"'{item.destination}' before backup: {error}"
            ) from error
        backup_device = _device_for_new_directory(backup.parent)
        if source_device != backup_device:
            raise InstallError(
                f"cannot preserve existing skill '{item.name}' at '{backup}' "
                f"because it is on a different filesystem from "
                f"'{item.destination}'; no originals were moved. Choose a "
                "backup directory on the same filesystem as the destination"
            )


def install(
    package_root: Path,
    destination: Path,
    selected_skills: Sequence[str] | None = None,
    *,
    dry_run: bool = False,
    backup_directory: Path | None = None,
    replace_existing: bool = False,
) -> list[InstallPlanItem]:
    """Preflight and install selected skills from ``package_root/skills``.

    Existing destination directories are treated as identical when they have
    the same relative files and directories with the same file contents.
    The destination root and every planned skill target must stay outside each
    selected source directory. This also rejects an install back into the
    package's own ``skills/`` directory. When ``backup_directory`` is supplied,
    differing existing skill trees are renamed there before new copies are
    written. Backups must be on the same filesystem as the destination, and
    failed copies leave the original trees recoverable in that directory.
    ``replace_existing`` instead removes differing existing trees without
    making a backup; use it only when those trees can be recreated or restored
    from another source.
    """
    package_root = Path(package_root)
    destination = Path(destination)
    if backup_directory is not None:
        backup_directory = Path(backup_directory)
    if replace_existing and backup_directory is not None:
        raise InstallError(
            "replace_existing and backup_directory are mutually exclusive"
        )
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
    if backup_directory is not None:
        _validate_backup_directory(backup_directory, destination, sources)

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
                if backup_directory is None:
                    if not replace_existing:
                        raise InstallError(
                            f"destination skill '{name}' already exists with different "
                            f"contents at '{target}'; remove or move it before installing"
                        )
                    plan.append(
                        InstallPlanItem(
                            name,
                            source,
                            target,
                            already_installed=False,
                            replace_existing=True,
                        )
                    )
                    continue
                backup_target = backup_directory / name
                if backup_target.is_symlink() or backup_target.exists():
                    raise InstallError(
                        f"backup path for skill '{name}' already exists at "
                        f"'{backup_target}'; choose an empty backup path"
                    )
                plan.append(
                    InstallPlanItem(
                        name,
                        source,
                        target,
                        already_installed=False,
                        backup_destination=backup_target,
                    )
                )
                continue
            plan.append(
                InstallPlanItem(name, source, target, already_installed=True)
            )
        else:
            plan.append(InstallPlanItem(name, source, target, already_installed=False))

    _validate_backup_filesystems(plan)

    if dry_run:
        return plan

    try:
        destination.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        raise InstallError(
            f"cannot create destination directory '{destination}': {error}"
        ) from error

    backup_items = [item for item in plan if item.backup_destination is not None]
    if backup_items and backup_directory is not None:
        try:
            backup_directory.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            raise InstallError(
                f"cannot create backup directory '{backup_directory}'; existing "
                f"skills remain at their destinations: {error}"
            ) from error
        if backup_directory.is_symlink() or not backup_directory.is_dir():
            raise InstallError(
                f"backup directory '{backup_directory}' changed after preflight; "
                "no existing skills were moved"
            )

    moved_backups: list[InstallPlanItem] = []
    for item in backup_items:
        assert item.backup_destination is not None
        if item.destination.is_symlink() or not item.destination.is_dir():
            raise InstallError(
                f"existing skill '{item.name}' at '{item.destination}' changed "
                "after preflight; it was not moved to backup."
                f"{_backup_recovery_summary(moved_backups)}"
            )
        # Recheck the tree immediately before moving it so a newly introduced
        # symlink or special file cannot bypass the normal target policy.
        try:
            _directory_manifest(
                item.destination, description=f"destination skill '{item.name}'"
            )
        except InstallError as error:
            raise InstallError(
                f"existing skill '{item.name}' at '{item.destination}' became "
                f"invalid after preflight: {error}."
                f"{_backup_recovery_summary(moved_backups)}"
            ) from error
        if item.backup_destination.is_symlink() or item.backup_destination.exists():
            raise InstallError(
                f"backup path for skill '{item.name}' appeared after preflight at "
                f"'{item.backup_destination}'; the original remains at "
                f"'{item.destination}'.{_backup_recovery_summary(moved_backups)}"
            )
        try:
            # Path.rename uses the filesystem rename operation. The preflight
            # device check prevents cross-filesystem copy/delete fallbacks.
            item.destination.rename(item.backup_destination)
        except OSError as error:
            if error.errno == errno.EXDEV:
                detail = (
                    "the backup directory is on a different filesystem; no "
                    "copy/delete fallback was attempted"
                )
            else:
                detail = str(error)
            moved_summary = _backup_recovery_summary(moved_backups)
            raise InstallError(
                f"could not preserve original skill '{item.name}' from "
                f"'{item.destination}' at '{item.backup_destination}': {detail}. "
                f"This original remains at '{item.destination}'.{moved_summary}"
            ) from error
        moved_backups.append(item)

    for item in plan:
        if item.already_installed:
            continue
        if item.replace_existing:
            if item.destination.is_symlink() or not item.destination.is_dir():
                raise InstallError(
                    f"existing skill '{item.name}' at '{item.destination}' changed "
                    "after preflight; it was not removed"
                )
            try:
                _directory_manifest(
                    item.destination, description=f"destination skill '{item.name}'"
                )
            except InstallError as error:
                raise InstallError(
                    f"existing skill '{item.name}' at '{item.destination}' became "
                    f"invalid after preflight; it was not removed: {error}"
                ) from error
            try:
                shutil.rmtree(item.destination)
            except OSError as error:
                raise InstallError(
                    f"could not remove existing skill tree '{item.destination}' "
                    f"for replacement; removal may be partial ({error}). Inspect "
                    "the destination, which may be missing or partially removed. "
                    "No backup was created. Fix the filesystem issue, then rerun "
                    f"with --replace from the unchanged package source at "
                    f"'{item.source}'. Restore an independent backup only if you "
                    "need the original contents."
                ) from error
            try:
                shutil.copytree(
                    item.source, item.destination, copy_function=shutil.copy2
                )
            except OSError as error:
                raise InstallError(
                    f"existing skill tree '{item.destination}' was removed, but "
                    f"replacement copy failed ({error}). The destination may be "
                    "missing or contain a partial replacement, and no backup was "
                    "created. Fix the filesystem issue, then rerun with --replace "
                    f"from the unchanged package source at '{item.source}'. Restore "
                    "an independent backup only if you need the original contents."
                ) from error
            continue
        if item.destination.is_symlink() or item.destination.exists():
            raise InstallError(
                f"destination path '{item.destination}' changed after preflight; "
                f"refusing to overwrite it.{_backup_recovery_summary(moved_backups)}"
            )
        try:
            shutil.copytree(item.source, item.destination, copy_function=shutil.copy2)
        except OSError as error:
            recovery = _backup_recovery_summary(moved_backups)
            raise InstallError(
                f"could not install skill '{item.name}' to '{item.destination}': "
                f"{error}.{recovery}"
            ) from error

    return plan


def _backup_recovery_summary(items: Sequence[InstallPlanItem]) -> str:
    if not items:
        return ""
    locations = ", ".join(
        f"{item.name}: '{item.backup_destination}' (restore to "
        f"'{item.destination}')"
        for item in items
    )
    return (
        f" Original skill trees remain recoverable at {locations}. To restore "
        "one, move aside any partial destination and move its backup back to "
        "the listed destination."
    )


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
    replacement_options = parser.add_mutually_exclusive_group()
    replacement_options.add_argument(
        "--backup-dir",
        metavar="PATH",
        help=(
            "preserve differing existing skill directories here before replacing "
            "them (opt-in; backup must be on the destination filesystem)"
        ),
    )
    replacement_options.add_argument(
        "--replace",
        action="store_true",
        help=(
            "remove differing existing skill directories before installing their "
            "replacement (no backup is created)"
        ),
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
            backup_directory=(
                Path(arguments.backup_dir) if arguments.backup_dir is not None else None
            ),
            replace_existing=arguments.replace,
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
        else:
            if item.backup_destination is not None:
                action = "Would back up" if arguments.dry_run else "Backed up"
                print(
                    f"{action}: {item.name} -> {item.backup_destination}"
                )
            if item.replace_existing:
                action = "Would replace" if arguments.dry_run else "Replaced"
                print(f"{action}: {item.name} -> {item.destination}")
            elif arguments.dry_run:
                print(f"Would install: {item.name} -> {item.destination}")
            else:
                print(f"Installed: {item.name} -> {item.destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
