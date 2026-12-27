"""Regras que saíram dos `.rpy`: nome do crachá, resultado de um desafio concluído e saída da tela."""

import sys
import unittest
from pathlib import Path

GAME_DIR = Path(__file__).resolve().parent.parent / "game"
if str(GAME_DIR) not in sys.path:
    sys.path.insert(0, str(GAME_DIR))

from engines.core.contracts import MAX_HINT_TIER, NO_HINT
from engines.core.exit_route import ExitRoute, needs_exit_confirmation, resolve_exit_route
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
from engines.progression.player_name import DEFAULT_PLAYER_NAME, MAX_PLAYER_NAME_LENGTH, sanitize_player_name
from engines.progression.services.bond import DEFAULT_BOND
from engines.progression.services.completion import CompletionOutcome
from engines.progression.services.mastery import KEY_AFFINITY_AWARDED, KEY_RANK, RANK_A, RANK_B, RANK_S
from engines.registry import CHALLENGE_ID_CH00, CHALLENGE_ID_LOOP_SUM, DEFAULT_COMPLETION, DEFAULT_REGISTRY


class TestPlayerName(unittest.TestCase):
    def test_empty_names_use_the_default(self):
        for raw_name in (None, "", "   "):
            with self.subTest(raw_name=raw_name):
                self.assertEqual(sanitize_player_name(raw_name), DEFAULT_PLAYER_NAME)

    def test_trims_and_cuts_at_the_limit(self):
        self.assertEqual(sanitize_player_name("  Ana  "), "Ana")
        self.assertEqual(sanitize_player_name("x" * 40), "x" * MAX_PLAYER_NAME_LENGTH)
        self.assertEqual(sanitize_player_name("a" * 15 + " bc"), "a" * 15)


class TestChallengeCompletion(unittest.TestCase):
    def test_rank_b_then_s_pays_the_same_as_s_at_once(self):
        mastery = {}
        first = DEFAULT_COMPLETION.settle(mastery, CHALLENGE_ID_CH00, MAX_HINT_TIER)
        self.assertEqual(mastery, {}, "o save só muda quando o jogo aplica o resultado")
        self.assertEqual((first.rank, first.grants), (RANK_B, {MENTOR_YARA: 1}))
        mastery[CHALLENGE_ID_CH00] = first.record
        second = DEFAULT_COMPLETION.settle(mastery, CHALLENGE_ID_CH00, NO_HINT)
        self.assertEqual((second.rank, second.grants), (RANK_S, {MENTOR_LIA: 1}))
        mastery[CHALLENGE_ID_CH00] = second.record
        again = DEFAULT_COMPLETION.settle(mastery, CHALLENGE_ID_CH00, NO_HINT)
        self.assertEqual((again.affinity_delta, again.grants), (0, {}))

    def test_challenge_without_affinity_pays_nobody(self):
        self.assertEqual(DEFAULT_COMPLETION.settle({}, CHALLENGE_ID_LOOP_SUM, NO_HINT).grants, {})

    def test_failed_tests_over_the_limit_take_only_the_s(self):
        limit = DEFAULT_REGISTRY.get(CHALLENGE_ID_LOOP_SUM).definition.max_failed_tests_for_s
        self.assertEqual(DEFAULT_COMPLETION.settle({}, CHALLENGE_ID_LOOP_SUM, NO_HINT, limit + 1).rank, RANK_A)

    def test_unregistered_challenge(self):
        record = {KEY_RANK: RANK_S, KEY_AFFINITY_AWARDED: 2}
        self.assertEqual(DEFAULT_COMPLETION.settle({}, "missing", NO_HINT), CompletionOutcome(RANK_S, 2, record, {}))
        self.assertEqual(
            DEFAULT_COMPLETION.settle({}, "missing", NO_HINT, mentor_ids=MENTOR_YARA).grants, {MENTOR_YARA: 2}
        )

    def test_affinity_never_goes_below_zero(self):
        self.assertEqual(DEFAULT_BOND.add_points(1, 2), 3)
        self.assertEqual(DEFAULT_BOND.add_points(1, -5), 0)


class TestExitRoute(unittest.TestCase):
    def test_route_by_context(self):
        self.assertIs(resolve_exit_route(is_replay=True, is_training=False), ExitRoute.CLOSE_REPLAY)
        self.assertIs(resolve_exit_route(is_replay=False, is_training=True), ExitRoute.LEAVE_TRAINING)
        self.assertIs(resolve_exit_route(is_replay=False, is_training=False), ExitRoute.OPEN_GAME_MENU)

    def test_asks_only_when_work_would_be_lost(self):
        self.assertTrue(needs_exit_confirmation(ExitRoute.CLOSE_REPLAY, has_progress=True))
        self.assertTrue(needs_exit_confirmation(ExitRoute.LEAVE_TRAINING, has_progress=True))
        self.assertFalse(needs_exit_confirmation(ExitRoute.CLOSE_REPLAY, has_progress=False))
        self.assertFalse(needs_exit_confirmation(ExitRoute.OPEN_GAME_MENU, has_progress=True))


if __name__ == "__main__":
    unittest.main()
