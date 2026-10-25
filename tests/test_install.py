from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


INSTALLER_PATH = Path(__file__).resolve().parents[1] / "scripts" / "install.py"
SPEC = importlib.util.spec_from_file_location("skill_installer", INSTALLER_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"cannot load installer module from '{INSTALLER_PATH}'")
INSTALLER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = INSTALLER
SPEC.loader.exec_module(INSTALLER)


class SkillInstallerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.temporary_root = Path(self.temporary_directory.name)

    def make_repository(self, skill_names: tuple[str, ...] = ("alpha",)) -> Path:
        repository = self.temporary_root / "portable-package"
        skills_directory = repository / "skills"
        skills_directory.mkdir(parents=True)
        for name in skill_names:
            skill_directory = skills_directory / name
            skill_directory.mkdir()
            (skill_directory / "SKILL.md").write_text(
                f"---\nname: {name}\n---\n\nInstructions for {name}.\n",
                encoding="utf-8",
            )
        return repository

    def test_cli_copies_selected_skill_and_supporting_references_unchanged(self) -> None:
        repository = self.make_repository(("selected", "other"))
        selected = repository / "skills" / "selected"
        skill_markdown = (
            "---\nname: selected\ndescription: Keep this frontmatter unchanged\n---\n"
            "\nSee [the guide](references/guide.md).\n"
        ).encode("utf-8")
        guide = b"# Supporting guide\n\nThis file is copied byte for byte.\n"
        (selected / "SKILL.md").write_bytes(skill_markdown)
        (selected / "references").mkdir()
        (selected / "references" / "guide.md").write_bytes(guide)
        (selected / "references" / "nested").mkdir()
        (selected / "references" / "nested" / "sample.txt").write_text(
            "nested asset\n", encoding="utf-8"
        )

        # Exercise the real command from outside the package checkout. The
        # source location must come from the script's location, not the cwd.
        script = repository / "scripts" / "install.py"
        script.parent.mkdir()
        shutil.copy2(INSTALLER_PATH, script)
        destination = self.temporary_root / "host" / "skills"
        result = subprocess.run(
            [
                sys.executable,
                str(script),
                "--dest",
                str(destination),
                "--skill",
                "selected",
            ],
            cwd=self.temporary_root,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Installed: selected", result.stdout)
        self.assertEqual(
            (destination / "selected" / "SKILL.md").read_bytes(), skill_markdown
        )
        self.assertEqual(
            (destination / "selected" / "references" / "guide.md").read_bytes(),
            guide,
        )
        self.assertEqual(
            (destination / "selected" / "references" / "nested" / "sample.txt")
            .read_text(encoding="utf-8"),
            "nested asset\n",
        )
        self.assertFalse((destination / "other").exists())

    def test_cli_backup_dir_enables_replacement(self) -> None:
        repository = self.make_repository()
        script = repository / "scripts" / "install.py"
        script.parent.mkdir()
        shutil.copy2(INSTALLER_PATH, script)
        destination = self.temporary_root / "host" / "skills"
        old_skill = destination / "alpha"
        old_skill.mkdir(parents=True)
        (old_skill / "SKILL.md").write_bytes(b"old CLI version\x00\xff")
        backup_directory = self.temporary_root / "host" / "backups"

        result = subprocess.run(
            [
                sys.executable,
                str(script),
                "--dest",
                str(destination),
                "--skill",
                "alpha",
                "--backup-dir",
                str(backup_directory),
            ],
            cwd=self.temporary_root,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Backed up: alpha ->", result.stdout)
        self.assertIn("Installed: alpha ->", result.stdout)
        self.assertEqual(
            (backup_directory / "alpha" / "SKILL.md").read_bytes(),
            b"old CLI version\x00\xff",
        )
        self.assertEqual(
            (destination / "alpha" / "SKILL.md").read_bytes(),
            (repository / "skills" / "alpha" / "SKILL.md").read_bytes(),
        )

    def test_cli_replacement_option_conflicts_with_backup_dir(self) -> None:
        repository = self.make_repository()
        script = repository / "scripts" / "install.py"
        script.parent.mkdir()
        shutil.copy2(INSTALLER_PATH, script)

        result = subprocess.run(
            [
                sys.executable,
                str(script),
                "--dest",
                str(self.temporary_root / "host" / "skills"),
                "--backup-dir",
                str(self.temporary_root / "backups"),
                "--replace",
            ],
            cwd=self.temporary_root,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 2)
        self.assertIn("not allowed with argument", result.stderr)

    def test_api_replacement_option_conflicts_with_backup_directory(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "host-skills"
        backup_directory = self.temporary_root / "backups"

        with self.assertRaisesRegex(INSTALLER.InstallError, "mutually exclusive"):
            INSTALLER.install(
                repository,
                destination,
                ["alpha"],
                backup_directory=backup_directory,
                replace_existing=True,
            )

        self.assertFalse(destination.exists())
        self.assertFalse(backup_directory.exists())

    def test_no_selection_installs_all_discovered_skills(self) -> None:
        repository = self.make_repository(("alpha", "beta"))
        destination = self.temporary_root / "all-skills"

        plan = INSTALLER.install(repository, destination)

        self.assertEqual([item.name for item in plan], ["alpha", "beta"])
        self.assertTrue((destination / "alpha" / "SKILL.md").is_file())
        self.assertTrue((destination / "beta" / "SKILL.md").is_file())

    def test_conflict_preflight_prevents_partial_installation(self) -> None:
        repository = self.make_repository(("alpha", "beta"))
        destination = self.temporary_root / "host-skills"
        destination.mkdir()
        conflicting_skill = destination / "beta"
        conflicting_skill.mkdir()
        existing_file = conflicting_skill / "SKILL.md"
        existing_file.write_text("user-owned contents\n", encoding="utf-8")

        with self.assertRaisesRegex(INSTALLER.InstallError, "different contents"):
            INSTALLER.install(repository, destination, ["alpha", "beta"])

        self.assertFalse((destination / "alpha").exists())
        self.assertEqual(
            existing_file.read_text(encoding="utf-8"), "user-owned contents\n"
        )
        self.assertEqual(sorted(path.name for path in destination.iterdir()), ["beta"])

    def test_different_existing_skill_requires_opt_in_backup(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "host-skills"
        installed = destination / "alpha"
        installed.mkdir(parents=True)
        existing_file = installed / "SKILL.md"
        existing_file.write_bytes(b"user-owned version\x00\xff\n")

        with self.assertRaisesRegex(INSTALLER.InstallError, "different contents"):
            INSTALLER.install(repository, destination, ["alpha"])

        self.assertEqual(existing_file.read_bytes(), b"user-owned version\x00\xff\n")
        self.assertFalse((destination / "alpha" / "new-extra.txt").exists())

    def test_replace_existing_replaces_only_selected_tree_and_removes_stale_files(
        self,
    ) -> None:
        repository = self.make_repository(("alpha", "beta"))
        source = repository / "skills" / "alpha"
        (source / "references").mkdir()
        (source / "references" / "guide.md").write_text(
            "new guide\n", encoding="utf-8"
        )
        destination = self.temporary_root / "host-skills"
        alpha = destination / "alpha"
        (alpha / "obsolete").mkdir(parents=True)
        (alpha / "SKILL.md").write_text("old instructions\n", encoding="utf-8")
        (alpha / "obsolete" / "stale.txt").write_text(
            "remove me\n", encoding="utf-8"
        )
        beta = destination / "beta"
        beta.mkdir(parents=True)
        beta_file = beta / "SKILL.md"
        beta_file.write_text("unselected sibling\n", encoding="utf-8")

        plan = INSTALLER.install(
            repository, destination, ["alpha"], replace_existing=True
        )

        self.assertTrue(plan[0].replace_existing)
        self.assertFalse(plan[0].already_installed)
        self.assertIsNone(plan[0].backup_destination)
        installed_entries = {
            path.relative_to(alpha).as_posix(): (
                "directory" if path.is_dir() else "file",
                None if path.is_dir() else path.read_bytes(),
            )
            for path in alpha.rglob("*")
        }
        source_entries = {
            path.relative_to(source).as_posix(): (
                "directory" if path.is_dir() else "file",
                None if path.is_dir() else path.read_bytes(),
            )
            for path in source.rglob("*")
        }
        self.assertEqual(installed_entries, source_entries)
        self.assertFalse((alpha / "obsolete").exists())
        self.assertEqual(
            beta_file.read_text(encoding="utf-8"), "unselected sibling\n"
        )

    def test_dry_run_identifies_replacement_without_mutating_tree(self) -> None:
        repository = self.make_repository()
        script = repository / "scripts" / "install.py"
        script.parent.mkdir()
        shutil.copy2(INSTALLER_PATH, script)
        destination = self.temporary_root / "host-skills"
        installed = destination / "alpha"
        installed.mkdir(parents=True)
        old_file = installed / "SKILL.md"
        old_file.write_text("old version\n", encoding="utf-8")
        stale_file = installed / "stale.txt"
        stale_file.write_text("keep during dry run\n", encoding="utf-8")

        plan = INSTALLER.install(
            repository,
            destination,
            ["alpha"],
            dry_run=True,
            replace_existing=True,
        )
        result = subprocess.run(
            [
                sys.executable,
                str(script),
                "--dest",
                str(destination),
                "--skill",
                "alpha",
                "--replace",
                "--dry-run",
            ],
            cwd=self.temporary_root,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertTrue(plan[0].replace_existing)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"Would replace: alpha -> {installed}", result.stdout)
        self.assertEqual(old_file.read_text(encoding="utf-8"), "old version\n")
        self.assertEqual(
            stale_file.read_text(encoding="utf-8"), "keep during dry run\n"
        )

    def test_replacement_copy_failure_guides_rerun_from_package_source(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "host-skills"
        installed = destination / "alpha"
        installed.mkdir(parents=True)
        (installed / "SKILL.md").write_text("old version\n", encoding="utf-8")

        def fail_after_partial_copy(source: Path, target: Path, *, copy_function):
            del source, copy_function
            target.mkdir()
            (target / "partial.txt").write_text(
                "partial new tree\n", encoding="utf-8"
            )
            raise OSError("simulated disk error")

        with mock.patch.object(
            INSTALLER.shutil, "copytree", side_effect=fail_after_partial_copy
        ):
            with self.assertRaisesRegex(
                INSTALLER.InstallError, "was removed, but replacement copy failed"
            ) as raised:
                INSTALLER.install(
                    repository,
                    destination,
                    ["alpha"],
                    replace_existing=True,
                )

        error_message = str(raised.exception)
        self.assertIn("no backup was created", error_message)
        self.assertIn("rerun with --replace", error_message)
        self.assertIn(str(repository / "skills" / "alpha"), error_message)
        self.assertIn("Restore an independent backup only if", error_message)
        self.assertFalse((installed / "SKILL.md").exists())
        self.assertEqual(
            (installed / "partial.txt").read_text(encoding="utf-8"),
            "partial new tree\n",
        )

    def test_invalid_later_target_prevents_earlier_replacement(self) -> None:
        repository = self.make_repository(("alpha", "beta"))
        destination = self.temporary_root / "host-skills"
        alpha = destination / "alpha"
        alpha.mkdir(parents=True)
        alpha_file = alpha / "SKILL.md"
        alpha_file.write_text("preserve before full preflight\n", encoding="utf-8")
        outside = self.temporary_root / "outside"
        outside.mkdir()
        beta = destination / "beta"
        try:
            beta.symlink_to(outside, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"this platform cannot create symlinks: {error}")

        with self.assertRaisesRegex(INSTALLER.InstallError, "is a symlink"):
            INSTALLER.install(
                repository,
                destination,
                ["alpha", "beta"],
                replace_existing=True,
            )

        self.assertEqual(
            alpha_file.read_text(encoding="utf-8"), "preserve before full preflight\n"
        )
        self.assertTrue(beta.is_symlink())

    def test_opt_in_replacement_moves_complete_old_tree_and_installs_new_tree(
        self,
    ) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "host-skills"
        old_skill = destination / "alpha"
        (old_skill / "nested").mkdir(parents=True)
        (old_skill / "SKILL.md").write_bytes(b"old instructions\x00\xff")
        (old_skill / "nested" / "data.bin").write_bytes(bytes(range(256)))
        old_files = {
            path.relative_to(old_skill).as_posix(): path.read_bytes()
            for path in old_skill.rglob("*")
            if path.is_file()
        }
        backup_directory = self.temporary_root / "skill-backups"

        plan = INSTALLER.install(
            repository,
            destination,
            ["alpha"],
            backup_directory=backup_directory,
        )

        backup = backup_directory / "alpha"
        self.assertEqual(plan[0].backup_destination, backup)
        self.assertTrue(plan[0].backup_destination.is_dir())
        self.assertEqual(
            {
                path.relative_to(backup).as_posix(): path.read_bytes()
                for path in backup.rglob("*")
                if path.is_file()
            },
            old_files,
        )
        self.assertEqual(
            (destination / "alpha" / "SKILL.md").read_bytes(),
            (repository / "skills" / "alpha" / "SKILL.md").read_bytes(),
        )
        self.assertFalse((destination / "alpha" / "nested").exists())

    def test_backup_collision_in_all_selection_preflight_causes_no_early_moves(
        self,
    ) -> None:
        repository = self.make_repository(("alpha", "beta"))
        destination = self.temporary_root / "host-skills"
        for name in ("alpha", "beta"):
            target = destination / name
            target.mkdir(parents=True)
            (target / "SKILL.md").write_text(
                f"old {name}\n", encoding="utf-8"
            )
        backup_directory = self.temporary_root / "skill-backups"
        backup_directory.mkdir()
        collision = backup_directory / "beta"
        collision.mkdir()
        (collision / "do-not-touch.txt").write_text("backup owner\n", encoding="utf-8")

        with self.assertRaisesRegex(INSTALLER.InstallError, "already exists"):
            INSTALLER.install(
                repository,
                destination,
                backup_directory=backup_directory,
            )

        self.assertEqual(
            (destination / "alpha" / "SKILL.md").read_text(encoding="utf-8"),
            "old alpha\n",
        )
        self.assertEqual(
            (destination / "beta" / "SKILL.md").read_text(encoding="utf-8"),
            "old beta\n",
        )
        self.assertFalse((backup_directory / "alpha").exists())
        self.assertEqual(
            (collision / "do-not-touch.txt").read_text(encoding="utf-8"),
            "backup owner\n",
        )

    def test_identical_existing_skill_is_neither_rewritten_nor_backed_up(self) -> None:
        repository = self.make_repository()
        source = repository / "skills" / "alpha"
        destination = self.temporary_root / "host-skills"
        destination.mkdir()
        installed = destination / "alpha"
        shutil.copytree(source, installed)
        installed_markdown = installed / "SKILL.md"
        original_mtime = installed_markdown.stat().st_mtime_ns
        backup_directory = self.temporary_root / "backups-not-created"

        plan = INSTALLER.install(
            repository,
            destination,
            ["alpha"],
            backup_directory=backup_directory,
        )

        self.assertTrue(plan[0].already_installed)
        self.assertIsNone(plan[0].backup_destination)
        self.assertEqual(installed_markdown.stat().st_mtime_ns, original_mtime)
        self.assertFalse(backup_directory.exists())

    def test_dry_run_plans_replacement_without_creating_or_moving_anything(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "host-skills"
        installed = destination / "alpha"
        installed.mkdir(parents=True)
        old_file = installed / "SKILL.md"
        old_file.write_bytes(b"old version\n")
        backup_directory = self.temporary_root / "dry-run-backups"

        plan = INSTALLER.install(
            repository,
            destination,
            ["alpha"],
            dry_run=True,
            backup_directory=backup_directory,
        )

        self.assertEqual(plan[0].backup_destination, backup_directory / "alpha")
        self.assertEqual(old_file.read_bytes(), b"old version\n")
        self.assertEqual([path.name for path in installed.iterdir()], ["SKILL.md"])
        self.assertFalse(backup_directory.exists())

    def test_backup_path_overlap_and_symlink_are_rejected_without_writes(self) -> None:
        repository = self.make_repository()
        source = repository / "skills" / "alpha"
        destination = self.temporary_root / "host-skills"
        cases = (
            (destination / "archive", "overlaps active destination"),
            (source / "archive", "overlaps source skill"),
        )
        for backup_directory, message in cases:
            with self.subTest(backup_directory=backup_directory):
                with self.assertRaisesRegex(INSTALLER.InstallError, message):
                    INSTALLER.install(
                        repository,
                        destination,
                        ["alpha"],
                        backup_directory=backup_directory,
                    )
                self.assertFalse(destination.exists())
                self.assertFalse(backup_directory.exists())

        alias = self.temporary_root / "backup-alias"
        try:
            alias.symlink_to(destination, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"this platform cannot create symlinks: {error}")
        with self.assertRaisesRegex(INSTALLER.InstallError, "is a symlink"):
            INSTALLER.install(
                repository,
                destination,
                ["alpha"],
                backup_directory=alias,
            )
        self.assertFalse(destination.exists())

        destination.mkdir()
        old_skill = destination / "alpha"
        old_skill.mkdir()
        (old_skill / "SKILL.md").write_text("old\n", encoding="utf-8")
        backup_directory = self.temporary_root / "backup-tree"
        backup_directory.mkdir()
        outside = self.temporary_root / "outside-backup-target"
        outside.mkdir()
        (outside / "keep.txt").write_text("preserve\n", encoding="utf-8")
        try:
            (backup_directory / "alpha").symlink_to(
                outside, target_is_directory=True
            )
        except OSError as error:
            self.skipTest(f"this platform cannot create symlinks: {error}")
        with self.assertRaisesRegex(INSTALLER.InstallError, "already exists"):
            INSTALLER.install(
                repository,
                destination,
                ["alpha"],
                backup_directory=backup_directory,
            )
        self.assertEqual(
            (outside / "keep.txt").read_text(encoding="utf-8"), "preserve\n"
        )
        self.assertEqual(
            (old_skill / "SKILL.md").read_text(encoding="utf-8"), "old\n"
        )

    def test_backup_symlink_alias_to_active_destination_is_rejected(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "host-skills"
        destination.mkdir()
        alias = self.temporary_root / "destination-alias"
        try:
            alias.symlink_to(destination, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"this platform cannot create symlinks: {error}")

        with self.assertRaisesRegex(INSTALLER.InstallError, "overlaps active destination"):
            INSTALLER.install(
                repository,
                destination,
                ["alpha"],
                backup_directory=alias / "backups",
            )

        self.assertEqual(list(destination.iterdir()), [])

    def test_failed_copy_reports_recovery_location_and_keeps_backup_bytes(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "host-skills"
        old_skill = destination / "alpha"
        old_skill.mkdir(parents=True)
        (old_skill / "SKILL.md").write_bytes(b"old complete tree\x00\xff")
        backup_directory = self.temporary_root / "skill-backups"

        def fail_after_partial_copy(source: Path, target: Path, *, copy_function):
            del source, copy_function
            target.mkdir()
            (target / "partial.txt").write_bytes(b"partial new install")
            raise OSError("simulated disk error")

        with mock.patch.object(
            INSTALLER.shutil, "copytree", side_effect=fail_after_partial_copy
        ):
            with self.assertRaisesRegex(
                INSTALLER.InstallError, "Original skill trees remain recoverable"
            ) as raised:
                INSTALLER.install(
                    repository,
                    destination,
                    ["alpha"],
                    backup_directory=backup_directory,
                )

        backup = backup_directory / "alpha"
        self.assertIn(str(backup), str(raised.exception))
        self.assertIn(str(old_skill), str(raised.exception))
        self.assertEqual(
            (backup / "SKILL.md").read_bytes(), b"old complete tree\x00\xff"
        )
        self.assertTrue((old_skill / "partial.txt").is_file())

    def test_cross_filesystem_backup_fails_before_moving_original(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "host-skills"
        old_skill = destination / "alpha"
        old_skill.mkdir(parents=True)
        old_file = old_skill / "SKILL.md"
        old_file.write_bytes(b"old version\n")
        backup_directory = self.temporary_root / "other-filesystem"

        with mock.patch.object(
            INSTALLER,
            "_device_for_new_directory",
            return_value=old_skill.stat().st_dev + 1,
        ):
            with self.assertRaisesRegex(
                INSTALLER.InstallError, "different filesystem.*no originals were moved"
            ):
                INSTALLER.install(
                    repository,
                    destination,
                    ["alpha"],
                    backup_directory=backup_directory,
                )

        self.assertEqual(old_file.read_bytes(), b"old version\n")
        self.assertFalse(backup_directory.exists())

    def test_identical_install_is_idempotent_and_does_not_rewrite_files(self) -> None:
        repository = self.make_repository()
        source = repository / "skills" / "alpha"
        destination = self.temporary_root / "host-skills"
        destination.mkdir()
        installed = destination / "alpha"
        shutil.copytree(source, installed)
        installed_markdown = installed / "SKILL.md"
        original_mtime = installed_markdown.stat().st_mtime_ns

        plan = INSTALLER.install(repository, destination, ["alpha"])

        self.assertEqual(len(plan), 1)
        self.assertTrue(plan[0].already_installed)
        self.assertEqual(installed_markdown.stat().st_mtime_ns, original_mtime)

        replacement_plan = INSTALLER.install(
            repository, destination, ["alpha"], replace_existing=True
        )

        self.assertTrue(replacement_plan[0].already_installed)
        self.assertFalse(replacement_plan[0].replace_existing)
        self.assertEqual(installed_markdown.stat().st_mtime_ns, original_mtime)

    def test_dry_run_does_not_create_destination_directories(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "not-created" / "skills"

        plan = INSTALLER.install(repository, destination, ["alpha"], dry_run=True)

        self.assertEqual(len(plan), 1)
        self.assertFalse(destination.exists())
        self.assertFalse(destination.parent.exists())

    def test_unknown_and_traversal_names_are_rejected_without_writes(self) -> None:
        repository = self.make_repository()
        destination = self.temporary_root / "not-created"

        cases = (
            ("missing", "unknown skill"),
            ("../outside", "invalid skill"),
            ("..\\outside", "invalid skill"),
        )
        for name, message in cases:
            with self.subTest(name=name):
                with self.assertRaisesRegex(INSTALLER.InstallError, message):
                    INSTALLER.install(repository, destination, [name])
                self.assertFalse(destination.exists())

    def test_destination_inside_source_is_rejected_before_any_write(self) -> None:
        repository = self.make_repository()
        source = repository / "skills" / "alpha"
        nested_destination = source / "nested"

        with self.assertRaisesRegex(INSTALLER.InstallError, "overlaps source skill"):
            INSTALLER.install(repository, nested_destination, ["alpha"])

        self.assertFalse(nested_destination.exists())

        # A symlink alias to the source must be resolved before the same check.
        source_alias = self.temporary_root / "source-alias"
        try:
            source_alias.symlink_to(source, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"this platform cannot create symlinks: {error}")
        aliased_destination = source_alias / "through-alias"
        with self.assertRaisesRegex(INSTALLER.InstallError, "overlaps source skill"):
            INSTALLER.install(repository, aliased_destination, ["alpha"])
        self.assertFalse((source / "through-alias").exists())

        # The installer also explicitly rejects copying back to skills/<name>.
        with self.assertRaisesRegex(INSTALLER.InstallError, "overlaps its source"):
            INSTALLER.install(repository, repository / "skills", ["alpha"])

    def test_replacement_target_ancestor_of_source_is_rejected(self) -> None:
        repository = self.make_repository(("skills",))
        source = repository / "skills" / "skills"
        source_file = source / "SKILL.md"
        original_source = source_file.read_text(encoding="utf-8")

        with self.assertRaisesRegex(INSTALLER.InstallError, "overlaps its source"):
            INSTALLER.install(
                repository,
                repository,
                ["skills"],
                replace_existing=True,
            )

        self.assertEqual(source_file.read_text(encoding="utf-8"), original_source)

    def test_destination_skill_symlinks_are_rejected_including_dangling_links(
        self,
    ) -> None:
        repository = self.make_repository()
        destination_root = self.temporary_root / "destinations"
        destination_root.mkdir()
        outside_directory = self.temporary_root / "outside"
        outside_directory.mkdir()
        (outside_directory / "important.txt").write_text("preserve\n", encoding="utf-8")

        cases = (
            ("valid-link", outside_directory, True),
            ("dangling-link", self.temporary_root / "missing-target", True),
        )
        for name, target, is_directory in cases:
            with self.subTest(name=name):
                destination = destination_root / name
                destination.mkdir()
                skill_link = destination / "alpha"
                try:
                    skill_link.symlink_to(target, target_is_directory=is_directory)
                except OSError as error:
                    self.skipTest(f"this platform cannot create symlinks: {error}")

                with self.assertRaisesRegex(INSTALLER.InstallError, "is a symlink"):
                    INSTALLER.install(repository, destination, ["alpha"])

        self.assertEqual(
            (outside_directory / "important.txt").read_text(encoding="utf-8"),
            "preserve\n",
        )

    def test_source_symlinks_inside_a_skill_are_rejected(self) -> None:
        repository = self.make_repository()
        outside_file = self.temporary_root / "outside.txt"
        outside_file.write_text("outside the package\n", encoding="utf-8")
        source_link = repository / "skills" / "alpha" / "reference.txt"
        try:
            source_link.symlink_to(outside_file)
        except OSError as error:
            self.skipTest(f"this platform cannot create symlinks: {error}")
        destination = self.temporary_root / "host-skills"

        with self.assertRaisesRegex(INSTALLER.InstallError, "contains a symlink"):
            INSTALLER.install(repository, destination, ["alpha"])

        self.assertFalse(destination.exists())


if __name__ == "__main__":
    unittest.main()
