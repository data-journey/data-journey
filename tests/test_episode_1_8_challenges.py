"""Desafios 1.8 A (função e return) e 1.8 B (escopo), com o nome que o jogador escolheu."""

import os
import pickle
import re
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.first_function.rules as function
import engines.challenges.function_result.rules as result
from engines.challenges.first_function.content import CHALLENGE_ID_FIRST_FUNCTION
from engines.challenges.first_function.engine import FirstFunctionEngine
from engines.challenges.first_function.session import FirstFunctionSession
from engines.challenges.function_result.content import CHALLENGE_ID_FUNCTION_RESULT
from engines.challenges.function_result.engine import FunctionResultEngine
from engines.challenges.function_result.session import FunctionResultSession
from engines.challenges.shared.named_function import FUNCTION_LINES, NAME_MARK
from engines.challenges.shared.named_function_engine import DEFAULT_FUNCTION_NAME
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.typed_engine import MAX_PIECE_CHARS
from engines.registry import DEFAULT_REGISTRY, resume_or_create_session
from engines.screenplay.chapter_01.ep8 import FIRST_FUNCTION, FUNCTION_RESULT

NAME = DEFAULT_FUNCTION_NAME
DEF = f"def {NAME}(players):"
RETURN = "return total"
RESULT = f"active = {NAME}(server)"
# O que a cena mostra depois dos desafios: eles nunca adiantam.
SCENE_RESULTS = ("4210", "33871")


def typed(session_class, pieces, indents=()):
    """A session with one piece per line, each pushed to its indentation."""
    session = session_class()
    line_ids = [slot.line_id for slot in session.engine.slots]
    for line_id, piece in zip(line_ids, pieces, strict=True):
        session.set_piece(line_id, piece)
    for line_id, level in zip(line_ids, indents, strict=False):
        session.indent_line(line_id, level)
    return session


def chosen_names():
    """Os 3 nomes da cena, lidos do capítulo: um nome novo lá passa por aqui."""
    with open(os.path.join(GAME_DIR, "chapters", "ch01_ep8.rpy"), encoding="utf-8") as chapter:
        return re.findall(r'^define CH01_FUNCTION_\w+ = "(\w+)"', chapter.read(), re.MULTILINE)


class TestFirstFunction(unittest.TestCase):
    CASES = (
        ("", RETURN, 1, function.ERR_NO_DEF),
        (f"{NAME}(players):", RETURN, 1, function.ERR_NO_DEF_WORD),
        (DEF[:-1], RETURN, 1, function.ERR_NO_COLON),
        (f"def {NAME}():", RETURN, 1, function.ERR_NO_PARAMETER),
        ("def count(players):", RETURN, 1, function.ERR_OTHER_NAME),
        (f"def {NAME}(cards):", RETURN, 1, function.ERR_OTHER_PARAMETER),
        (DEF, "print(total)", 1, function.ERR_ONLY_PRINTS),
        (DEF, "return print(total)", 1, function.ERR_ONLY_PRINTS),
        (DEF, RETURN, 0, function.ERR_RETURN_OUTSIDE),
        (DEF, "", 0, function.ERR_NO_RETURN),
        (DEF, "return", 1, function.ERR_NO_RETURN),
        (DEF, "total", 1, function.ERR_NO_RETURN),
        (DEF, "return 'total'", 1, function.ERR_COUNT_DIFFERS),
        (DEF, "print(total)", 0, function.ERR_PYTHON),
        (f'def {NAME}("players"):', RETURN, 1, function.ERR_PYTHON),
        (DEF, RETURN, 2, function.ERR_RETURN_TOO_EARLY),
        (DEF, "return 2", 1, function.ERR_COUNT_DIFFERS),
        (DEF, "return totl", 1, function.ERR_PYTHON),
    )

    def test_each_mistake_has_its_error(self):
        for definition, last_line, level, error_code in self.CASES:
            with self.subTest(definition=definition, last_line=last_line, level=level):
                answer = typed(FirstFunctionSession, (definition, last_line), (0, level)).run_tests()
                self.assertEqual(answer.error_code, error_code)

    def test_every_error_is_covered_and_has_its_line(self):
        self.assertEqual({case[-1] for case in self.CASES}, set(function.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(function.ERROR_MENTOR_DISPATCH), set(FIRST_FUNCTION.feedback))

    def test_right_answers_pass(self):
        for last_line in (RETURN, "return(total)", "return total  # fim"):
            with self.subTest(last_line=last_line):
                self.assertTrue(typed(FirstFunctionSession, (DEF, last_line), (0, 1)).run_tests().passed)

    def test_the_fields_are_the_lines_the_prompt_names(self):
        lines = FirstFunctionSession().code_lines()
        self.assertEqual([line.line_no for line in lines if line.line_id], [6, 11])


class TestFunctionResult(unittest.TestCase):
    CASES = (
        ("active = total", result.ERR_STILL_TOTAL),
        (f"active = {NAME}(players)", result.ERR_PLAYERS_OUTSIDE),
        (f"{NAME}(server)", result.ERR_RESULT_DROPPED),
        (f"active == {NAME}(server)", result.ERR_RESULT_DROPPED),
        (f"total = {NAME}(server)", result.ERR_NO_ACTIVE),
        ("", result.ERR_NO_ACTIVE),
        (f"active = {NAME}()", result.ERR_NO_ARGUMENT),
        (f"active = {NAME}('server')", result.ERR_PYTHON),
        (f"active = {NAME}", result.ERR_NOT_CALLED),
        ("active = 2", result.ERR_FIXED_NUMBER),
        ("active = 9", result.ERR_ACTIVE_DIFFERS),
        ("active = count(server)", result.ERR_PYTHON),
    )

    def test_each_mistake_has_its_error(self):
        for piece, error_code in self.CASES:
            with self.subTest(piece=piece):
                self.assertEqual(typed(FunctionResultSession, (piece,)).run_tests().error_code, error_code)

    def test_every_error_is_covered_and_has_its_line(self):
        self.assertEqual({error_code for _piece, error_code in self.CASES}, set(result.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(result.ERROR_MENTOR_DISPATCH), set(FUNCTION_RESULT.feedback))

    def test_only_the_call_passes(self):
        engine = FunctionResultSession().engine
        blocks = [engine.block_code(token, "") for token in engine.slots[0].blocks]
        passing = [piece for piece in blocks if typed(FunctionResultSession, (piece,)).run_tests().passed]
        self.assertEqual(passing, [RESULT])

    def test_the_scenes_count_the_lines_the_editor_shows(self):
        """Nas cenas: "São seis linhas"."""
        self.assertEqual(len(FUNCTION_LINES), 6)

    def test_the_error_of_the_scene_is_on_line_12(self):
        """Na cena ele lê: "Linha doze"."""
        self.assertEqual(FunctionResultSession().run_tests().rows_preview[0].error.line_no, 12)


class TestChosenName(unittest.TestCase):
    """Escolha `ch01_function_name`: os três nomes fazem a mesma coisa."""

    def test_the_scene_offers_the_default_name_and_two_more(self):
        self.assertEqual(len(chosen_names()), 3)
        self.assertIn(DEFAULT_FUNCTION_NAME, chosen_names())

    def test_every_name_fits_the_field_and_passes(self):
        for name in chosen_names():
            with self.subTest(name=name):
                first = FirstFunctionSession()
                first.set_function_name(name)
                answer = f"def {name}(players):"
                self.assertLessEqual(len(answer), MAX_PIECE_CHARS)
                first.set_piece(function.LINE_DEF, answer)
                first.set_piece(function.LINE_RETURN, RETURN)
                first.indent_line(function.LINE_RETURN, 1)
                self.assertTrue(first.run_tests().passed)
                second = FunctionResultSession()
                second.set_function_name(name)
                second.set_piece(result.LINE_RESULT, f"active = {name}(server)")
                self.assertTrue(second.run_tests().passed)

    def test_no_line_or_block_shows_another_name_or_the_mark(self):
        for session_class in (FirstFunctionSession, FunctionResultSession):
            session = session_class()
            session.set_function_name("wake_up_players")
            shown = [line.code for line in session.code_lines()]
            shown += [option.code for slot in session.engine.slots for option in session.line_options(slot.line_id)]
            self.assertFalse([code for code in shown if DEFAULT_FUNCTION_NAME in code or NAME_MARK in code])

    def test_each_engine_builds_its_file_with_the_name_it_gets(self):
        for engine in (FirstFunctionEngine("wake_up_players"), FunctionResultEngine("wake_up_players")):
            lines = [*engine.given_lines, *engine.closing_lines]
            self.assertTrue([line for line in lines if "wake_up_players(" in line])

    def test_an_empty_name_keeps_the_default(self):
        session = FirstFunctionSession()
        session.set_function_name("")
        self.assertEqual(session.engine.function_name, DEFAULT_FUNCTION_NAME)

    def test_the_shared_engine_is_never_renamed(self):
        session = FirstFunctionSession(DEFAULT_REGISTRY.get(CHALLENGE_ID_FIRST_FUNCTION))
        session.set_function_name("wake_up_players")
        self.assertEqual(DEFAULT_REGISTRY.get(CHALLENGE_ID_FIRST_FUNCTION).function_name, DEFAULT_FUNCTION_NAME)

    def test_a_load_keeps_the_name_and_the_draft(self):
        session = FunctionResultSession()
        session.set_function_name("wake_up_players")
        session.set_piece(result.LINE_RESULT, "active = wake_up_players(server)")
        loaded = resume_or_create_session(pickle.loads(pickle.dumps(session)), CHALLENGE_ID_FUNCTION_RESULT)
        self.assertEqual(loaded.engine.function_name, "wake_up_players")
        self.assertTrue(loaded.run_tests().passed)


class TestNothingGivenAway(unittest.TestCase):
    def test_no_hint_or_example_has_the_answer(self):
        for lines, answers in ((FIRST_FUNCTION, (DEF, RETURN)), (FUNCTION_RESULT, (RESULT,))):
            for language in SUPPORTED_LANGUAGES:
                texts = [hint[language] for hint in lines.hints.values()] + [lines.briefing.example]
                self.assertFalse([text for text in texts for answer in answers if answer in text])

    def test_no_challenge_reveals_the_result_of_the_scene(self):
        for session_class in (FirstFunctionSession, FunctionResultSession):
            session = session_class()
            shown = [case.expected for case in session.engine.cases]
            shown += list(session.engine.definition.prompt.values())
            for scene_result in SCENE_RESULTS:
                self.assertNotIn(scene_result, "\n".join(shown))


if __name__ == "__main__":
    unittest.main()
