"""Desafio 1.1 B (f-string): diagnóstico, linha só de leitura, blocos, save e notas do Capítulo 1."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.challenges.welcome_message.content import (
    CHALLENGE_ID_WELCOME_MESSAGE,
    WELCOME_MESSAGE_DEFINITION,
)
from engines.challenges.welcome_message.engine import WelcomeMessageEngine
from engines.challenges.welcome_message.rules import (
    ACCOUNTS,
    BLOCK_CODE,
    BLOCK_F_STRING,
    BLOCK_SAME_FOR_ALL,
    ERR_DOUBLE_BRACES,
    ERR_GLUED_TEXT,
    ERR_MISSING_BRACES,
    ERR_MISSING_F,
    ERR_ONE_ACCOUNT,
    ERR_PYTHON,
    ERR_SAME_FOR_ALL,
    ERR_TEXT_DIFFERS,
    ERROR_MENTOR_DISPATCH,
    LINE_MESSAGE,
    SLOTS,
)
from engines.challenges.welcome_message.session import WelcomeMessageSession
from engines.core.contracts import MAX_HINT_TIER, SUPPORTED_LANGUAGES
from engines.core.typed_engine import MAX_PIECE_CHARS
from engines.data.glossary import DEFAULT_GLOSSARY
from engines.data.glossary_ch01 import CH01_ENTRIES
from engines.data.glossary_model import (
    NOTE_AND_OR_NOT,
    NOTE_APPEND,
    NOTE_COMPARISON,
    NOTE_DICT,
    NOTE_F_STRING,
    NOTE_FUNCTION,
    NOTE_LIST_INDEX,
    NOTE_LIST_OF_DICTS,
    NOTE_READ_ERROR,
    NOTE_SCOPE,
    NOTE_SLICE,
    NOTE_TEXT_METHODS,
    NOTE_TYPES_INT,
    NOTE_VARIABLE_TEXT,
)
from engines.registry import SCREEN_TYPED_PIECE, resume_or_create_session, screen_for_challenge
from engines.screenplay.ui_labels import BLOCKER_FAILING, BLOCKER_OTHER_WAY

ANSWER = 'f"Welcome, {player_name}!"'
SLIDES_PER_NOTE = 4
CHALLENGE_WORDS = ("player_name", "Welcome", "store_a", "goal", "days_away", "has_played", "top_players", "matches")


def typed(piece):
    session = WelcomeMessageSession()
    session.set_piece(LINE_MESSAGE, piece)
    return session


class TestDiagnosis(unittest.TestCase):
    CASES = (
        ('"Welcome, player!"', ERR_SAME_FOR_ALL),
        ("", ERR_SAME_FOR_ALL),
        ('"Welcome, Test_01!"', ERR_ONE_ACCOUNT),
        ('"Welcome, Capivara!"', ERR_ONE_ACCOUNT),
        ('"Welcome, {player_name}!"', ERR_MISSING_F),
        ('f"Welcome, {{player_name}}!"', ERR_DOUBLE_BRACES),
        ('"Welcome, {{player_name}}!"', ERR_MISSING_F),
        ('f"Welcome, player_name!"', ERR_MISSING_BRACES),
        ("f\"Welcome, {'player_name'}!\"", ERR_MISSING_BRACES),
        ('"Welcome, " + player_name + "!"', ERR_GLUED_TEXT),
        ('"Welcome,", player_name + "!"', ERR_GLUED_TEXT),
        ('f"Welcome, {player_name}"', ERR_TEXT_DIFFERS),
        ('f"Welcome,{player_name}!"', ERR_TEXT_DIFFERS),
        ("player_name", ERR_TEXT_DIFFERS),
        ('f"Welcome, {player_nme}!"', ERR_PYTHON),
        ('f"Welcome, {player_name!"', ERR_PYTHON),
        ("f'Welcome, {player_name}!\"", ERR_PYTHON),
        ('open("x")', ERR_PYTHON),
    )

    def test_each_mistake_has_its_error_on_the_editable_line(self):
        for piece, error_code in self.CASES:
            with self.subTest(piece=piece):
                session = typed(piece)
                self.assertEqual(session.run_tests().error_code, error_code)
                self.assertEqual([line.line_id for line in session.code_lines() if line.is_flagged], [LINE_MESSAGE])

    def test_every_error_is_covered_here(self):
        self.assertEqual({case[1] for case in self.CASES}, set(ERROR_MENTOR_DISPATCH))

    def test_right_output_the_wrong_way_never_says_a_test_failed(self):
        reasons = {}
        for piece in ('"Welcome, " + player_name + "!"', '"Welcome, player!"'):
            session = typed(piece)
            session.run_tests()
            reasons[piece] = session.mentor_panel.completion_blocker("en")
        self.assertEqual(list(reasons.values()), [BLOCKER_OTHER_WAY["en"], BLOCKER_FAILING["en"]])

    def test_right_answers_pass(self):
        for piece in (ANSWER, "f'Welcome, {player_name}!'", 'f"Welcome, { player_name }!"', f" {ANSWER} "):
            with self.subTest(piece=piece):
                self.assertTrue(typed(piece).run_tests().passed)

    def test_answer_fits_the_field(self):
        self.assertLessEqual(len(ANSWER), MAX_PIECE_CHARS)

    def test_each_account_is_one_test(self):
        rows = typed(ANSWER).run_tests().rows_preview
        self.assertEqual([row.actual for row in rows], [f"Welcome, {name}!" for name in ACCOUNTS])
        self.assertEqual(set(WelcomeMessageSession.case_labels), set(ACCOUNTS))

    def test_python_error_points_to_line_2(self):
        rows = typed("oops").run_tests().rows_preview
        self.assertEqual(rows[0].error.line_no, 2)


class TestEditor(unittest.TestCase):
    def test_service_line_is_read_only(self):
        store_line, message_line = WelcomeMessageSession().code_lines()
        self.assertEqual((store_line.line_no, store_line.code), (1, 'player_name = "Test_01"'))
        self.assertFalse(store_line.is_editable or store_line.is_edited or store_line.is_flagged)
        self.assertEqual((message_line.line_no, message_line.is_editable), (2, True))

    def test_enter_tests_and_tab_stays_on_the_only_field(self):
        session = WelcomeMessageSession()
        self.assertTrue(session.is_on_last_line)
        self.assertEqual(session.cursor_line_no, 2)
        session.focus_next_line()
        self.assertEqual(session.active_line_id, LINE_MESSAGE)

    def test_only_one_block_is_right_and_every_wrong_one_is_explained(self):
        for token in BLOCK_CODE:
            with self.subTest(token=token):
                session = WelcomeMessageSession()
                session.switch_mode()
                session.choose_line_option(LINE_MESSAGE, token)
                self.assertEqual(session.run_tests().passed, token == BLOCK_F_STRING)

    def test_starter_block_writes_the_starter(self):
        self.assertEqual(BLOCK_CODE[BLOCK_SAME_FOR_ALL], SLOTS[0].starter)


class TestRankAndSave(unittest.TestCase):
    def test_trying_every_wrong_block_costs_the_s(self):
        self.assertLess(CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S, len(BLOCK_CODE) - 1)

    def test_rank_follows_the_hints(self):
        self.assertEqual(typed(ANSWER).run_tests().mastery_rank, "S")
        session = typed(ANSWER)
        for _tier in range(MAX_HINT_TIER):
            session.request_hint()
        self.assertEqual(session.run_tests().mastery_rank, "B")

    def test_definition(self):
        self.assertEqual(screen_for_challenge(CHALLENGE_ID_WELCOME_MESSAGE), SCREEN_TYPED_PIECE)
        self.assertEqual(WELCOME_MESSAGE_DEFINITION.arc, ARC_INDEX_CH01)
        self.assertEqual(WELCOME_MESSAGE_DEFINITION.effective_reward_mentors, ())

    def test_save_and_load_keep_the_text(self):
        session = typed('f"Welcome, ')
        session.run_tests()
        loaded = resume_or_create_session(pickle.loads(pickle.dumps(session)), CHALLENGE_ID_WELCOME_MESSAGE)
        self.assertIsInstance(loaded, WelcomeMessageSession)
        self.assertEqual(loaded.typed_pieces, {LINE_MESSAGE: 'f"Welcome, '})
        self.assertEqual(len(loaded.code_lines()), 2)

    def test_card_never_shows_the_answer(self):
        for language in SUPPORTED_LANGUAGES:
            texts = (
                *WelcomeMessageEngine().expected_lines(language),
                *(hint[language] for hint in WELCOME_MESSAGE_DEFINITION.hints.values()),
            )
            self.assertFalse([text for text in texts if ANSWER in text])


class TestChapter1Notes(unittest.TestCase):
    def test_headings_have_no_backticks(self):
        """O título do Guia Mangá mostra o texto puro: a crase apareceria na tela."""
        for entry in CH01_ENTRIES:
            for text in (entry.title, *(slide.heading for slide in entry.slides)):
                self.assertFalse([language for language in text if "`" in text[language]], text)

    def test_catalog_serves_every_note_with_four_slides(self):
        notes = [NOTE_VARIABLE_TEXT, NOTE_F_STRING, NOTE_TEXT_METHODS, NOTE_READ_ERROR]
        notes += [NOTE_TYPES_INT, NOTE_COMPARISON, NOTE_AND_OR_NOT, NOTE_LIST_INDEX, NOTE_SLICE, NOTE_APPEND]
        notes += [NOTE_DICT, NOTE_LIST_OF_DICTS, NOTE_FUNCTION, NOTE_SCOPE]
        self.assertEqual([entry.note_id for entry in CH01_ENTRIES], notes)
        for entry in CH01_ENTRIES:
            for language in SUPPORTED_LANGUAGES:
                self.assertEqual(DEFAULT_GLOSSARY.render_entry(entry.note_id, language).slide_count, SLIDES_PER_NOTE)

    def test_every_slide_describes_its_art_in_the_three_languages(self):
        for entry in CH01_ENTRIES:
            for slide in entry.slides:
                with self.subTest(slide=slide.image_tag):
                    self.assertEqual(set(slide.alt), set(SUPPORTED_LANGUAGES))
                    self.assertFalse(set("[]{}") & set("".join(slide.alt.values())))

    def test_notes_never_use_the_words_of_the_challenges(self):
        for entry in CH01_ENTRIES:
            texts = [entry.key_syntax, *entry.summary.values()]
            texts += [text for slide in entry.slides for text in slide.caption.values()]
            self.assertFalse([text for text in texts if any(word in text for word in CHALLENGE_WORDS)])

    def test_code_and_output_are_escaped_on_screen(self):
        """`{label}` sem escape é lido como marcação do Ren'Py e fecha o jogo."""
        samples = (
            ("dj_mission_card", "mission.example"),
            ("notebook_glossary", "detail.key_syntax"),
            ("dj_terminal_cell", "value"),
        )
        for screen_name, sample in samples:
            with open(os.path.join(GAME_DIR, "screens", f"{screen_name}.rpy"), encoding="utf-8") as screen_file:
                self.assertIn(f"text escape_renpy_text({sample})", screen_file.read())


if __name__ == "__main__":
    unittest.main()
