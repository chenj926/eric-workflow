#!/usr/bin/env python3
"""Install this collection as one Antigravity App/IDE plugin."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import tempfile
from typing import Sequence

from install import InstallError, InstallPlanItem, install


def install_plugin(
    package_root: Path,
    destination: Path,
    *,
    replace_existing: bool = False,
    dry_run: bool = False,
) -> list[InstallPlanItem]:
    """Copy all skills and emit Antigravity's own minimal plugin manifest.

    ``destination`` is the plugin directory, such as
    ``~/.gemini/config/plugins/eric-skills``. Only selected skill directories
    and the manifest are updated; other plugins and configuration are untouched.
    """
    package_root = Path(package_root)
    destination = Path(destination)
    try:
        source_manifest = json.loads((package_root / "plugin.json").read_text(encoding="utf-8"))
        manifest = {key: source_manifest[key] for key in ("name", "description")}
        if not all(isinstance(value, str) and value for value in manifest.values()):
            raise ValueError("name and description must be nonempty strings")
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise InstallError(f"cannot read source plugin metadata: {error}") from error

    if destination.is_symlink() or (destination.exists() and not destination.is_dir()):
        raise InstallError(f"plugin destination '{destination}' must be a regular directory")
    target_manifest = destination / "plugin.json"
    if target_manifest.is_symlink() or (target_manifest.exists() and not target_manifest.is_file()):
        raise InstallError(f"plugin manifest '{target_manifest}' must be a regular file")
    if target_manifest.exists():
        try:
            existing = json.loads(target_manifest.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise InstallError(f"cannot read existing plugin manifest '{target_manifest}': {error}") from error
        if not isinstance(existing, dict) or existing.get("name") != manifest["name"]:
            raise InstallError(f"'{destination}' belongs to a different plugin; choose another directory")
        if existing != manifest and not replace_existing:
            raise InstallError("plugin metadata differs; use --replace to update without a backup")

    # The shared installer checks all selected sources and targets before writes.
    plan = install(package_root, destination / "skills", dry_run=dry_run,
                   replace_existing=replace_existing)
    if dry_run:
        return plan
    temporary_manifest: Path | None = None
    try:
        # Close before replacing: Windows does not allow renaming an open file.
        with tempfile.NamedTemporaryFile(dir=destination, prefix=".plugin-", delete=False) as temporary:
            temporary_manifest = Path(temporary.name)
        temporary_manifest.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        temporary_manifest.replace(target_manifest)
    except OSError as error:
        cleanup_detail = ""
        if temporary_manifest is not None:
            try:
                temporary_manifest.unlink(missing_ok=True)
            except OSError:
                cleanup_detail = f"; remove the temporary file '{temporary_manifest}' after fixing the filesystem"
        raise InstallError(
            f"skills were copied but plugin metadata could not be written to '{target_manifest}': {error}; "
            f"the previous manifest was preserved. Correct the filesystem error and rerun this command{cleanup_detail}"
        ) from error
    return plan


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", required=True, help="complete plugin directory, ending in eric-skills")
    parser.add_argument("--replace", action="store_true", help="replace this plugin's differing skills and metadata without backups")
    parser.add_argument("--dry-run", action="store_true", help="check and describe the installation without writing")
    args = parser.parse_args(argv)
    try:
        plan = install_plugin(Path(__file__).resolve().parent.parent, Path(args.dest),
                              replace_existing=args.replace, dry_run=args.dry_run)
    except (InstallError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    action = "Would install/update" if args.dry_run else "Installed/updated"
    print(f"{action} Antigravity plugin with {len(plan)} skills: {args.dest}")
    print("Reload Antigravity, inspect Customizations, then invoke /workflow or /develop.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
