"""Desafios 2.6 A (ler um CSV) e 2.6 B (abrir um JSON)."""

import os
import pickle
import sys
import unittest
from collections.abc import Mapping
from types import MappingProxyType

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.read_csv.rules as sheet
import engines.challenges.who_came_back.rules as log
from engines.challenges.read_csv.content import READ_CSV_DEFINITION
from engines.challenges.read_csv.session import ReadCsvSession
from engines.challenges.who_came_back.content import WHO_CAME_BACK_DEFINITION
from engines.challenges.who_came_back.session import WhoCameBackSession
from engines.python_runner.runner import run_code
from engines.screenplay.chapter_02.ep6 import READ_CSV, WHO_CAME_BACK


def tested(session_class, pieces):
    session = session_class()
    for slot, piece in zip(session.engine.slots, pieces, strict=True):
        session.set_piece(slot.line_id, piece)
    return session.run_tests()


class ChallengeChecks:
    """Cada classe filha diz a Session, as regras, as falas, os erros e as respostas certas."""

    example_files: Mapping[str, str] = MappingProxyType({})

    def test_each_mistake_has_its_error(self):
        for pieces, error_code in self.cases:
            with self.subTest(pieces=pieces):
                self.assertEqual(tested(self.session_class, pieces).error_code, error_code)

    def test_every_error_is_covered_and_has_its_line(self):
        self.assertEqual({error_code for _pieces, error_code in self.cases}, set(self.rules.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(self.rules.ERROR_MENTOR_DISPATCH), set(self.lines.feedback))

    def test_right_answers_pass(self):
        for pieces in self.right_answers:
            with self.subTest(pieces=pieces):
                self.assertTrue(tested(self.session_class, pieces).passed)

    def test_the_fields_are_the_lines_the_prompt_names(self):
        editable = [line.line_no for line in self.session_class().code_lines() if line.line_id]
        self.assertEqual(editable, self.line_numbers)

    def test_the_example_prints_what_it_says(self):
        example = self.definition.briefing.example
        said = tuple(text[2:] for text in example.rpartition(")\n")[2].splitlines())
        self.assertEqual(run_code(example, self.example_files).output, said)

    def test_the_session_survives_a_save(self):
        session = self.session_class()
        session.run_tests()
        self.assertEqual(pickle.loads(pickle.dumps(session)).file_label, session.file_label)


class TestReadCsv(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = ReadCsvSession, sheet, READ_CSV
    definition, line_numbers = READ_CSV_DEFINITION, [4]
    example_files = MappingProxyType({"pets.csv": '"Bob, the cat",3'})
    cases = (
        (("",), sheet.ERR_BLANK),
        (('[line.split(",") for line in file]',), sheet.ERR_CUT),
        (('[line.strip().split(",") for line in file]',), sheet.ERR_CUT),
        (('csv.reader("players.csv")',), sheet.ERR_READ_THE_NAME),
        (("reader(file)",), sheet.ERR_NO_CSV),
        (("csv.reader()",), sheet.ERR_PYTHON),
        (("csv.reader",), sheet.ERR_PYTHON),
        (("csv.read(file)",), sheet.ERR_PYTHON),
        (("csv.split(file)",), sheet.ERR_PYTHON),
        (("file",), sheet.ERR_LETTERS),
        (('[["Ana", "Peru"]]',), sheet.ERR_OTHER_ROWS),
    )
    right_answers = (("csv.reader(file)",), ("list(csv.reader(file))",), ("[row for row in csv.reader(file)]",))


class TestWhoCameBack(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = WhoCameBackSession, log, WHO_CAME_BACK
    definition, line_numbers = WHO_CAME_BACK_DEFINITION, [3, 6]
    cases = (
        (("", ""), log.ERR_BLANK),
        (("json.loads(text)", ""), log.ERR_BLANK),
        (("text", "player"), log.ERR_STILL_TEXT),
        (("text", 'player["days"] > 1'), log.ERR_STILL_TEXT),
        (('json.loads("text")', 'player["days"] > 1'), log.ERR_QUOTED),
        (("json.loads(text)", 'player["day"] > 1'), log.ERR_WRONG_LABEL),
        (("json(text)", 'player["days"] > 1'), log.ERR_PYTHON),
        (("json.loads(text)", "player.days > 1"), log.ERR_PYTHON),
        (("json.loads(text)", "player[days] > 1"), log.ERR_PYTHON),
        (("json.loads(text)", "player"), log.ERR_EVERYONE),
        (("json.loads(text)", 'player["days"] >= 1'), log.ERR_EVERYONE),
        (("json.loads(text)", 'player["days"] == 1'), log.ERR_ONE_DAY_ONLY),
        (("json.loads(text)", 'player["days"] > 2'), log.ERR_NOBODY),
        (("json.loads(text)", 'player["id"] == 7'), log.ERR_OTHER_PLAYERS),
    )
    right_answers = (
        ("json.loads(text)", 'player["days"] > 1'),
        ("json.loads( text )", 'player["days"] >= 2'),
        ("json.loads(text)", "1 < player['days']"),
    )


if __name__ == "__main__":
    unittest.main()
