from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from install import InstallError
from install_antigravity import install_plugin


class AntigravityPluginInstallerTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.package = self.root / "source"
        self.skill = self.package / "skills" / "workflow"
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("---\nname: workflow\ndescription: Do work\n---\n", encoding="utf-8")
        (self.skill / "references" / "guide.md").write_text("保留完整资源\n", encoding="utf-8")
        (self.package / "plugin.json").write_text(json.dumps({
            "name": "eric-skills", "description": "Eric's methods", "version": "0.2.1",
            "extensions": {"com.openai": {"interface": {"displayName": "Eric Skills"}}}
        }), encoding="utf-8")
        self.destination = self.root / "user with spaces" / ".gemini" / "config" / "plugins" / "eric-skills"

    def test_real_cli_installs_google_manifest_and_all_skill_resources(self) -> None:
        scripts = self.package / "scripts"
        scripts.mkdir()
        for name in ("install.py", "install_antigravity.py"):
            shutil.copy2(SCRIPTS / name, scripts / name)
        result = subprocess.run(
            [sys.executable, str(scripts / "install_antigravity.py"), "--dest", str(self.destination), "--replace"],
            cwd=self.root, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads((self.destination / "plugin.json").read_text()),
                         {"name": "eric-skills", "description": "Eric's methods"})
        for path in self.skill.rglob("*"):
            if path.is_file():
                self.assertEqual(path.read_bytes(),
                                 (self.destination / "skills" / "workflow" / path.relative_to(self.skill)).read_bytes())

    def test_replace_removes_stale_skill_files_but_preserves_other_plugins(self) -> None:
        install_plugin(self.package, self.destination)
        stale = self.destination / "skills" / "workflow" / "obsolete.md"
        stale.write_text("old guidance", encoding="utf-8")
        sibling = self.destination.parent / "someone-else"
        sibling.mkdir()
        marker = sibling / "keep.txt"
        marker.write_bytes(b"unrelated plugin")
        install_plugin(self.package, self.destination, replace_existing=True)
        self.assertFalse(stale.exists())
        self.assertEqual(marker.read_bytes(), b"unrelated plugin")
        self.assertEqual(sorted(p.name for p in self.destination.parent.iterdir()),
                         ["eric-skills", "someone-else"])

    def test_dry_run_does_not_create_the_plugin(self) -> None:
        plan = install_plugin(self.package, self.destination, dry_run=True, replace_existing=True)
        self.assertEqual([item.name for item in plan], ["workflow"])
        self.assertFalse(self.destination.parent.exists())

    def test_other_plugin_identity_is_rejected_even_with_replace(self) -> None:
        self.destination.mkdir(parents=True)
        manifest = self.destination / "plugin.json"
        original = b'{"name":"different-plugin"}'
        manifest.write_bytes(original)
        with self.assertRaisesRegex(InstallError, "different plugin"):
            install_plugin(self.package, self.destination, replace_existing=True)
        self.assertEqual(manifest.read_bytes(), original)
        self.assertFalse((self.destination / "skills").exists())

    def test_missing_skill_definition_is_rejected_before_plugin_writes(self) -> None:
        (self.package / "skills" / "invalid").mkdir()
        with self.assertRaisesRegex(InstallError, "SKILL.md"):
            install_plugin(self.package, self.destination, replace_existing=True)
        self.assertFalse(self.destination.exists())

    def test_partial_metadata_write_preserves_manifest_and_allows_retry(self) -> None:
        install_plugin(self.package, self.destination)
        target_manifest = self.destination / "plugin.json"
        original = target_manifest.read_bytes()
        source_manifest = self.package / "plugin.json"
        updated = json.loads(source_manifest.read_text())
        updated["description"] = "Updated methods"
        source_manifest.write_text(json.dumps(updated), encoding="utf-8")
        write_text = Path.write_text

        def fail_partial_write(path: Path, text: str, *args, **kwargs):
            if self.destination in path.parents:
                write_text(path, '{"name":', *args, **kwargs)
                raise OSError("simulated full disk during metadata write")
            return write_text(path, text, *args, **kwargs)

        with mock.patch.object(Path, "write_text", fail_partial_write):
            with self.assertRaisesRegex(InstallError, "previous manifest was preserved"):
                install_plugin(self.package, self.destination, replace_existing=True)

        self.assertEqual(target_manifest.read_bytes(), original)
        self.assertEqual(sorted(p.name for p in self.destination.iterdir()),
                         ["plugin.json", "skills"])
        install_plugin(self.package, self.destination, replace_existing=True)
        self.assertEqual(json.loads(target_manifest.read_text())["description"], "Updated methods")


if __name__ == "__main__":
    unittest.main()
