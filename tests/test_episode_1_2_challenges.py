"""Desafios 1.2 A (métodos de texto) e 1.2 B (ler o erro): diagnóstico, erro do Python na tela, blocos e save."""

import itertools
import os
import pickle
import subprocess
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.clean_name import rules as clean
from engines.challenges.clean_name.content import CHALLENGE_ID_CLEAN_NAME, CLEAN_NAME_DEFINITION
from engines.challenges.clean_name.engine import CleanNameEngine
from engines.challenges.clean_name.session import CleanNameSession
from engines.challenges.read_error import rules as read
from engines.challenges.read_error.content import CHALLENGE_ID_READ_ERROR, READ_ERROR_DEFINITION
from engines.challenges.read_error.engine import ReadErrorEngine
from engines.challenges.read_error.session import ReadErrorSession
from engines.challenges.shared.crooked_names import CROOKED_NAMES
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.mentors import MENTOR_LIA
from engines.core.typed_engine import MAX_PIECE_CHARS
from engines.registry import SCREEN_TYPED_PIECE, resume_or_create_session, screen_for_challenge

STRIP, LOWER, UNTOUCHED = "player_name.strip()", "player_name.lower()", "player_name"
WRONG_MESSAGE, RIGHT_MESSAGE = 'f"Welcome, {player_nome}!"', 'f"Welcome, {player_name}!"'
CLEAN_LINES = (STRIP, LOWER)
FIXED_FILE = (STRIP, LOWER, RIGHT_MESSAGE, "message")
WELCOMES = ["Welcome, lunastarr!", "Welcome, xx_rei_do_pao_xx!", "Welcome, bia!"]


def typed(session_class, pieces):
    session = session_class()
    for slot, piece in zip(session.engine.slots, pieces, strict=True):
        session.set_piece(slot.line_id, piece)
    return session


def flagged(session):
    return [line.line_id for line in session.code_lines() if line.is_flagged]


class TestCleanName(unittest.TestCase):
    CASES = (
        ((UNTOUCHED, UNTOUCHED), clean.ERR_UNTOUCHED),
        ((LOWER, UNTOUCHED), clean.ERR_STILL_SPACES),
        ((LOWER, LOWER), clean.ERR_STILL_SPACES),
        (("player_name.upper()", UNTOUCHED), clean.ERR_STILL_SPACES),
        ((STRIP, UNTOUCHED), clean.ERR_NOT_LOWERCASE),
        ((STRIP, "player_name.upper()"), clean.ERR_NOT_LOWERCASE),
        ((STRIP, "player_name.title()"), clean.ERR_NOT_LOWERCASE),
        (("player_name.strip", LOWER), clean.ERR_MISSING_CALL),
        ((STRIP, "player_name.lower"), clean.ERR_MISSING_CALL),
        (("strip(player_name)", LOWER), clean.ERR_LOOSE_METHOD),
        ((STRIP, "lower()"), clean.ERR_LOOSE_METHOD),
        (('"player_name".strip()', LOWER), clean.ERR_QUOTED_NAME),
        ((STRIP, '"lunastarr"'), clean.ERR_ONE_ACCOUNT),
        ((STRIP, '"nobody"'), clean.ERR_TEXT_DIFFERS),
        ((STRIP, "print(player_name)"), clean.ERR_TEXT_DIFFERS),
        (("", LOWER), clean.ERR_PYTHON),
        (("player_nme.strip()", LOWER), clean.ERR_PYTHON),
        ((STRIP, "player_name.lower("), clean.ERR_PYTHON),
    )

    def test_each_mistake_has_its_error(self):
        for pieces, error_code in self.CASES:
            with self.subTest(pieces=pieces):
                self.assertEqual(typed(CleanNameSession, pieces).run_tests().error_code, error_code)

    def test_every_error_is_covered_here(self):
        self.assertEqual({case[1] for case in self.CASES}, set(clean.ERROR_MENTOR_DISPATCH))

    def test_any_order_and_both_on_one_line_pass(self):
        for pieces in (CLEAN_LINES, (LOWER, STRIP), ("player_name.strip().lower()", UNTOUCHED), (f" {STRIP} ", LOWER)):
            with self.subTest(pieces=pieces):
                result = typed(CleanNameSession, pieces).run_tests()
                self.assertTrue(result.passed)
                self.assertEqual([row.actual for row in result.rows_preview], WELCOMES)

    def test_python_error_marks_the_line_where_it_stopped(self):
        for pieces, line_id in (
            (("oops", LOWER), clean.LINE_FIRST_CLEANUP),
            ((STRIP, "player_name.lower"), clean.LINE_SECOND_CLEANUP),
            ((STRIP, UNTOUCHED), None),
        ):
            with self.subTest(pieces=pieces):
                session = typed(CleanNameSession, pieces)
                session.run_tests()
                self.assertEqual(flagged(session), [line_id] if line_id else [])

    def test_file_opens_and_ends_with_read_only_lines(self):
        lines = CleanNameSession().code_lines()
        self.assertEqual([line.line_no for line in lines], [1, 2, 3, 4])
        self.assertEqual([line.is_editable for line in lines], [False, True, True, False])
        self.assertEqual(lines[0].code, 'player_name = "   LuNaStArR   "')
        self.assertEqual(lines[-1].code, clean.PRINT_LINE)

    def test_blocks_only_pass_with_both_methods(self):
        for tokens in itertools.product(clean.BLOCK_CODE, repeat=2):
            with self.subTest(tokens=tokens):
                session = CleanNameSession()
                session.switch_mode()
                for slot, token in zip(session.engine.slots, tokens, strict=True):
                    session.choose_line_option(slot.line_id, token)
                self.assertEqual(session.run_tests().passed, set(tokens) == {clean.BLOCK_STRIP, clean.BLOCK_LOWER})


class TestReadError(unittest.TestCase):
    CASES = (
        ((STRIP, LOWER, WRONG_MESSAGE, "Message"), read.ERR_FIRST_NAME),
        ((STRIP, LOWER, WRONG_MESSAGE, "message"), read.ERR_FIRST_NAME),
        ((STRIP, LOWER, RIGHT_MESSAGE, "Message"), read.ERR_SECOND_NAME),
        ((STRIP, LOWER, 'f"Welcome, {name}!"', "message"), read.ERR_NEW_NAME),
        ((STRIP, LOWER, RIGHT_MESSAGE, "mensage"), read.ERR_NEW_NAME),
        ((STRIP, LOWER, RIGHT_MESSAGE, '"message"'), read.ERR_TEXT_DIFFERS),
        ((STRIP, LOWER, '"Welcome, bia!"', "message"), read.ERR_TEXT_DIFFERS),
        ((UNTOUCHED, LOWER, RIGHT_MESSAGE, "message"), read.ERR_TEXT_DIFFERS),
        ((STRIP, LOWER, 'f"Welcome, {player_name!"', "message"), read.ERR_PYTHON),
    )

    def test_each_mistake_has_its_error_and_no_line_is_given_away(self):
        for pieces, error_code in self.CASES:
            with self.subTest(pieces=pieces):
                session = typed(ReadErrorSession, pieces)
                self.assertEqual(session.run_tests().error_code, error_code)
                self.assertEqual(flagged(session), [])

    def test_every_error_is_covered_here(self):
        self.assertEqual({case[1] for case in self.CASES}, set(read.ERROR_MENTOR_DISPATCH))

    def test_the_file_starts_broken_and_the_error_moves_to_the_next_line(self):
        session = ReadErrorSession()
        self.assertEqual(session.traceback_lines(), ())
        session.run_tests()
        self.assertEqual(
            session.traceback_lines(),
            (
                "Traceback (most recent call last):",
                '  File "resend.py", line 4, in <module>',
                '    message = f"Welcome, {player_nome}!"',
                "NameError: name 'player_nome' is not defined",
            ),
        )
        session.set_piece(read.LINE_MESSAGE, RIGHT_MESSAGE)
        self.assertEqual(session.traceback_lines(), ())
        session.run_tests()
        self.assertIn("line 5", session.traceback_lines()[1])
        self.assertEqual(session.traceback_lines()[-1], "NameError: name 'Message' is not defined")
        session.set_piece(read.LINE_PRINT, "message")
        self.assertTrue(session.run_tests().passed)
        self.assertEqual(session.traceback_lines(), ())

    def test_the_error_on_screen_says_the_same_as_real_python(self):
        session = ReadErrorSession()
        session.run_tests()
        code = "\n".join(line.code for line in session.code_lines())
        # O Python de verdade ainda sugere um nome parecido; o jogo corta a sugestão para não dar a resposta.
        real = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, check=False).stderr
        header, place, _code, name_error = session.traceback_lines()
        self.assertTrue(real.startswith(header))
        self.assertIn(place.split(",", 1)[1], real)
        self.assertIn(name_error, real)

    def test_other_errors_keep_the_friendly_sentence(self):
        session = typed(ReadErrorSession, (STRIP, LOWER, 'f"Welcome, {player_name!"', "message"))
        session.run_tests()
        self.assertEqual(session.traceback_lines(), ())

    def test_blocks_start_broken_and_have_one_way_to_pass(self):
        passing = []
        for tokens in itertools.product(*(slot.blocks for slot in read.SLOTS)):
            session = ReadErrorSession()
            session.switch_mode()
            for slot, token in zip(session.engine.slots, tokens, strict=True):
                session.choose_line_option(slot.line_id, token)
            if session.run_tests().passed:
                passing.append(tokens)
        fixed_tail = (read.BLOCK_RIGHT_MESSAGE, read.BLOCK_PRINT_MESSAGE)
        self.assertEqual(
            passing,
            [(read.BLOCK_STRIP, read.BLOCK_LOWER, *fixed_tail), (read.BLOCK_LOWER, read.BLOCK_STRIP, *fixed_tail)],
        )

    def test_lia_gives_every_hint(self):
        self.assertEqual({ReadErrorSession().hint_mentor(tier)[0] for tier in (1, 2, 3)}, {MENTOR_LIA})


class TestBothChallenges(unittest.TestCase):
    CHALLENGES = (
        (CHALLENGE_ID_CLEAN_NAME, CleanNameSession, CLEAN_NAME_DEFINITION, CLEAN_LINES),
        (CHALLENGE_ID_READ_ERROR, ReadErrorSession, READ_ERROR_DEFINITION, FIXED_FILE),
    )

    def test_opens_the_typed_screen_and_pays_no_affinity(self):
        for challenge_id, _session_class, definition, _answer in self.CHALLENGES:
            with self.subTest(challenge_id=challenge_id):
                self.assertEqual(screen_for_challenge(challenge_id), SCREEN_TYPED_PIECE)
                self.assertEqual(definition.effective_reward_mentors, ())

    def test_answers_and_starters_fit_the_field_and_match_their_block(self):
        for _challenge_id, session_class, _definition, answer in self.CHALLENGES:
            engine = session_class().engine
            for slot, piece in zip(engine.slots, answer, strict=True):
                self.assertLessEqual(max(len(piece), len(slot.starter)), MAX_PIECE_CHARS)
                self.assertEqual(engine.block_code(slot.starter_block, ""), slot.starter)

    def test_starter_code_never_passes_in_any_language(self):
        for engine in (CleanNameEngine(), ReadErrorEngine()):
            for language in SUPPORTED_LANGUAGES:
                with self.subTest(engine=type(engine).__name__, language=language):
                    result = engine.evaluate(engine.default_submission(), language)
                    self.assertFalse(result.passed)
                    self.assertEqual(result.feedback_message, engine.feedback_messages[result.error_code][language])

    def test_reading_both_errors_still_pays_rank_s(self):
        session = ReadErrorSession()
        session.run_tests()
        session.set_piece(read.LINE_MESSAGE, RIGHT_MESSAGE)
        session.run_tests()
        session.set_piece(read.LINE_PRINT, "message")
        self.assertEqual(session.run_tests().mastery_rank, "S")

    def test_save_and_load_keep_the_text(self):
        for challenge_id, session_class, _definition, answer in self.CHALLENGES:
            with self.subTest(challenge_id=challenge_id):
                session = typed(session_class, answer)
                loaded = resume_or_create_session(pickle.loads(pickle.dumps(session)), challenge_id)
                self.assertIsInstance(loaded, session_class)
                self.assertEqual(loaded.typed_pieces, session.typed_pieces)
                self.assertTrue(loaded.run_tests().passed)

    def test_hints_never_show_the_answer(self):
        for _challenge_id, _session_class, definition, _answer in self.CHALLENGES:
            for language in SUPPORTED_LANGUAGES:
                texts = " ".join(hint[language] for hint in definition.hints.values())
                self.assertFalse([piece for piece in (STRIP, LOWER, RIGHT_MESSAGE) if piece in texts])

    def test_the_three_names_are_the_ones_on_the_forum(self):
        with open(os.path.join(GAME_DIR, "chapters", "ch01_ep2.rpy"), encoding="utf-8") as chapter:
            script = chapter.read().replace("\\ ", " ")
        for name in CROOKED_NAMES.values():
            self.assertIn(f'on_screen "Welcome, {name}!"', script)


if __name__ == "__main__":
    unittest.main()
