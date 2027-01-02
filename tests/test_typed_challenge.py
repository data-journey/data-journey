"""Desafio 1.1 A e o editor de dois modos: diagnóstico, rascunhos, foco, save e nomes difíceis."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.greeting_label.content import CHALLENGE_ID_GREETING_LABEL, GREETING_LABEL_DEFINITION
from engines.challenges.greeting_label.engine import GreetingLabelEngine
from engines.challenges.greeting_label.rules import (
    BLOCK_BARE_NAME,
    BLOCK_LABEL,
    BLOCK_QUOTED_LABEL,
    BLOCK_QUOTED_NAME,
    BLOCK_VISITOR,
    CASE_OTHER,
    CASE_PLAYER,
    ERR_EXTRA_IN_PRINT,
    ERR_HARDCODED_NAME,
    ERR_LABEL_NOT_READ,
    ERR_NAME_WITHOUT_QUOTES,
    ERR_ONLY_STORED,
    ERR_OTHER_NAME,
    ERR_PYTHON,
    ERR_QUOTED_LABEL,
    ERR_STILL_VISITOR,
    ERR_TEXT_DIFFERS,
    ERROR_MENTOR_DISPATCH,
    LINE_NAME,
    LINE_PRINT,
    SLOTS,
    other_name,
)
from engines.challenges.greeting_label.session import GreetingLabelSession
from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA
from engines.core.run_state import RunState
from engines.core.typed_editor import EditMode
from engines.core.typed_engine import MAX_PIECE_CHARS, show_spaces
from engines.core.typed_output import first_error, shown_actual, shown_expected
from engines.registry import SCREEN_TYPED_PIECE, resume_or_create_session, screen_for_challenge
from engines.screenplay.chapter_01.ep1 import GREETING_LABEL
from engines.screenplay.ui_labels import GREETING_CASE_LABELS

NAME = "Ana"
RIGHT_PIECES = ('"Ana"', "player_name")


class TestEnterKey(unittest.TestCase):
    def test_enter_reaches_the_field_before_the_mentor_buttons(self):
        """No Ren'Py, o último filho da tela recebe a tecla primeiro: o mouse parado na mentora roubava o Enter."""
        with open(os.path.join(GAME_DIR, "screens", "dj_ide_window.rpy"), encoding="utf-8") as file:
            screen = file.read()
        confirm_key = 'key ["K_RETURN", "K_KP_ENTER"] action DJInvoke(dj_confirm_field, session, active_lang)'
        self.assertGreater(screen.index(confirm_key), screen.index("use dj_mentor_card"))


def typed(name_piece, print_piece, player_name=NAME):
    session = GreetingLabelSession()
    session.set_player_name(player_name)
    session.set_piece(LINE_NAME, name_piece)
    session.set_piece(LINE_PRINT, print_piece)
    return session


def built(name_token, print_token, player_name=NAME):
    session = GreetingLabelSession()
    session.set_player_name(player_name)
    session.switch_mode()
    session.choose_line_option(LINE_NAME, name_token)
    session.choose_line_option(LINE_PRINT, print_token)
    return session


class TestDiagnosis(unittest.TestCase):
    CASES = (
        ('"VISITOR"', '"VISITOR"', ERR_STILL_VISITOR, LINE_NAME),
        ('"VISITOR"', "player_name", ERR_STILL_VISITOR, LINE_NAME),
        ("Ana", "player_name", ERR_NAME_WITHOUT_QUOTES, LINE_NAME),
        ("7", "player_name", ERR_NAME_WITHOUT_QUOTES, LINE_NAME),
        ('"Ana"', '"VISITOR"', ERR_ONLY_STORED, LINE_PRINT),
        ('"Ana"', '"Ana"', ERR_HARDCODED_NAME, LINE_PRINT),
        ('"VISITOR"', '"Ana"', ERR_HARDCODED_NAME, LINE_PRINT),
        ('"Ana"', '"player_name"', ERR_QUOTED_LABEL, LINE_PRINT),
        ('"Ana"', "", ERR_LABEL_NOT_READ, LINE_PRINT),
        ('"Ana"', '"Bento"', ERR_LABEL_NOT_READ, LINE_PRINT),
        ('"Bento"', "player_name", ERR_OTHER_NAME, LINE_NAME),
        ('"Bia"', "player_name", ERR_OTHER_NAME, LINE_NAME),
        ('"Anna"', "player_name", ERR_OTHER_NAME, LINE_NAME),
        ('"ana"', "player_name", ERR_TEXT_DIFFERS, LINE_NAME),
        ('"Ana "', "player_name", ERR_TEXT_DIFFERS, LINE_NAME),
        ('"Ana"', '"Bento", player_name', ERR_EXTRA_IN_PRINT, LINE_PRINT),
        ("", "player_name", ERR_PYTHON, LINE_NAME),
        ('"Ana', "player_name", ERR_PYTHON, LINE_NAME),
        ('"Ana"', "Ana", ERR_PYTHON, LINE_PRINT),
        ('"Ana"', "playername", ERR_PYTHON, LINE_PRINT),
        ('open("x")', "player_name", ERR_PYTHON, LINE_NAME),
    )

    def test_each_mistake_has_its_error_and_line(self):
        for name_piece, print_piece, error_code, line_id in self.CASES:
            with self.subTest(name=name_piece, printed=print_piece):
                session = typed(name_piece, print_piece)
                self.assertEqual(session.run_tests().error_code, error_code)
                self.assertEqual([line.line_id for line in session.code_lines() if line.is_flagged], [line_id])

    def test_every_error_is_covered_here(self):
        self.assertEqual({case[2] for case in self.CASES}, set(ERROR_MENTOR_DISPATCH))

    def test_every_error_and_pass_has_a_line_from_lia(self):
        needed = set(ERROR_MENTOR_DISPATCH) | {FEEDBACK_PASS_HIGH, FEEDBACK_PASS_B}
        self.assertEqual(set(GREETING_LABEL.feedback), needed)
        self.assertEqual({mentor for mentor, _expression in ERROR_MENTOR_DISPATCH.values()}, {MENTOR_LIA})
        self.assertEqual(GreetingLabelSession().hint_mentor(2)[0], MENTOR_LIA)

    def test_right_answers_pass_with_either_quote(self):
        for name_piece in ('"Ana"', "'Ana'", ' "Ana" '):
            self.assertTrue(typed(name_piece, " player_name ").run_tests().passed)

    def test_rows_keep_expected_actual_and_error(self):
        own_row, other_row = typed('"Ana', "player_name").run_tests().rows_preview
        self.assertEqual((own_row.case_id, own_row.actual, own_row.error.line_no), (CASE_PLAYER, "", 1))
        self.assertEqual((other_row.case_id, other_row.actual), (CASE_OTHER, "Good morning, Bia"))
        self.assertEqual(set(GREETING_CASE_LABELS), {CASE_PLAYER, CASE_OTHER})

    def test_spaces_become_visible(self):
        self.assertEqual(show_spaces("a  b "), "a··b·")


class TestDifficultNames(unittest.TestCase):
    NAMES = ("Ana Clara", "José", "さくら", 'Zé "Bug"', "back\\slash", "{x}", "VISITOR", "player_name", "Bia", "7")

    def test_blocks_solve_the_challenge_for_any_name(self):
        for name in self.NAMES:
            with self.subTest(name=name):
                self.assertTrue(built(BLOCK_QUOTED_NAME, BLOCK_LABEL, name).run_tests().passed)
                self.assertFalse(built(BLOCK_BARE_NAME, BLOCK_LABEL, name).run_tests().passed)
                self.assertFalse(built(BLOCK_QUOTED_NAME, BLOCK_QUOTED_LABEL, name).run_tests().passed)
                self.assertFalse(built(BLOCK_QUOTED_NAME, BLOCK_QUOTED_NAME, name).run_tests().passed)
                self.assertNotEqual(other_name(name), name)

    def test_player_called_visitor_is_told_about_the_print(self):
        self.assertEqual(built(BLOCK_VISITOR, BLOCK_VISITOR, "VISITOR").run_tests().error_code, ERR_ONLY_STORED)


class TestTwoModes(unittest.TestCase):
    def test_switching_keeps_both_drafts(self):
        session = typed(*RIGHT_PIECES)
        session.switch_mode()
        self.assertIs(session.edit_mode, EditMode.BLOCKS)
        self.assertEqual([line.piece for line in session.code_lines()], ['"VISITOR"', '"VISITOR"'])
        session.choose_line_option(LINE_NAME, BLOCK_BARE_NAME)
        session.switch_mode()
        self.assertEqual([line.piece for line in session.code_lines()], list(RIGHT_PIECES))
        session.switch_mode()
        self.assertEqual(session.code_lines()[0].code, "player_name = Ana")

    def test_switching_to_different_code_asks_for_a_new_test(self):
        session = typed(*RIGHT_PIECES)
        session.run_tests()
        session.switch_mode()
        self.assertIs(session.run_state, RunState.STALE)
        self.assertFalse(session.can_complete)

    def test_switching_to_the_same_code_keeps_the_result(self):
        session = GreetingLabelSession()
        session.run_tests()
        session.switch_mode()
        self.assertIs(session.run_state, RunState.FAILED)

    def test_both_modes_pay_the_same_rank(self):
        ranks = {
            session.run_tests().mastery_rank
            for session in (typed(*RIGHT_PIECES), built(BLOCK_QUOTED_NAME, BLOCK_LABEL))
        }
        self.assertEqual(ranks, {"S"})

    def test_picker_belongs_to_the_blocks_mode(self):
        session = GreetingLabelSession()
        session.toggle_line_picker(LINE_NAME)
        self.assertIsNone(session.open_line_id)
        session.switch_mode()
        session.toggle_line_picker(LINE_NAME)
        self.assertEqual(session.open_line_id, LINE_NAME)
        session.switch_mode()
        self.assertIsNone(session.open_line_id)

    def test_block_answers_are_among_wrong_ones(self):
        for slot in SLOTS:
            self.assertIn(slot.starter_block, slot.blocks)
            self.assertGreaterEqual(len(slot.blocks), 3)


class TestTyping(unittest.TestCase):
    def test_same_text_is_not_an_edit(self):
        session = GreetingLabelSession()
        session.run_tests()
        session.set_piece(LINE_NAME, '"VISITOR"')
        self.assertIs(session.run_state, RunState.FAILED)
        session.set_piece(LINE_NAME, '"Ana"')
        self.assertIs(session.run_state, RunState.STALE)

    def test_long_text_is_cut(self):
        session = GreetingLabelSession()
        session.set_piece(LINE_NAME, "x" * 100)
        self.assertEqual(len(session.typed_pieces[LINE_NAME]), MAX_PIECE_CHARS)

    def test_tab_goes_around_the_fields(self):
        session = GreetingLabelSession()
        self.assertEqual((session.active_line_id, session.is_on_last_line), (LINE_NAME, False))
        session.focus_next_line()
        self.assertEqual((session.active_line_id, session.is_on_last_line), (LINE_PRINT, True))
        session.focus_next_line()
        self.assertEqual(session.active_line_id, LINE_NAME)

    def test_restore_clears_both_drafts(self):
        session = typed(*RIGHT_PIECES)
        restored_before = session.restore_count
        session.reset_draft()
        self.assertFalse(session.has_progress)
        self.assertGreater(session.restore_count, restored_before)

    def test_progress_counts_the_draft_off_screen(self):
        session = typed(*RIGHT_PIECES)
        session.switch_mode()
        self.assertTrue(session.has_progress)

    def test_pending_rows_use_the_badge_name(self):
        session = GreetingLabelSession()
        session.set_player_name(NAME)
        self.assertEqual([row.expected for row in session.results.rows()], ["Good morning, Ana", "Good morning, Bia"])


class TestTerminalOutput(unittest.TestCase):
    def test_failed_row_marks_its_spaces_until_the_code_changes(self):
        session = typed('"Ana "', "player_name")
        session.run_tests()
        row = session.results.rows()[0]
        self.assertEqual(
            (shown_expected(row, False), shown_actual(row, False)), ("Good·morning,·Ana", "Good·morning,·Ana·")
        )
        self.assertEqual((shown_expected(row, True), shown_actual(row, True)), ("Good morning, Ana", None))

    def test_passed_row_is_shown_as_printed(self):
        session = typed(*RIGHT_PIECES)
        session.run_tests()
        self.assertEqual(shown_actual(session.results.rows()[0], False), "Good morning, Ana")

    def test_python_error_is_explained_only_for_the_tested_code(self):
        session = typed('"Ana"', "player_na")
        session.run_tests()
        rows = session.results.rows()
        self.assertEqual(first_error(rows, False).line_no, 2)
        self.assertIsNone(first_error(rows, True))
        self.assertIsNone(shown_actual(rows[0], False))

    def test_line_break_never_reaches_the_code(self):
        session = typed('"Ana"', "\n}")
        session.run_tests()
        self.assertEqual(session.typed_pieces[LINE_PRINT], "}")
        self.assertTrue(session.code_lines()[1].is_flagged)

    def test_every_test_has_a_label(self):
        session = GreetingLabelSession()
        self.assertEqual(set(session.case_labels), {row.case_id for row in session.results.rows()})


class TestSaveAndRegistry(unittest.TestCase):
    def test_edit_modes_keep_the_value_written_in_old_saves(self):
        self.assertEqual([mode.value for mode in EditMode], ["type", "blocks"])

    def test_save_and_load_keep_everything_typed(self):
        session = typed('"Ana"', "player_na")
        session.focus_line(LINE_PRINT)
        session.run_tests()
        session.switch_mode()
        loaded = resume_or_create_session(pickle.loads(pickle.dumps(session)), CHALLENGE_ID_GREETING_LABEL)
        self.assertEqual(loaded.typed_pieces, {LINE_NAME: '"Ana"', LINE_PRINT: "player_na"})
        self.assertEqual((loaded.player_name, loaded.edit_mode, loaded.attempts), (NAME, EditMode.BLOCKS, 1))
        self.assertEqual(loaded.active_line_id, LINE_PRINT)

    def test_removed_block_goes_back_to_the_starter(self):
        session = built(BLOCK_QUOTED_NAME, BLOCK_LABEL)
        session.block_tokens[LINE_NAME] = "block_from_an_old_version"
        loaded = resume_or_create_session(pickle.loads(pickle.dumps(session)), CHALLENGE_ID_GREETING_LABEL)
        self.assertEqual(loaded.block_tokens[LINE_NAME], BLOCK_VISITOR)

    def test_definition(self):
        self.assertEqual(screen_for_challenge(CHALLENGE_ID_GREETING_LABEL), SCREEN_TYPED_PIECE)
        self.assertEqual(GREETING_LABEL_DEFINITION.arc, ARC_INDEX_CH01)
        self.assertEqual(GREETING_LABEL_DEFINITION.max_failed_tests_for_s, CH01_MAX_FAILED_TESTS_FOR_S)
        self.assertEqual(GREETING_LABEL_DEFINITION.effective_reward_mentors, ())

    def test_expected_line_never_shows_the_answer(self):
        for language in SUPPORTED_LANGUAGES:
            self.assertNotIn("player_name", GreetingLabelEngine().expected_lines(language)[0])


if __name__ == "__main__":
    unittest.main()
