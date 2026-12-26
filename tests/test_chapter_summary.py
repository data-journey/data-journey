"""Chapter end card ViewModel (G3A-U1): ranks per challenge, replay target, tip and languages."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
from engines.challenges.fix_functions.content import CHALLENGE_ID_FIX_FUNCTIONS
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.training_extras.sr_stock import CHALLENGE_ID_EXTRA_SR_STOCK
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR
from engines.progression.chapter_summary import build_chapter_summary
from engines.progression.services.mastery import KEY_AFFINITY_AWARDED, KEY_RANK, RANK_A, RANK_B, RANK_S
from engines.registry import DEFAULT_REGISTRY
from engines.screenplay.ui_labels import (
    CHALLENGE_SHORT_NAMES,
    CHAPTER_TIP_ALL_S,
    CHAPTER_TIP_ALMOST_S,
    CHAPTER_TIP_RANK_ONLY,
)

TRIO = (CHALLENGE_ID_CH00, CHALLENGE_ID_LOOP_SUM, CHALLENGE_ID_FIX_FUNCTIONS)


def _summary(*ranks, language=LANG_PT_BR, awarded=2):
    mastery = {
        cid: {KEY_RANK: rank, KEY_AFFINITY_AWARDED: awarded} for cid, rank in zip(TRIO, ranks, strict=False) if rank
    }
    return build_chapter_summary(DEFAULT_REGISTRY, TRIO, mastery, language)


class TestChapterSummary(unittest.TestCase):
    def test_honest_replay_shows_three_ranks_and_names_the_target(self):
        summary = _summary(RANK_S, RANK_B, RANK_A)
        self.assertEqual([entry.rank for entry in summary.lines], [RANK_S, RANK_B, RANK_A])
        self.assertEqual(tuple(entry.challenge_id for entry in summary.lines), TRIO)
        self.assertEqual(summary.rank, RANK_B)
        self.assertEqual(summary.replay_target, CHALLENGE_ID_LOOP_SUM)
        self.assertIn(CHALLENGE_SHORT_NAMES[CHALLENGE_ID_LOOP_SUM][LANG_PT_BR], summary.replay_label)

    def test_all_s_has_no_replay(self):
        summary = _summary(RANK_S, RANK_S, RANK_S)
        self.assertEqual(summary.rank, RANK_S)
        self.assertIsNone(summary.replay_target)
        self.assertIsNone(summary.replay_label)
        self.assertEqual(summary.tip, CHAPTER_TIP_ALL_S[LANG_PT_BR])

    def test_tip_mentions_affinity_only_when_some_is_left(self):
        self.assertIn("+1", _summary(RANK_B, RANK_S, RANK_S, awarded=1).tip)
        self.assertEqual(_summary(RANK_S, RANK_B, RANK_S).tip, CHAPTER_TIP_RANK_ONLY[LANG_PT_BR])
        self.assertEqual(_summary(RANK_S, RANK_A, RANK_S).tip, CHAPTER_TIP_ALMOST_S[LANG_PT_BR])

    def test_only_the_filter_pays_affinity(self):
        self.assertEqual(_summary().affinity_challenge_ids, (CHALLENGE_ID_CH00,))

    def test_missing_records_count_as_b(self):
        summary = _summary()
        self.assertEqual({entry.rank for entry in summary.lines}, {RANK_B})
        self.assertEqual(summary.replay_target, CHALLENGE_ID_CH00)

    def test_every_language_fills_every_text(self):
        for language in (LANG_PT_BR, LANG_EN, LANG_JA):
            with self.subTest(language=language):
                summary = _summary(RANK_B, RANK_A, RANK_S, language=language, awarded=1)
                texts = [summary.tip, summary.replay_label, *(entry.name for entry in summary.lines)]
                self.assertTrue(all(texts))
                self.assertFalse(any("{" in text for text in texts))

    def test_names_fall_back_to_the_title_then_to_the_id(self):
        summary = build_chapter_summary(DEFAULT_REGISTRY, (CHALLENGE_ID_EXTRA_SR_STOCK, "ghost"), {})
        title = DEFAULT_REGISTRY.get(CHALLENGE_ID_EXTRA_SR_STOCK).get_title(LANG_PT_BR)
        self.assertEqual([entry.name for entry in summary.lines], [title, "ghost"])
        self.assertEqual(summary.affinity_challenge_ids, ("ghost",))

    def test_empty_chapter(self):
        summary = build_chapter_summary(DEFAULT_REGISTRY, (), {})
        self.assertEqual(summary.lines, ())
        self.assertIsNone(summary.replay_target)


if __name__ == "__main__":
    unittest.main()
