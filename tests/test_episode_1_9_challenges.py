"""Desafios 1.9 A (escrever um teste) e 1.9 B (fechamento da semana)."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.first_assert.rules as first
import engines.challenges.weekly_report.rules as weekly
from engines.challenges.first_assert.engine import FirstAssertEngine
from engines.challenges.first_assert.session import FirstAssertSession
from engines.challenges.weekly_report.content import CHALLENGE_ID_WEEKLY_REPORT, WEEKLY_REPORT_DEFINITION
from engines.challenges.weekly_report.engine import WeeklyReportEngine
from engines.challenges.weekly_report.session import WeeklyReportSession
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.typed_engine import MAX_PIECE_CHARS
from engines.core.typed_output import shown_actual
from engines.registry import resume_or_create_session
from engines.screenplay.chapter_01.ep9 import FIRST_ASSERT, WEEKLY_REPORT

ASSERT = "assert result == 3"
CLEAN = 'name = player["name"].strip().lower()'
CHECK = 'if int(player["matches"]) > 0:'
KEEP = "active.append(name)"
REPORT = 'report = f"Active: {len(active)}"'
ANSWER = (CLEAN, CHECK, KEEP, REPORT)
INDENTS = (*weekly.RIGHT_INDENTS, 0)
SCENE_RESULTS = ("40112", "40,112")


def tested(piece):
    session = FirstAssertSession()
    session.set_piece(first.LINE_ASSERT, piece)
    return session.run_tests()


def report_session(changes=None, indents=INDENTS):
    """The right report with some of its lines changed: `{line position: text}`."""
    session = WeeklyReportSession()
    pieces = [(changes or {}).get(position, piece) for position, piece in enumerate(ANSWER)]
    for slot, piece, level in zip(session.engine.slots, pieces, indents, strict=True):
        session.set_piece(slot.line_id, piece)
        session.indent_line(slot.line_id, level)
    return session


class TestFirstAssert(unittest.TestCase):
    CASES = (
        ("print(result)", first.ERR_NO_ASSERT),
        ("result == 3", first.ERR_NO_ASSERT),
        ("", first.ERR_NO_ASSERT),
        ("assert result = 3", first.ERR_SINGLE_EQUALS),
        ("assert result == 5", first.ERR_WRONG_ANSWER),
        ("assert result == 2", first.ERR_WRONG_ANSWER),
        ("assert result > 0", first.ERR_TOO_LOOSE),
        ("assert result >= 3", first.ERR_TOO_LOOSE),
        ("assert result <= 3", first.ERR_TOO_LOOSE),
        ("assert True", first.ERR_TOO_LOOSE),
        ("assert total == 3", first.ERR_PYTHON),
        ("assert result == '3'", first.ERR_TEXT_ANSWER),
        ("assert result != 3", first.ERR_WRONG_ANSWER),
        ("Assert result == 3", first.ERR_PYTHON),
        ("if result == 3:", first.ERR_PYTHON),
        ("assert result => 3", first.ERR_PYTHON),
    )

    def test_each_mistake_has_its_error(self):
        for piece, error_code in self.CASES:
            with self.subTest(piece=piece):
                self.assertEqual(tested(piece).error_code, error_code)

    def test_every_error_is_covered_and_has_its_line(self):
        self.assertEqual({error_code for _piece, error_code in self.CASES}, set(first.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(first.ERROR_MENTOR_DISPATCH), set(FIRST_ASSERT.feedback))

    def test_right_answers_pass(self):
        for piece in (ASSERT, "assert 3 == result", "assert(result == 3)"):
            with self.subTest(piece=piece):
                self.assertTrue(tested(piece).passed)

    def test_the_answer_by_hand_is_the_one_of_the_witnesses(self):
        self.assertEqual(sum(1 for _name, matches in first.WITNESSES if matches > 0), 3)
        self.assertEqual(len(first.WITNESSES), 5)

    def test_a_broken_function_must_be_stopped_by_the_test(self):
        rows = tested(ASSERT).rows_preview
        self.assertEqual([row.actual for row in rows], [first.PASSED, first.CAUGHT, first.CAUGHT])

    def test_the_command_does_not_repeat_the_test_prefix(self):
        self.assertEqual(FirstAssertSession().test_command, "> python test_count.py")
        self.assertEqual(WeeklyReportSession().test_command, "> python test_weekly.py")

    def test_two_printed_lines_fit_in_one_row_of_the_terminal(self):
        row = FirstAssertSession().run_tests().rows_preview[0]
        self.assertEqual(shown_actual(row, False), "3 ⏎ 1·passed")

    def test_the_function_under_test_has_the_name_the_player_chose(self):
        lines = FirstAssertEngine("wake_up_players").given_lines
        self.assertEqual(lines[0], "def wake_up_players(players):")
        self.assertEqual(lines[-1], "result = wake_up_players(witnesses)")

    def test_the_field_is_the_line_the_prompt_names(self):
        self.assertEqual([line.line_no for line in FirstAssertSession().code_lines() if line.line_id], [13])


class TestWeeklyReport(unittest.TestCase):
    CASES = (
        ({1: ""}, weekly.ERR_NO_CHECK),
        ({2: ""}, weekly.ERR_NOT_KEPT),
        ({0: ""}, weekly.ERR_NO_NAME),
        ({3: ""}, weekly.ERR_NO_REPORT),
        ({1: 'if player["matches"] > 0:'}, weekly.ERR_TEXT_NUMBER),
        ({3: 'report = "Active: {len(active)}"'}, weekly.ERR_WITHOUT_F),
        ({2: "active.append(player)"}, weekly.ERR_KEPT_CARD),
        ({1: 'if int(player["matches"]) >= 0:'}, weekly.ERR_ZERO_COUNTS),
        ({0: 'name = player["name"]'}, weekly.ERR_NAME_NOT_CLEAN),
        ({0: 'name = player["name"].lower()'}, weekly.ERR_NAME_NOT_CLEAN),
        ({0: 'name = player["name"].strip()'}, weekly.ERR_NAME_NOT_CLEAN),
        ({2: "active = [name]"}, weekly.ERR_REPORT_DIFFERS),
        ({3: 'report = f"Active: {active}"'}, weekly.ERR_REPORT_DIFFERS),
        ({1: CHECK[:-1]}, weekly.ERR_PYTHON),
        ({0: "name = player[name].strip().lower()"}, weekly.ERR_PYTHON),
        ({2: 'active.append(player["name"])'}, weekly.ERR_REPORT_DIFFERS),
        ({3: 'report = f"active: {len(active)}"'}, weekly.ERR_REPORT_DIFFERS),
        ({3: 'report = f"Active:{len(active)}"'}, weekly.ERR_REPORT_DIFFERS),
    )

    def test_indentation_typed_as_spaces_fits_in_the_field(self):
        session = WeeklyReportSession()
        typed_lines = (
            '    name = player["name"].strip().lower()',
            '    if int(player["matches"]) > 0:',
            "        active.append(name)",
            'report = f"Active: {len(active)}"',
        )
        for slot, piece in zip(session.engine.slots, typed_lines, strict=True):
            session.set_piece(slot.line_id, piece)
        session.run_tests()
        self.assertTrue(session.can_complete)

    def test_each_mistake_has_its_error(self):
        for changes, error_code in self.CASES:
            with self.subTest(changes=changes):
                self.assertEqual(report_session(changes).run_tests().error_code, error_code)

    def test_a_line_in_the_wrong_house_is_an_indent_error(self):
        for indents in ((0, 1, 2, 0), (1, 0, 1, 0), (1, 1, 1, 0), (1, 1, 0, 0), (0, 0, 0, 0)):
            with self.subTest(indents=indents):
                self.assertEqual(report_session(indents=indents).run_tests().error_code, weekly.ERR_WRONG_INDENT)

    def test_every_error_is_covered_and_has_its_line(self):
        covered = {error_code for _changes, error_code in self.CASES} | {weekly.ERR_WRONG_INDENT}
        self.assertEqual(covered, set(weekly.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(weekly.ERROR_MENTOR_DISPATCH), set(WEEKLY_REPORT.feedback))

    def test_right_answers_pass(self):
        for changes in ({}, {0: 'name = player["name"].lower().strip()'}, {1: 'if int(player["matches"]) >= 1:'}):
            with self.subTest(changes=changes):
                self.assertTrue(report_session(changes).run_tests().passed)

    def test_the_right_block_is_at_a_different_place_in_every_field(self):
        engine = WeeklyReportEngine()
        positions = [
            [engine.block_code(token, "") for token in slot.blocks].index(piece)
            for slot, piece in zip(engine.slots, ANSWER, strict=True)
        ]
        self.assertEqual(positions, [3, 2, 1, 2])

    def test_it_closes_the_chapter_with_no_new_note(self):
        self.assertIsNone(WEEKLY_REPORT_DEFINITION.briefing.note_id)

    def test_save_and_load_keep_text_and_indentation(self):
        saved = pickle.dumps(report_session())
        loaded = resume_or_create_session(pickle.loads(saved), CHALLENGE_ID_WEEKLY_REPORT)
        self.assertEqual(tuple(loaded.indent_levels.values()), INDENTS)
        self.assertTrue(loaded.run_tests().passed)


class TestNothingGivenAway(unittest.TestCase):
    def test_answers_fit_the_fields_and_no_hint_has_them(self):
        for lines, answers in ((FIRST_ASSERT, (ASSERT,)), (WEEKLY_REPORT, ANSWER)):
            self.assertTrue(all(len(answer) <= MAX_PIECE_CHARS for answer in answers))
            for language in SUPPORTED_LANGUAGES:
                texts = [hint[language] for hint in lines.hints.values()] + [lines.briefing.example]
                self.assertFalse([text for text in texts for answer in answers if answer in text])

    def test_no_challenge_reveals_the_result_of_the_scene(self):
        for lines in (FIRST_ASSERT, WEEKLY_REPORT):
            shown = "\n".join([*lines.prompt.values(), lines.briefing.example])
            self.assertFalse([number for number in SCENE_RESULTS if number in shown])


if __name__ == "__main__":
    unittest.main()
