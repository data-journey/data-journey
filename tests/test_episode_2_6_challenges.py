"""Desafios 2.6 A (ler um CSV) e 2.6 B (abrir um JSON)."""

import os
import sys
import unittest
from types import MappingProxyType

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)
sys.path.insert(0, os.path.dirname(__file__))

from challenge_checks import ChallengeChecks

import engines.challenges.read_csv.rules as sheet
import engines.challenges.who_came_back.rules as log
from engines.challenges.read_csv.content import READ_CSV_DEFINITION
from engines.challenges.read_csv.session import ReadCsvSession
from engines.challenges.who_came_back.content import WHO_CAME_BACK_DEFINITION
from engines.challenges.who_came_back.session import WhoCameBackSession
from engines.screenplay.chapter_02.ep6 import READ_CSV, WHO_CAME_BACK


class TestReadCsv(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = ReadCsvSession, sheet, READ_CSV
    definition, line_numbers = READ_CSV_DEFINITION, [4]
    example_files = MappingProxyType({"pets.csv": '"Bob, the cat",3'})
    cases = (
        (('"file"',), sheet.ERR_PYTHON),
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
        (("json.loads(text)", '"player"'), log.ERR_EVERYONE),
        (("json.loads(text)", 'player["days"] != 1'), log.ERR_OTHER_PLAYERS),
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
