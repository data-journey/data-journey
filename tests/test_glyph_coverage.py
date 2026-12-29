"""Todo caractere do jogo existe na fonte que o desenha (G3A-Q1). Sem `fonttools`, a parte das fontes é pulada."""

import re
import sys
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from glyph_check import (
    CHAT_EMOJI,
    FONT_FILES,
    MAIN_FONT,
    MONO_FONT,
    collect_texts,
    missing_glyphs,
    python_texts,
    script_texts,
    translation_texts,
)
from qa_common import REPO_ROOT

try:
    from fontTools.ttLib import TTFont
except ImportError:
    TTFont = None

FONTS_DIR = REPO_ROOT / "game" / "fonts"
SKIP_REASON = "fonttools ausente: python -m pip install -r requirements-dev.txt"


def load_codepoints():
    """Caracteres cobertos por cada família (a interseção dos pesos usados)."""
    return {
        family: set.intersection(*(set(TTFont(FONTS_DIR / name).getBestCmap()) for name in names))
        for family, names in FONT_FILES.items()
    }


class TestTextCollection(unittest.TestCase):
    def test_script_line_font_decides_the_family(self):
        text = 'text "►" size 20\ntext "✎" font DJ_MONO_FONT size 20\n## text "▾"\n'
        self.assertEqual(script_texts(text), [(MAIN_FONT, "►"), (MONO_FONT, "✎")])

    def test_on_screen_uses_the_code_font(self):
        text = 'on_screen "LOST ♥"\non_screen "Oi {font=[gui.text_font]}♥{/font}"\n'
        self.assertEqual(script_texts(text), [(MONO_FONT, "LOST ♥"), (MAIN_FONT, "♥"), (MONO_FONT, "Oi ")])

    def test_emoji_is_accepted_only_in_chat_messages(self):
        text = 'chat_bento "Oi 🎉"\nlia "Oi 🎉"\nchat_bento "Oi 🍕"\n'
        self.assertEqual(script_texts(text), [(MAIN_FONT, "Oi "), (MAIN_FONT, "Oi 🎉"), (MAIN_FONT, "Oi 🍕")])

    def test_emoji_list_matches_the_spec(self):
        spec = (REPO_ROOT / "openspec/specs/ui-ux-wireframes/spec.md").read_text(encoding="utf-8")
        listed = re.search(r"fonte de emoji do Ren'Py: ([^.]+)\.", spec).group(1).split()
        self.assertEqual(CHAT_EMOJI, set("".join(listed)))

    def test_only_the_translated_side_counts(self):
        self.assertEqual(translation_texts('    old "a"\n    new "b"\n'), [(MAIN_FONT, "b")])

    def test_python_skips_docstrings_and_splits_inline_code(self):
        pairs = python_texts('"""Doc ✎."""\nLABEL = "use `x→y` já"\n')
        self.assertEqual(pairs, [(MAIN_FONT, "use   já"), (MONO_FONT, "x→y")])

    def test_missing_glyph_names_character_and_font(self):
        coverage = {MAIN_FONT: {ord("a")}, MONO_FONT: {ord("a")}}
        self.assertEqual(missing_glyphs([(MAIN_FONT, "a\n"), (MONO_FONT, "a✎")], coverage), {("✎", MONO_FONT)})

    def test_every_source_is_read(self):
        paths = collect_texts(REPO_ROOT)
        for expected in ("game/screens/manga_panel.rpy", "game/engines/screenplay/chapter_00.py"):
            self.assertIn(expected, paths)
        self.assertTrue(any(path.startswith("game/tl/japanese/") for path in paths))


@unittest.skipIf(TTFont is None, SKIP_REASON)
class TestGlyphCoverage(unittest.TestCase):
    def test_game_fonts_draw_every_character(self):
        codepoints = load_codepoints()
        for path, pairs in collect_texts(REPO_ROOT).items():
            with self.subTest(path=path):
                missing = sorted(missing_glyphs(pairs, codepoints))
                self.assertEqual(missing, [], f"{path}: sem glifo (caractere, fonte): {missing}")


if __name__ == "__main__":
    unittest.main()
