"""Unit tests for GlossaryCatalog and MangaDeckSession."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.data.glossary import DEFAULT_GLOSSARY
from engines.manga_guide.deck_session import MangaDeckSession


class TestGlossaryAndMangaDeck(unittest.TestCase):
    def test_ch00_entry_exists_and_localizes(self):
        self.assertTrue(DEFAULT_GLOSSARY.has("algo_if_else"))
        for lang in ("pt_br", "en", "ja", None, "english", "japanese"):
            rendered = DEFAULT_GLOSSARY.render_entry("algo_if_else", lang)
            self.assertEqual(rendered.note_id, "algo_if_else")
            self.assertEqual(rendered.slide_count, 4)
            self.assertTrue(len(rendered.title) > 5)
            self.assertTrue(len(rendered.summary) > 20)
            # Anti-exploit: glossary must teach the conceptual pattern, never leak LOCK_SSR solution
            self.assertNotIn("LOCK_SSR", rendered.key_syntax)
            # GAP-B5: syntax uses plain-English code tokens, so no language leaks Portuguese
            self.assertTrue(rendered.key_syntax.isascii())
            self.assertNotIn("condicao", rendered.key_syntax)

    def test_list_unlocked_filters_only_unlocked(self):
        self.assertEqual(DEFAULT_GLOSSARY.list_unlocked([]), [])
        unlocked = DEFAULT_GLOSSARY.list_unlocked(["algo_if_else", "future_note"])
        self.assertEqual([e.note_id for e in unlocked], ["algo_if_else"])

    def test_manga_deck_navigation_boundaries(self):
        entry = DEFAULT_GLOSSARY.get("algo_if_else")
        deck = MangaDeckSession(entry)

        self.assertEqual(deck.total_pages, 4)
        self.assertEqual(deck.page_number, 1)
        self.assertTrue(deck.is_first)
        self.assertFalse(deck.is_last)
        deck.prev_page()
        self.assertEqual(deck.page_number, 1)

        self.assertEqual(deck.current_slide_view("pt_br").image_tag, "manga ch00_p1_input")

        deck.next_page()
        self.assertEqual(deck.page_number, 2)
        self.assertEqual(deck.current_slide_view("en").mentor_id, "yara")

        deck.next_page()
        deck.next_page()
        self.assertTrue(deck.is_last)
        self.assertEqual(deck.page_number, 4)
        deck.next_page()
        self.assertEqual(deck.page_number, 4)
        self.assertEqual(deck.current_slide_view("ja").image_tag, "manga ch00_p4_spec")

        deck.prev_page()
        self.assertEqual(deck.page_number, 3)


if __name__ == "__main__":
    unittest.main()
