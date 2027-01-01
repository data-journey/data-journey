"""Todo retrato que o Guia Mangá pede existe entre as imagens declaradas do jogo."""

import re
import sys
import unittest
from pathlib import Path

GAME_DIR = Path(__file__).resolve().parents[1] / "game"
sys.path.insert(0, str(GAME_DIR))

from engines.data.glossary_ch00 import CH00_ENTRIES
from engines.data.glossary_ch01 import CH01_ENTRIES
from engines.data.glossary_ch02 import CH02_ENTRIES

PLACEHOLDERS = GAME_DIR / "images" / "placeholders.rpy"
SPRITE = re.compile(r"^image (\w+) (\w+) =", re.M)


class TestGuidePortraits(unittest.TestCase):
    def test_every_slide_of_every_guide_has_its_portrait(self):
        declared = set(SPRITE.findall(PLACEHOLDERS.read_text(encoding="utf-8")))
        self.assertTrue(declared)
        for entry in (*CH00_ENTRIES, *CH01_ENTRIES, *CH02_ENTRIES):
            for page, slide in enumerate(entry.slides, 1):
                with self.subTest(note=entry.note_id, page=page):
                    self.assertIn((slide.mentor_id, slide.mentor_expression), declared)


if __name__ == "__main__":
    unittest.main()
