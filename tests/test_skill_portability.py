"""Check that the README and copied skill folders work without Muse."""

import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]


def markdown_targets(path):
    return re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8"))


class SkillPortabilityTest(unittest.TestCase):
    def test_readme_links_to_every_skill(self):
        targets = markdown_targets(ROOT / "README.md")
        listed_skills = {target for target in targets if target.endswith("/SKILL.md")}
        published_skills = {
            path.relative_to(ROOT).as_posix() for path in ROOT.glob("*/SKILL.md")
        }
        self.assertTrue(published_skills)
        self.assertEqual(listed_skills, published_skills)

    def test_muse_guide_is_reachable(self):
        self.assertIn("docs/muse.md", markdown_targets(ROOT / "README.md"))
        self.assertTrue((ROOT / "docs/muse.md").is_file())

    def test_skills_have_no_muse_references_or_missing_local_links(self):
        for skill in sorted(ROOT.glob("*/SKILL.md")):
            with self.subTest(skill=skill.parent.name):
                body = skill.read_text(encoding="utf-8")
                self.assertNotRegex(body, r"\bmuse\.\w+|/(?:opt|home|Users)/")
                for target in markdown_targets(skill):
                    link = urlsplit(target)
                    if link.scheme or not link.path:
                        continue
                    local_path = Path(link.path)
                    self.assertFalse(local_path.is_absolute(), target)
                    self.assertTrue((skill.parent / local_path).exists(), target)
