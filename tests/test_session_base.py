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
from engines.challenges.import_hour.content import CHALLENGE_ID_IMPORT_HOUR
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.training_extras.sr_stock import CHALLENGE_ID_EXTRA_SR_STOCK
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
    FILE_BESIDE,
    FILE_DONE,
    FILE_OPEN,
    FILE_UPCOMING,
    SCREEN_CODE_FIX,
    SCREEN_LOGIC_BLOCKS,
    SCREEN_LOOP_BLOCKS,
    create_challenge_session,
    list_project_files,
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

    def _is_draft_valid(self):
        return True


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

    def test_praise_leaves_the_card_when_the_code_changes(self):
        session = FakeAnswerSession()
        pretest = session.mentor_panel.content(LANG_EN)
        session.set_answer(CORRECT_ANSWER)
        session.run_tests()
        self.assertNotEqual(session.mentor_panel.content(LANG_EN), pretest)
        session.set_answer(CORRECT_ANSWER)
        self.assertEqual(session.mentor_panel.content(LANG_EN), pretest)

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


class TestFilterEditor(unittest.TestCase):
    """O desafio 1 aparece como um arquivo Python editado linha a linha."""

    def setUp(self):
        self.session = create_challenge_session(CHALLENGE_ID_CH00)

    def test_rules_read_as_valid_python(self):
        lines = self.session.code_lines()
        self.assertEqual(self.session.test_command, "> python test_bag_filter.py")
        self.assertEqual([line.line_no for line in lines], list(range(1, 8)))
        self.assertEqual(lines[1].code, '    if rarity == "C":')
        self.assertEqual(lines[2].code, '        return "SELL"')
        self.assertEqual(lines[3].code, "    else:")
        self.session.move_down(1)
        lines = self.session.code_lines()
        compile("\n".join(line.code for line in lines), "bag_filter.py", "exec")

    def test_picker_edits_the_line_and_moves_the_cursor(self):
        self.session.run_tests()
        self.session.toggle_line_picker("condition_1")
        self.assertEqual((self.session.open_line_index, self.session.cursor_line_no), (3, 4))
        codes = [option.code.strip() for option in self.session.line_options("condition_1")]
        self.assertIn('elif rarity in ("R", "SR"):', codes)
        self.assertIn("else:", codes)
        self.session.choose_line_option("condition_1", 'rarity == "SR"')
        self.assertIsNone(self.session.open_line_id)
        self.assertTrue(self.session.has_untested_edits)
        self.assertEqual(self.session.edited_count, 1)
        self.session.reset_draft()
        self.assertEqual((self.session.edited_count, self.session.cursor_line_no), (0, 1))

    def test_only_condition_lines_move_and_moving_closes_the_picker(self):
        moves = [line.move for line in self.session.code_lines() if line.move]
        free_directions = [(move.can_move_up, move.can_move_down) for move in moves]
        self.assertEqual(free_directions, [(False, True), (True, True), (True, False)])
        self.session.toggle_line_picker("condition_0")
        self.session.move_down(0)
        self.assertIsNone(self.session.open_line_id)

    def test_unknown_line_is_ignored(self):
        self.session.toggle_line_picker("condition_9")
        self.assertIsNone(self.session.open_line_id)
        self.assertEqual(self.session.line_options("condition_9"), [])


class TestProjectFiles(unittest.TestCase):
    """O painel do projeto mostra os arquivos reais do capítulo e o progresso neles."""

    def test_chapter_files_show_done_open_and_upcoming(self):
        files = list_project_files(create_challenge_session(CHALLENGE_ID_LOOP_SUM))
        self.assertEqual([file.name for file in files], ["bag_filter.py", "sell_total.py", "report.py"])
        self.assertEqual([file.state for file in files], [FILE_DONE, FILE_OPEN, FILE_UPCOMING])
        self.assertEqual([file.is_open for file in files], [False, True, False])

    def test_training_shows_only_its_own_file(self):
        files = list_project_files(create_challenge_session(CHALLENGE_ID_EXTRA_SR_STOCK))
        self.assertEqual([(file.name, file.state) for file in files], [("sr_stock.py", FILE_OPEN)])

    def test_files_opened_or_imported_by_the_code_are_listed(self):
        files = list_project_files(create_challenge_session(CHALLENGE_ID_IMPORT_HOUR))
        beside = [file.name for file in files if file.state == FILE_BESIDE]
        self.assertIn("local_time.py", beside)

    def test_outside_the_story_the_panel_claims_no_progress(self):
        in_training = list_project_files(create_challenge_session(CHALLENGE_ID_LOOP_SUM), is_training=True)
        in_replay = list_project_files(create_challenge_session(CHALLENGE_ID_LOOP_SUM, is_replay=True))
        for files in (in_training, in_replay):
            self.assertEqual([(file.name, file.state) for file in files], [("sell_total.py", FILE_OPEN)])


if __name__ == "__main__":
    unittest.main()
