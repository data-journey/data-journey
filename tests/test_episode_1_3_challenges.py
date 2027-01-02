"""Desafios 1.3 A (tipos e int) e 1.3 B (comparação): diagnóstico, blocos, save e a base de casos fixos."""

import os
import pickle
import sys
import unittest
from unittest import mock

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.goal_check import rules as goal
from engines.challenges.goal_check.content import CHALLENGE_ID_GOAL_CHECK, GOAL_CHECK_DEFINITION
from engines.challenges.goal_check.engine import GoalCheckEngine
from engines.challenges.goal_check.session import GoalCheckSession
from engines.challenges.shared.chapter_01 import CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S as LIMIT
from engines.challenges.shared.crooked_names import CROOKED_NAME_CASES
from engines.challenges.total_gems import rules as total
from engines.challenges.total_gems.content import CHALLENGE_ID_TOTAL_GEMS, TOTAL_GEMS_DEFINITION
from engines.challenges.total_gems.engine import TotalGemsEngine
from engines.challenges.total_gems.session import TotalGemsSession
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
from engines.core.typed_engine import MAX_PIECE_CHARS
from engines.python_runner.errors import ErrorKind, RunError
from engines.python_runner.runner import RunOutcome
from engines.registry import DEFAULT_REGISTRY, SCREEN_TYPED_PIECE, resume_or_create_session, screen_for_challenge

TOTAL_ANSWER = "int(store_a) + int(store_b)"
GOAL_ANSWER = "total >= goal"
READ_ONLY_LINES = 2


def typed(session_class, piece):
    session = session_class()
    session.set_piece(session.engine.slots[0].line_id, piece)
    return session


class TestTotalGems(unittest.TestCase):
    CASES = (
        ("store_a + store_b", total.ERR_GLUED),
        ('f"{store_a}{store_b}"', total.ERR_GLUED),
        ("int(store_a + store_b)", total.ERR_CONVERTED_LATE),
        ("int (store_a + store_b)", total.ERR_CONVERTED_LATE),
        ("int(store_a, store_b)", total.ERR_PYTHON),
        ("int(store_a) + store_b", total.ERR_HALF_CONVERTED),
        ("store_a + int(store_b)", total.ERR_HALF_CONVERTED),
        ('int("store_a") + int("store_b")', total.ERR_NOT_A_NUMBER),
        ("350", total.ERR_FIXED_TOTAL),
        ('int("300") + int("50")', total.ERR_FIXED_TOTAL),
        ("int(store_a) - int(store_b)", total.ERR_TOTAL_DIFFERS),
        ("float(store_a) + float(store_b)", total.ERR_TOTAL_DIFFERS),
        ("store_a, store_b", total.ERR_TOTAL_DIFFERS),
        ("int(store_a) + int(store_c)", total.ERR_PYTHON),
        ("int(store_a + int(store_b)", total.ERR_PYTHON),
        ("", total.ERR_PYTHON),
        ("int[store_a] + int[store_b]", total.ERR_SQUARE_BRACKETS),
    )

    def test_each_mistake_has_its_error(self):
        for piece, error_code in self.CASES:
            with self.subTest(piece=piece):
                self.assertEqual(typed(TotalGemsSession, piece).run_tests().error_code, error_code)

    def test_every_error_is_covered_here(self):
        self.assertEqual({case[1] for case in self.CASES}, set(total.ERROR_MENTOR_DISPATCH))

    def test_first_test_shows_the_number_of_the_scene(self):
        rows = TotalGemsSession().run_tests().rows_preview
        self.assertEqual((rows[0].actual, rows[0].expected), ("total = 30050", "total = 350"))

    def test_right_answers_pass(self):
        for piece in (TOTAL_ANSWER, "int(store_b) + int(store_a)", "int( store_a )+int( store_b )"):
            with self.subTest(piece=piece):
                self.assertTrue(typed(TotalGemsSession, piece).run_tests().passed)

    def test_lia_gives_every_hint(self):
        self.assertEqual({TotalGemsSession().hint_mentor(tier)[0] for tier in (1, 2, 3)}, {MENTOR_LIA})


class TestGoalCheck(unittest.TestCase):
    CASES = (
        ('"depends"', goal.ERR_DEPENDS),
        ("total > goal", goal.ERR_EXACT_MISSED),
        ("total == goal", goal.ERR_ONLY_EXACT),
        ("total != goal", goal.ERR_NOT_EQUAL),
        ('"a=b"', goal.ERR_NOT_YES_OR_NO),
        ("total <= goal", goal.ERR_REVERSED),
        ("total < goal", goal.ERR_REVERSED),
        ("goal >= total", goal.ERR_REVERSED),
        ("False", goal.ERR_FIXED_ANSWER),
        ('"True"', goal.ERR_FIXED_ANSWER),
        ("total >= 1000", goal.ERR_FIXED_GOAL),
        ("total >= 500", goal.ERR_FIXED_GOAL),
        ("total > 499", goal.ERR_FIXED_GOAL),
        ("total >= 300", goal.ERR_FIXED_GOAL),
        ("total > = goal", goal.ERR_SPLIT_SYMBOL),
        ('"total >= goal"', goal.ERR_QUOTED_QUESTION),
        ("total = goal", goal.ERR_SINGLE_EQUAL),
        ("total => goal", goal.ERR_SWAPPED_SYMBOL),
        ("total =< goal", goal.ERR_SWAPPED_SYMBOL),
        ("total - goal", goal.ERR_NOT_YES_OR_NO),
        ("total >= gol", goal.ERR_PYTHON),
        ("total >=", goal.ERR_PYTHON),
    )

    def test_each_mistake_has_its_error(self):
        for piece, error_code in self.CASES:
            with self.subTest(piece=piece):
                self.assertEqual(typed(GoalCheckSession, piece).run_tests().error_code, error_code)

    def test_every_error_is_covered_here(self):
        self.assertEqual({case[1] for case in self.CASES}, set(goal.ERROR_MENTOR_DISPATCH))

    def test_the_answers_are_no_yes_yes(self):
        rows = typed(GoalCheckSession, GOAL_ANSWER).run_tests().rows_preview
        self.assertEqual([row.actual.split(" = ")[1] for row in rows], ["False", "True", "True"])

    def test_right_answers_pass(self):
        for piece in (GOAL_ANSWER, "goal <= total", "not total < goal", "total>=goal", "(total >= goal)"):
            with self.subTest(piece=piece):
                self.assertTrue(typed(GoalCheckSession, piece).run_tests().passed)

    def test_today_uses_the_total_fixed_in_the_first_challenge(self):
        self.assertEqual(goal.DAYS[goal.CASE_TODAY][0], sum(total.SALES[total.CASE_TODAY]))


class TestBothChallenges(unittest.TestCase):
    CHALLENGES = (
        (CHALLENGE_ID_TOTAL_GEMS, TotalGemsSession, TOTAL_GEMS_DEFINITION, TOTAL_ANSWER, LIMIT, MENTOR_LIA),
        (CHALLENGE_ID_GOAL_CHECK, GoalCheckSession, GOAL_CHECK_DEFINITION, GOAL_ANSWER, LIMIT, MENTOR_YARA),
    )

    def test_definition_and_screen(self):
        for challenge_id, _session_class, definition, _answer, _limit, mentor_id in self.CHALLENGES:
            with self.subTest(challenge_id=challenge_id):
                self.assertEqual(screen_for_challenge(challenge_id), SCREEN_TYPED_PIECE)
                self.assertEqual((definition.mentor_id, definition.effective_reward_mentors), (mentor_id, ()))

    def test_only_one_block_passes_and_trying_them_all_costs_the_s(self):
        for _challenge_id, session_class, _definition, answer, limit, _mentor in self.CHALLENGES:
            slot = session_class().engine.slots[0]
            passing = []
            for token in slot.blocks:
                session = session_class()
                session.switch_mode()
                session.choose_line_option(slot.line_id, token)
                if session.run_tests().passed:
                    passing.append(session.engine.block_code(token, ""))
            self.assertEqual(passing, [answer])
            self.assertLess(limit, len(slot.blocks) - 1)

    def test_answer_fits_the_field_and_no_text_gives_it_away(self):
        for _challenge_id, session_class, definition, answer, _limit, _mentor in self.CHALLENGES:
            self.assertLessEqual(len(answer), MAX_PIECE_CHARS)
            for language in SUPPORTED_LANGUAGES:
                texts = [*session_class().engine.expected_lines(language), definition.briefing.example]
                texts += [hint[language] for hint in definition.hints.values()]
                self.assertFalse([text for text in texts if answer in text])

    def test_only_the_player_line_is_editable(self):
        for _challenge_id, session_class, _definition, _answer, _limit, _mentor in self.CHALLENGES:
            lines = session_class().code_lines()
            self.assertEqual([line.is_editable for line in lines], [False] * READ_ONLY_LINES + [True, False])

    def test_save_and_load_keep_the_text(self):
        for challenge_id, session_class, _definition, answer, _limit, _mentor in self.CHALLENGES:
            loaded = resume_or_create_session(pickle.loads(pickle.dumps(typed(session_class, answer))), challenge_id)
            self.assertIsInstance(loaded, session_class)
            self.assertTrue(loaded.run_tests().passed)


class TestSlowCode(unittest.TestCase):
    def test_slow_code_runs_once_and_fails_every_case(self):
        """Sem isso, o jogo congelava 1 s por caso."""
        slow = RunOutcome(error=RunError(ErrorKind.SLOW, 3))
        with mock.patch("engines.core.fixed_cases.run_code", return_value=slow) as run:
            result = typed(TotalGemsSession, "store_a").run_tests()
        self.assertEqual(run.call_count, 1)
        self.assertEqual({row.error.kind for row in result.rows_preview}, {ErrorKind.SLOW})


class TestFixedCases(unittest.TestCase):
    def engines(self):
        engines = [engine for engine in DEFAULT_REGISTRY._engines.values() if isinstance(engine, FixedCasesEngine)]
        self.assertGreaterEqual(len(engines), len((TotalGemsEngine, GoalCheckEngine)))
        return engines

    def test_the_editor_shows_the_first_case_and_the_starter_block_writes_the_starter(self):
        for engine in self.engines():
            with self.subTest(engine=type(engine).__name__):
                self.assertEqual(engine.given_lines, engine.cases[0].given_lines)
                for slot in engine.slots:
                    self.assertEqual(engine.block_code(slot.starter_block, ""), slot.starter)

    def test_starter_code_fails_with_its_own_line_in_every_language(self):
        for engine in self.engines():
            for language in SUPPORTED_LANGUAGES:
                with self.subTest(engine=type(engine).__name__, language=language):
                    result = engine.evaluate(engine.default_submission(), language)
                    self.assertFalse(result.passed)
                    self.assertEqual(result.feedback_message, engine.feedback_messages[result.error_code][language])

    def test_every_case_has_its_own_id_and_text(self):
        for cases in (total.CASES, goal.CASES, CROOKED_NAME_CASES):
            self.assertEqual(len({case.case_id for case in cases}), len(cases))
            self.assertEqual(len({case.given_lines for case in cases}), len(cases))


if __name__ == "__main__":
    unittest.main()
