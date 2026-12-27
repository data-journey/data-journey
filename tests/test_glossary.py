"""Unit tests for GlossaryCatalog and MangaDeckSession."""

import dataclasses
import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.data.glossary import DEFAULT_GLOSSARY
from engines.data.glossary_ch00 import CH00_ENTRIES
from engines.data.glossary_model import NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR, NOTE_TESTING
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

    def test_every_slide_describes_its_art_in_the_three_languages(self):
        for entry in CH00_ENTRIES:
            for slide in entry.slides:
                with self.subTest(slide=slide.image_tag):
                    self.assertEqual(set(slide.alt), {"pt_br", "en", "ja"})
                    # Ren'Py would read `[x]` in an `alt` as a variable
                    self.assertFalse(set("[]{}") & set("".join(slide.alt.values())))

    def test_slide_from_an_old_save_falls_back_to_the_heading(self):
        deck = MangaDeckSession(DEFAULT_GLOSSARY.get(NOTE_ALGO_IF_ELSE))
        self.assertNotEqual(deck.current_slide_view("en").alt_text, deck.current_slide_view("en").heading)
        old_slide = pickle.loads(pickle.dumps(deck.entry.slides[0]))
        del old_slide.__dict__["alt"]  # what a save made before the field existed restores
        deck.entry = dataclasses.replace(deck.entry, slides=(old_slide,))
        self.assertEqual(deck.current_slide_view("en").alt_text, deck.current_slide_view("en").heading)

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



CH00_SLIDES_PER_NOTE = 4


class TestChapter0Notes(unittest.TestCase):
    def test_catalog_serves_every_chapter_0_note(self):
        expected_ids = (NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR, NOTE_TESTING)
        self.assertEqual(tuple(entry.note_id for entry in CH00_ENTRIES), expected_ids)
        for note_id in expected_ids:
            with self.subTest(note_id=note_id):
                self.assertEqual(DEFAULT_GLOSSARY.render_entry(note_id).slide_count, CH00_SLIDES_PER_NOTE)

    def test_new_notes_do_not_leak_the_challenge_answers(self):
        loop_syntax = DEFAULT_GLOSSARY.get(NOTE_LOOP_ACCUMULATOR).key_syntax
        self.assertIn("<condition>", loop_syntax)
        self.assertNotIn("'C'", loop_syntax)
        self.assertNotIn("count_ssr(", DEFAULT_GLOSSARY.get(NOTE_TESTING).summary["en"])


if __name__ == "__main__":
    unittest.main()
