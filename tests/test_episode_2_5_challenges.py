"""Desafios 2.5 A (importar uma função) e 2.5 B (perguntar a hora a uma data)."""

import os
import sys
import unittest
from types import MappingProxyType

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)
sys.path.insert(0, os.path.dirname(__file__))

from challenge_checks import ChallengeChecks, tested

import engines.challenges.import_hour.rules as imports
import engines.challenges.read_hour.rules as dates
from engines.challenges.import_hour.content import IMPORT_HOUR_DEFINITION
from engines.challenges.import_hour.session import ImportHourSession
from engines.challenges.read_hour.content import READ_HOUR_DEFINITION
from engines.challenges.read_hour.session import ReadHourSession
from engines.core.contracts import STATUS_FAIL, STATUS_PASS
from engines.screenplay.chapter_02.ep5 import IMPORT_HOUR, READ_HOUR


class TestImportHour(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = ImportHourSession, imports, IMPORT_HOUR
    definition, line_numbers = IMPORT_HOUR_DEFINITION, [2]
    example_files = MappingProxyType({"prices": "def double(price): return price * 2"})
    cases = (
        (("import local_time; local_hour = local_time.hour",), imports.ERR_ONLY_THE_FILE),
        (("",), imports.ERR_NO_IMPORT),
        (("# import",), imports.ERR_NO_IMPORT),
        (("def local_hour(hour): return (hour + 15) % 24",), imports.ERR_COPIED),
        (("local_hour = lambda hour: 18",), imports.ERR_COPIED),
        (("import local_hour",), imports.ERR_BACKWARDS),
        (("from local_hour import local_time",), imports.ERR_BACKWARDS),
        (("from localtime import local_hour",), imports.ERR_NOT_FOUND),
        (("from local_time import local_hours",), imports.ERR_NOT_FOUND),
        (("from local_time import *",), imports.ERR_NOT_FOUND),
        (("import local_time",), imports.ERR_ONLY_THE_FILE),
        (("from local_time.py import local_hour",), imports.ERR_NOT_FOUND),
        (("from local_time",), imports.ERR_PYTHON),
        (("local_hour from local_time",), imports.ERR_PYTHON),
    )
    right_answers = (("from local_time import local_hour",), ("from  local_time  import  local_hour  # Yara",))

    def test_a_copy_passes_today_and_breaks_when_the_file_is_fixed(self):
        """A lição do episódio: a cópia acerta hoje e fica para trás no conserto."""
        rows = tested(ImportHourSession, (imports.BLOCK_CODE[imports.BLOCK_COPY],)).rows_preview
        self.assertEqual([row.status for row in rows], [STATUS_PASS, STATUS_FAIL, STATUS_FAIL])


class TestReadHour(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = ReadHourSession, dates, READ_HOUR
    definition, line_numbers = READ_HOUR_DEFINITION, [4]
    cases = (
        (('"moment.hour"',), dates.ERR_OTHER_HOUR),
        (("",), dates.ERR_BLANK),
        (("text.hour",), dates.ERR_ASKED_THE_TEXT),
        (("moment.hour()",), dates.ERR_CALLED),
        (("text.hour()",), dates.ERR_CALLED),
        (("moment hour",), dates.ERR_PYTHON),
        (("moment.hours",), dates.ERR_PYTHON),
        (("text",), dates.ERR_WHOLE_DATE),
        (("moment",), dates.ERR_WHOLE_DATE),
        (("moment.minute",), dates.ERR_MINUTES),
        (("text[11:13]",), dates.ERR_PIECE_OF_TEXT),
        (("3",), dates.ERR_OTHER_HOUR),
        (("moment.day",), dates.ERR_OTHER_HOUR),
    )
    right_answers = (("moment.hour",), ("moment . hour",), ("int(text[11:13])",))


if __name__ == "__main__":
    unittest.main()
