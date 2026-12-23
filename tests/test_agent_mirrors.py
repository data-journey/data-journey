"""Garante que `.claude/` só espelha a fonte única `.agents/` (skills e subagentes)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import sync_agent_mirrors as mirrors


class TestAgentMirrors(unittest.TestCase):
    def setUp(self):
        self.expected = mirrors.build_expected_mirrors()

    def test_every_source_has_an_up_to_date_mirror(self):
        out_of_sync = [str(p.relative_to(mirrors.REPO_ROOT)) for p in mirrors.find_out_of_sync(self.expected)]
        self.assertEqual(out_of_sync, [], "rode: python tools/sync_agent_mirrors.py")

    def test_no_mirror_without_source(self):
        orphans = [str(p.relative_to(mirrors.REPO_ROOT)) for p in mirrors.find_orphan_mirrors(self.expected)]
        self.assertEqual(orphans, [], "espelho sem fonte em .agents/")

    def test_mirror_keeps_source_frontmatter(self):
        for mirror_path, content in self.expected.items():
            self.assertTrue(content.startswith(mirrors.FRONTMATTER_FENCE), mirror_path)
            self.assertIn("name:", content.split(mirrors.FRONTMATTER_FENCE)[1], mirror_path)

    def test_frontmatter_errors_are_reported(self):
        scratch = Path(__file__).resolve().parent / "_no_frontmatter.tmp.md"
        try:
            scratch.write_text("sem frontmatter\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                mirrors.read_frontmatter(scratch)
            scratch.write_text("---\nname: x\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                mirrors.read_frontmatter(scratch)
        finally:
            scratch.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()


class TestAgentsDocumentedForHumans(unittest.TestCase):
    """Todo agente e skill da fonte única aparece no guia humano `docs/agentes-e-skills.md`."""

    GUIDE = mirrors.REPO_ROOT / "docs" / "agentes-e-skills.md"

    def test_every_agent_and_skill_is_in_the_guide(self):
        guide = self.GUIDE.read_text(encoding="utf-8")
        source = mirrors.SOURCE_ROOT
        names = [path.stem for path in (source / "agents").glob("*.md")]
        names += [path.name for path in (source / "skills").iterdir() if (path / "SKILL.md").is_file()]
        missing = sorted(name for name in names if f"`{name}`" not in guide)
        self.assertEqual(missing, [], "acrescente em docs/agentes-e-skills.md")
