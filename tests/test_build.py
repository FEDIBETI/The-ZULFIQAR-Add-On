"""Tests for the ZULFIQAR add-on validator and package builder."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts import build_mcaddon


class BuildTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        shutil.copytree(ROOT / "behavior_pack", self.root / "behavior_pack")
        shutil.copytree(ROOT / "resource_pack", self.root / "resource_pack")

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_build_contains_two_importable_mcpack_archives(self) -> None:
        output = self.root / "output" / "test.mcaddon"
        build_mcaddon.build(self.root, output)

        with ZipFile(output) as addon:
            self.assertEqual(
                set(addon.namelist()),
                {"The-ZULFIQAR-Behavior.mcpack", "The-ZULFIQAR-Resources.mcpack"},
            )
            for pack_name in addon.namelist():
                with ZipFile(BytesIO(addon.read(pack_name))) as pack:
                    self.assertIn("manifest.json", pack.namelist())
                    self.assertIsNone(pack.testzip())

    def test_dependency_mismatch_is_rejected(self) -> None:
        manifest_path = self.root / "behavior_pack" / "manifest.json"
        import json

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["dependencies"][0]["uuid"] = "00000000-0000-0000-0000-000000000000"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        with self.assertRaises(build_mcaddon.BuildError):
            build_mcaddon.validate_project(self.root)

    def test_missing_texture_is_rejected(self) -> None:
        (self.root / "resource_pack" / "textures" / "items" / "zulfiqar.png").unlink()
        with self.assertRaises(build_mcaddon.BuildError):
            build_mcaddon.validate_project(self.root)


if __name__ == "__main__":
    unittest.main()
