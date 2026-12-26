"""Training mode ("Desafios" no menu principal): registro em persistent e entrega anti-farm por save."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.training_extras.event_filter import CHALLENGE_ID_EXTRA_EVENT_FILTER
from engines.challenges.training_extras.sr_stock import CHALLENGE_ID_EXTRA_SR_STOCK
from engines.core.contracts import LANG_EN, MAX_HINT_TIER
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR, NOTE_TESTING
from engines.progression.roles import ROLE_ASPIRANTE_ZERO, ROLE_PRE_SELECIONADO
from engines.progression.services.mastery import (
    KEY_AFFINITY_AWARDED,
    KEY_RANK,
    MASTERY_AFFINITY_CAP,
    RANK_A,
    RANK_B,
    RANK_S,
)
from engines.progression.services.training import (
    ENTRY_BEST_RANK,
    ENTRY_CHALLENGE_ID,
    ENTRY_MAX_POINTS,
    ENTRY_MENTOR_ID,
    ENTRY_POINTS_EARNED,
    ENTRY_TITLE,
    has_finished_prologue,
)
from engines.registry import (
    DEFAULT_TRAINING,
    TRAINING_CHALLENGE_IDS,
    TRAINING_PAID_CHALLENGE_IDS,
    list_training_notes,
)

NO_HINTS = 0
TOO_MANY_FAILED_TESTS = 6


class TestTrainingEntries(unittest.TestCase):
    def test_lists_every_training_challenge_with_its_mentor(self):
        rows = DEFAULT_TRAINING.entries({}, LANG_EN)
        self.assertEqual(tuple(row[ENTRY_CHALLENGE_ID] for row in rows), TRAINING_CHALLENGE_IDS)
        self.assertEqual(rows[0][ENTRY_MENTOR_ID], MENTOR_YARA)
        self.assertEqual(rows[1][ENTRY_MENTOR_ID], MENTOR_LIA)
        self.assertTrue(all(row[ENTRY_TITLE] for row in rows))
        self.assertTrue(all(row[ENTRY_BEST_RANK] is None and row[ENTRY_POINTS_EARNED] == 0 for row in rows))

    def test_notebook_has_the_notes_of_every_training_challenge(self):
        """Training has no save open: the Notebook cannot depend on the save's unlocked notes."""
        self.assertEqual(list_training_notes(), (NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR, NOTE_TESTING))


class TestTrainingRecord(unittest.TestCase):
    def test_record_keeps_best_rank_and_does_not_mutate_input(self):
        original: dict = {}
        rank, mastery = DEFAULT_TRAINING.record(original, CHALLENGE_ID_CH00, MAX_HINT_TIER)
        self.assertEqual(rank, RANK_B)
        self.assertEqual(original, {})
        rank, mastery = DEFAULT_TRAINING.record(mastery, CHALLENGE_ID_CH00, NO_HINTS)
        self.assertEqual(rank, RANK_S)
        rank, mastery = DEFAULT_TRAINING.record(mastery, CHALLENGE_ID_CH00, MAX_HINT_TIER)
        self.assertEqual(rank, RANK_B)
        self.assertEqual(mastery[CHALLENGE_ID_CH00][KEY_RANK], RANK_S)
        self.assertEqual(mastery[CHALLENGE_ID_CH00][KEY_AFFINITY_AWARDED], MASTERY_AFFINITY_CAP[RANK_S])

    def test_rank_s_limit_applies_in_training(self):
        rank, _mastery = DEFAULT_TRAINING.record({}, CHALLENGE_ID_LOOP_SUM, NO_HINTS, TOO_MANY_FAILED_TESTS)
        self.assertEqual(rank, RANK_A)


class TestTrainingDelivery(unittest.TestCase):
    def test_points_reach_each_save_once_and_only_the_difference(self):
        _rank, mastery = DEFAULT_TRAINING.record({}, CHALLENGE_ID_EXTRA_EVENT_FILTER, MAX_HINT_TIER)
        grants, delivered = DEFAULT_TRAINING.pending_grants(mastery, {}, prologue_completed=True)
        self.assertEqual(grants, {MENTOR_YARA: MASTERY_AFFINITY_CAP[RANK_B]})
        self.assertEqual(DEFAULT_TRAINING.pending_grants(mastery, delivered, prologue_completed=True)[0], {})
        _rank, mastery = DEFAULT_TRAINING.record(mastery, CHALLENGE_ID_EXTRA_EVENT_FILTER, NO_HINTS)
        grants, delivered = DEFAULT_TRAINING.pending_grants(mastery, delivered, prologue_completed=True)
        self.assertEqual(grants, {MENTOR_YARA: MASTERY_AFFINITY_CAP[RANK_S] - MASTERY_AFFINITY_CAP[RANK_B]})
        self.assertEqual(delivered[CHALLENGE_ID_EXTRA_EVENT_FILTER], MASTERY_AFFINITY_CAP[RANK_S])

    def test_story_challenges_pay_nothing_in_training(self):
        """They already paid in the story; paying again took Yara to Rank 3 before Chapter 1."""
        mastery: dict = {}
        for challenge_id in TRAINING_CHALLENGE_IDS:
            _rank, mastery = DEFAULT_TRAINING.record(mastery, challenge_id, NO_HINTS)
        grants, _delivered = DEFAULT_TRAINING.pending_grants(mastery, {}, prologue_completed=True)
        cap = MASTERY_AFFINITY_CAP[RANK_S]
        self.assertEqual(grants, {MENTOR_YARA: cap, MENTOR_LIA: cap})
        paid = {row[ENTRY_CHALLENGE_ID] for row in DEFAULT_TRAINING.entries(mastery) if row[ENTRY_MAX_POINTS]}
        self.assertEqual(paid, set(TRAINING_PAID_CHALLENGE_IDS))

    def test_each_save_gets_its_own_delivery(self):
        _rank, mastery = DEFAULT_TRAINING.record({}, CHALLENGE_ID_EXTRA_SR_STOCK, NO_HINTS)
        first_save = DEFAULT_TRAINING.pending_grants(mastery, {}, prologue_completed=True)[0]
        second_save = DEFAULT_TRAINING.pending_grants(mastery, {}, prologue_completed=True)[0]
        self.assertEqual(first_save, second_save)
        self.assertEqual(first_save, {MENTOR_LIA: MASTERY_AFFINITY_CAP[RANK_S]})

    def test_farming_never_exceeds_the_cap(self):
        mastery: dict = {}
        delivered: dict = {}
        total = 0
        for _ in range(10):
            _rank, mastery = DEFAULT_TRAINING.record(mastery, CHALLENGE_ID_EXTRA_EVENT_FILTER, NO_HINTS)
            grants, delivered = DEFAULT_TRAINING.pending_grants(mastery, delivered, prologue_completed=True)
            total += sum(grants.values())
        self.assertEqual(total, MASTERY_AFFINITY_CAP[RANK_S])

    def test_new_game_after_training_only_receives_at_the_end_of_the_prologue(self):
        _rank, mastery = DEFAULT_TRAINING.record({}, CHALLENGE_ID_EXTRA_EVENT_FILTER, NO_HINTS)
        grants, delivered = DEFAULT_TRAINING.pending_grants(mastery, {}, prologue_completed=False)
        self.assertEqual((grants, delivered), ({}, {}))
        grants, _delivered = DEFAULT_TRAINING.pending_grants(mastery, delivered, prologue_completed=True)
        self.assertEqual(grants, {MENTOR_YARA: MASTERY_AFFINITY_CAP[RANK_S]})

    def test_finished_prologue_flag_and_old_end_card_saves(self):
        self.assertTrue(has_finished_prologue(True, ROLE_ASPIRANTE_ZERO, hud_visible=True))
        self.assertTrue(has_finished_prologue(False, ROLE_PRE_SELECIONADO, hud_visible=False))
        self.assertFalse(has_finished_prologue(False, ROLE_PRE_SELECIONADO, hud_visible=True))
        self.assertFalse(has_finished_prologue(False, ROLE_ASPIRANTE_ZERO, hud_visible=False))

    def test_unknown_challenges_are_ignored(self):
        grants, delivered = DEFAULT_TRAINING.pending_grants(
            {"ghost": {KEY_AFFINITY_AWARDED: 9}}, {}, prologue_completed=True
        )
        self.assertEqual((grants, delivered), ({}, {}))


if __name__ == "__main__":
    unittest.main()
