"""Unit tests for the shared challenge micro-engine pieces.

Covers `ChallengeSessionBase` (Test -> Complete flow), `combine_mastery_ranks`,
`screen_for_challenge` and `ChallengeDefinition.awards_affinity`.
"""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.core.base import BaseChallengeEngine, ChallengeRegistry
from engines.core.contracts import (
    LANG_EN,
    LANG_PT_BR,
    MAX_HINT_TIER,
    MODE_CODE_FIX,
    MODE_LOGIC_BLOCKS,
    MODE_LOOP_BLOCKS,
    NO_HINT,
    PAYLOAD_CHALLENGE_ID,
    PAYLOAD_FAILED_ATTEMPTS,
    PAYLOAD_MAX_HINT_TIER,
    ChallengeDefinition,
    ChallengeResult,
)
from engines.core.mentor_panel import (
    PANEL_TONE_ERROR,
    PANEL_TONE_HINT,
    PANEL_TONE_NEUTRAL,
    PANEL_TONE_PASS,
    PANEL_TONE_STALE,
)
from engines.core.run_state import RunState
from engines.core.session_base import ChallengeSessionBase
from engines.progression.services.mastery import RANK_A, RANK_B, RANK_S, combine_mastery_ranks, compute_mastery_rank
from engines.registry import (
    SCREEN_CODE_FIX,
    SCREEN_LOGIC_BLOCKS,
    SCREEN_LOOP_BLOCKS,
    create_challenge_session,
    resume_or_create_session,
    screen_for_challenge,
)

FAKE_ID = "fake_answer_challenge"
CORRECT_ANSWER = 42
WRONG_ANSWER = 7
MENTOR = "lia"
EXPRESSION = "explaining"
PRETEST = {LANG_PT_BR: "Testa primeiro!", LANG_EN: "Test first!"}


def _definition(challenge_id=FAKE_ID, mode=MODE_LOGIC_BLOCKS, awards_affinity=True):
    hint = {LANG_PT_BR: "dica", LANG_EN: "hint"}
    return ChallengeDefinition(
        challenge_id=challenge_id,
        arc=0,
        mentor_id=MENTOR,
        mode=mode,
        title={LANG_PT_BR: "t"},
        prompt={LANG_PT_BR: "p"},
        hints={1: hint, 2: hint, 3: hint},
        pretest_mentor=(MENTOR, EXPRESSION),
        pretest_message=PRETEST,
        awards_affinity=awards_affinity,
    )


class FakeAnswerEngine(BaseChallengeEngine):
    """Passes only when the submission equals CORRECT_ANSWER."""

    def __init__(self, definition=None):
        self.definition = definition or _definition()

    def default_submission(self):
        return WRONG_ANSWER

    def evaluate(self, submission, language=LANG_PT_BR, max_hint_tier=0):
        passed = submission == CORRECT_ANSWER
        return ChallengeResult(
            passed=passed,
            rows_preview=[],
            error_code=None if passed else "WRONG",
            mentor_id=MENTOR,
            mentor_expression=EXPRESSION,
            feedback_message="ok" if passed else "no",
            mastery_rank=compute_mastery_rank(max_hint_tier) if passed else None,
        )


class FakeAnswerSession(ChallengeSessionBase):
    def __init__(self, is_replay=False):
        super().__init__(FakeAnswerEngine(), is_replay=is_replay)
        self.answer = self.engine.default_submission()

    def set_answer(self, value):
        self.answer = value
        self._mark_dirty()

    def current_submission(self):
        return self.answer

    def _restore_starter_draft(self):
        self.answer = self.engine.default_submission()


class TestChallengeSessionBase(unittest.TestCase):
    def test_run_state_follows_test_edit_cycle(self):
        session = FakeAnswerSession()
        self.assertIs(session.run_state, RunState.UNTESTED)
        session.run_tests()
        self.assertIs(session.run_state, RunState.FAILED)
        session.set_answer(CORRECT_ANSWER)
        self.assertIs(session.run_state, RunState.STALE)
        session.run_tests()
        self.assertIs(session.run_state, RunState.PASSED)
        self.assertTrue(session.should_animate_results)
        session.reset_draft()
        self.assertIs(session.run_state, RunState.UNTESTED)
        self.assertIsNotNone(session.mentor_panel.completion_blocker(LANG_EN))

    def test_pretest_panel_is_localized_and_neutral(self):
        session = FakeAnswerSession()
        self.assertEqual(session.mentor_panel.content(LANG_EN), (MENTOR, EXPRESSION, "Test first!"))
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_NEUTRAL)
        self.assertFalse(session.can_complete)

    def test_failed_test_counts_attempt_but_not_mastery(self):
        session = FakeAnswerSession()
        session.run_tests()
        self.assertEqual((session.attempts, session.failed_attempts), (1, 1))
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_ERROR)
        session.set_answer(CORRECT_ANSWER)
        session.run_tests()
        self.assertTrue(session.can_complete)
        self.assertEqual(session.last_result.mastery_rank, RANK_S)

    def test_edit_after_passing_test_blocks_complete(self):
        session = FakeAnswerSession()
        session.set_answer(CORRECT_ANSWER)
        session.run_tests()
        session.set_answer(CORRECT_ANSWER)
        self.assertTrue(session.has_untested_edits)
        self.assertFalse(session.can_complete)
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_STALE)
        with self.assertRaises(ValueError):
            session.build_completion_payload()

    def test_hints_cap_and_survive_reset(self):
        session = FakeAnswerSession()
        for _ in range(MAX_HINT_TIER + 2):
            session.request_hint()
        self.assertEqual(session.max_hint_tier, MAX_HINT_TIER)
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_HINT)
        session.set_answer(CORRECT_ANSWER)
        session.reset_draft()
        self.assertEqual(session.answer, WRONG_ANSWER)
        self.assertEqual(session.max_hint_tier, MAX_HINT_TIER)
        self.assertIsNone(session.last_result)

    def test_hint_after_pass_does_not_lower_the_rank(self):
        session = FakeAnswerSession()
        session.set_answer(CORRECT_ANSWER)
        session.run_tests()
        self.assertFalse(session.can_request_hint)
        session.request_hint()
        self.assertEqual(session.max_hint_tier, NO_HINT)
        session.set_answer(WRONG_ANSWER)
        self.assertTrue(session.can_request_hint)

    def test_payload_after_pass(self):
        session = FakeAnswerSession()
        session.request_hint()
        session.run_tests()
        session.set_answer(CORRECT_ANSWER)
        session.run_tests()
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_PASS)
        payload = session.build_completion_payload()
        self.assertEqual(payload[PAYLOAD_CHALLENGE_ID], FAKE_ID)
        self.assertEqual(payload[PAYLOAD_MAX_HINT_TIER], 1)
        self.assertEqual(payload[PAYLOAD_FAILED_ATTEMPTS], 1)
        self.assertEqual(session.last_result.mastery_rank, RANK_A)


class TestCombineMasteryRanks(unittest.TestCase):
    def test_weakest_rank_wins(self):
        self.assertEqual(combine_mastery_ranks([RANK_S, RANK_S, RANK_S]), RANK_S)
        self.assertEqual(combine_mastery_ranks([RANK_S, RANK_A, RANK_S]), RANK_A)
        self.assertEqual(combine_mastery_ranks([RANK_A, RANK_S, RANK_B]), RANK_B)

    def test_empty_or_unknown_is_b(self):
        self.assertEqual(combine_mastery_ranks([]), RANK_B)
        self.assertEqual(combine_mastery_ranks([RANK_S, "X"]), RANK_B)


class TestScreenForChallenge(unittest.TestCase):
    def test_mode_selects_screen(self):
        registry = ChallengeRegistry()
        for challenge_id, mode in (("a", MODE_LOGIC_BLOCKS), ("b", MODE_LOOP_BLOCKS), ("c", MODE_CODE_FIX)):
            registry.register(FakeAnswerEngine(_definition(challenge_id, mode)))
        self.assertEqual(screen_for_challenge("a", registry), SCREEN_LOGIC_BLOCKS)
        self.assertEqual(screen_for_challenge("b", registry), SCREEN_LOOP_BLOCKS)
        self.assertEqual(screen_for_challenge("c", registry), SCREEN_CODE_FIX)

    def test_unknown_challenge_falls_back(self):
        self.assertEqual(screen_for_challenge("missing", ChallengeRegistry()), SCREEN_LOGIC_BLOCKS)


class TestAwardsAffinity(unittest.TestCase):
    def test_no_affinity_means_no_reward_mentors(self):
        self.assertEqual(_definition(awards_affinity=False).effective_reward_mentors, ())
        self.assertEqual(_definition().effective_reward_mentors, (MENTOR,))


class TestResumeSession(unittest.TestCase):
    """O load reabre a tela: a Session da história continua, com rascunho e dicas."""

    def test_story_session_is_resumed(self):
        active = create_challenge_session(CHALLENGE_ID_CH00)
        active.request_hint()
        self.assertIs(resume_or_create_session(active, CHALLENGE_ID_CH00), active)

    def test_replay_other_challenge_or_nothing_active_start_fresh(self):
        active = create_challenge_session(CHALLENGE_ID_CH00)
        replay = resume_or_create_session(active, CHALLENGE_ID_CH00, is_replay=True)
        self.assertIsNot(replay, active)
        self.assertTrue(replay.is_replay)
        self.assertIsNot(resume_or_create_session(active, CHALLENGE_ID_LOOP_SUM), active)
        self.assertEqual(resume_or_create_session(None, CHALLENGE_ID_CH00).max_hint_tier, NO_HINT)


class TestFilterCodeLines(unittest.TestCase):
    """O desafio 1 aparece como código Python no editor."""

    def test_rules_read_as_python(self):
        session = create_challenge_session(CHALLENGE_ID_CH00)
        last = len(session.rules) - 1
        self.assertEqual(session.file_label, "bag_filter.py")
        self.assertEqual(session.condition_code(0), 'rarity == "C"')
        self.assertEqual(session.action_code(0), '"SELL"')
        self.assertTrue(session.is_else_rule(last))
        self.assertEqual(session.condition_code(last), "else")


if __name__ == "__main__":
    unittest.main()
