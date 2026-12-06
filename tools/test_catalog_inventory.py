"""Catalog paths the validator and README can drift from."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CatalogInventoryTests(unittest.TestCase):
    def test_manifest_matches_skill_directories(self):
        manifest = json.loads((ROOT / "skills-manifest.json").read_text(encoding="utf-8"))
        names = [entry["name"] for entry in manifest["skills"]]
        available = {path.parent.name for path in ROOT.glob("*/SKILL.md")}
        self.assertEqual(set(names), available)
        self.assertEqual(len(names), len(set(names)))
        for entry in manifest["skills"]:
            self.assertTrue((ROOT / entry["path"] / "SKILL.md").is_file(), entry["path"])

    def test_readme_skill_links_match_directories_when_readme_exists(self):
        readme_path = ROOT / "README.md"
        if not readme_path.is_file():
            return
        readme = readme_path.read_text(encoding="utf-8")
        available = {path.parent.name for path in ROOT.glob("*/SKILL.md")}
        badge = re.search(r"skills-(\d+)-blue", readme)
        self.assertIsNotNone(badge)
        self.assertEqual(int(badge.group(1)), len(available))
        linked = set(re.findall(r"\]\(([A-Za-z0-9_-]+)/SKILL\.md\)", readme))
        self.assertEqual(linked, available)


if __name__ == "__main__":
    unittest.main()
