from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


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
