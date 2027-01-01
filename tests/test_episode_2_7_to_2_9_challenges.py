"""Desafios do fim do Capítulo 2: classe e método (2.7), herança e `super()` (2.8), `raise` e o incidente (2.9)."""

import os
import pickle
import sys
import unittest
from collections.abc import Mapping
from types import MappingProxyType

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.call_mother.rules as mother
import engines.challenges.player_answers.rules as answers
import engines.challenges.player_mould.rules as mould
import engines.challenges.same_second.rules as second
import engines.challenges.stop_report.rules as stop
import engines.challenges.suspect_account.rules as suspect
from engines.challenges.call_mother.content import CALL_MOTHER_DEFINITION
from engines.challenges.call_mother.session import CallMotherSession
from engines.challenges.player_answers.content import PLAYER_ANSWERS_DEFINITION
from engines.challenges.player_answers.session import PlayerAnswersSession
from engines.challenges.player_mould.content import PLAYER_MOULD_DEFINITION
from engines.challenges.player_mould.session import PlayerMouldSession
from engines.challenges.same_second.content import SAME_SECOND_DEFINITION
from engines.challenges.same_second.session import SameSecondSession
from engines.challenges.shared.chapter_02 import PLAYER_FILE, PLAYER_SOURCE, suspect_line
from engines.challenges.stop_report.content import STOP_REPORT_DEFINITION
from engines.challenges.stop_report.session import StopReportSession
from engines.challenges.suspect_account.content import SUSPECT_ACCOUNT_DEFINITION
from engines.challenges.suspect_account.session import SuspectAccountSession
from engines.python_runner.runner import run_code
from engines.screenplay.chapter_02.ep7 import PLAYER_ANSWERS, PLAYER_MOULD
from engines.screenplay.chapter_02.ep8 import CALL_MOTHER, SUSPECT_ACCOUNT
from engines.screenplay.chapter_02.ep9 import SAME_SECOND, STOP_REPORT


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


class TestPlayerMould(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = PlayerMouldSession, mould, PLAYER_MOULD
    definition, line_numbers = PLAYER_MOULD_DEFINITION, [5, 6]
    cases = (
        (("", "self.country = country"), mould.ERR_BLANK),
        (("self = level", "self.country = country"), mould.ERR_SELF_LOST),
        (("level = self.level", "self.country = country"), mould.ERR_BACKWARDS),
        (("level = level", "self.country = country"), mould.ERR_NOT_KEPT),
        (("self.level = level", "country"), mould.ERR_NOT_KEPT),
        (("self.level == level", "self.country = country"), mould.ERR_NOT_KEPT),
        (("self.lvl = level", "self.country = country"), mould.ERR_OTHER_DRAWER),
        (("self.level = level", "self.level = country"), mould.ERR_OTHER_DRAWER),
        (("self.level = level", '"country"'), mould.ERR_NOT_KEPT),
        (("self.level = nivel", "self.country = country"), mould.ERR_PYTHON),
        (("self.level = country", "self.country = level"), mould.ERR_SWAPPED),
        (("self.level = level", 'self.country = "Peru"'), mould.ERR_SAME_FOR_ALL),
        (("self.level = name", "self.country = country"), mould.ERR_OTHER_CARD),
    )
    right_answers = (
        ("self.level = level", "self.country = country"),
        ("self.level=level  # level", "self.country = (country)"),
    )


class TestPlayerAnswers(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = PlayerAnswersSession, answers, PLAYER_ANSWERS
    definition, line_numbers = PLAYER_ANSWERS_DEFINITION, [6]
    cases = (
        (("",), answers.ERR_BLANK),
        (("days > 1",), answers.ERR_NO_SELF),
        (("Player.days > 1",), answers.ERR_ASKED_THE_MOULD),
        (("self > 1",), answers.ERR_WHOLE_CARD),
        (("self",), answers.ERR_WHOLE_CARD),
        (("self.day > 1",), answers.ERR_PYTHON),
        (("self.days > '1'",), answers.ERR_PYTHON),
        (("player.days > 1",), answers.ERR_PYTHON),
        (("'self.days > 1'",), answers.ERR_OTHER_ANSWER),
        (("self.days >",), answers.ERR_PYTHON),
        (("self.days",), answers.ERR_ONLY_NUMBER),
        (("self.days >= 1",), answers.ERR_EVERYONE),
        (("self.days == 1",), answers.ERR_BACKWARDS),
        (("self.days > 2",), answers.ERR_OTHER_ANSWER),
    )
    right_answers = (
        ("self.days > 1",),
        ("self.days >= 2",),
        ("1 < self.days",),
        ("not self.days == 1",),
    )


class TestSuspectAccount(ChallengeChecks, unittest.TestCase):
    def test_the_expected_lines_are_what_the_real_class_prints(self):
        for name, days in (("x7", 1), ("  q2 ", 1), ("Ana", 3)):
            code = f"from player import Player\nx = Player('{name}', {days})\n"
            code += "print(f'{x.name}: {x.came_back()}, no level')"
            self.assertEqual(run_code(code, {PLAYER_FILE: PLAYER_SOURCE}).output, (suspect_line(name, days),))

    session_class, rules, lines = SuspectAccountSession, suspect, SUSPECT_ACCOUNT
    definition, line_numbers = SUSPECT_ACCOUNT_DEFINITION, [4]
    cases = (
        (("",), suspect.ERR_NO_MOTHER),
        (("()",), suspect.ERR_NO_MOTHER),
        ((" Player",), suspect.ERR_NO_PARENTHESES),
        (("(player)",), suspect.ERR_WRONG_NAME),
        (("(SuspectAccount)",), suspect.ERR_WRONG_NAME),
        (('("Player")',), suspect.ERR_PYTHON),
        (("()  # nada",), suspect.ERR_NO_MOTHER),
        (("(Player",), suspect.ERR_PYTHON),
        (("(Exception)",), suspect.ERR_PYTHON),
    )
    right_answers = (
        ("(Player)",),
        ("( Player )",),
    )


class TestCallMother(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = CallMotherSession, mother, CALL_MOTHER
    definition, line_numbers = CALL_MOTHER_DEFINITION, [6]
    cases = (
        (("",), mother.ERR_NOT_CALLED),
        (("self.name = name",), mother.ERR_COPIED),
        (("self.name = name; self.days = days",), mother.ERR_COPIED),
        (("self.name = name.strip(); self.days = days",), mother.ERR_COPIED),
        (("self.name, self.days = name.strip(), days",), mother.ERR_COPIED),
        (("return super().__init__(name, days)",), mother.ERR_PYTHON),
        (("Player(name, days)",), mother.ERR_ANOTHER_CARD),
        (("Player.__init__(self, name, days)",), mother.ERR_ANOTHER_CARD),
        (("super()",), mother.ERR_ONLY_SUPER),
        (("super",), mother.ERR_ONLY_SUPER),
        (("super().__init__",), mother.ERR_ONLY_SUPER),
        (("super().__init__()",), mother.ERR_WRONG_DATA),
        (("super().__init__(name)",), mother.ERR_WRONG_DATA),
        (("super().__init__(days, name)",), mother.ERR_WRONG_DATA),
        (("super().__init__(self, name, days)",), mother.ERR_WRONG_DATA),
        (("super().init(name, days)",), mother.ERR_ONLY_SUPER),
        (("super().__init__(name, dias)",), mother.ERR_PYTHON),
        (("super().__init__(name, 1)",), mother.ERR_OTHER_CARD),
    )
    right_answers = (
        ("super().__init__(name, days)",),
        ("super().__init__( name , days )",),
    )


class TestStopReport(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = StopReportSession, stop, STOP_REPORT
    definition, line_numbers = STOP_REPORT_DEFINITION, [4]
    cases = (
        (("",), stop.ERR_BLANK),
        (('raise "totals differ"',), stop.ERR_RAISED_TEXT),
        (("raise ValueError",), stop.ERR_NO_MESSAGE),
        (("raise ValueError()",), stop.ERR_NO_MESSAGE),
        (('return "totals differ"',), stop.ERR_PYTHON),
        (('raise ValueError("total: " + total)',), stop.ERR_PYTHON),
        (('"totals differ"',), stop.ERR_STILL_PUBLISHED),
        (("raise ValueError(totals)",), stop.ERR_PYTHON),
        (('ValueError("totals differ")',), stop.ERR_LOOSE_ERROR),
        (('print("totals differ")',), stop.ERR_STILL_PUBLISHED),
    )
    right_answers = (
        ('raise ValueError("totals differ")',),
        ("raise ValueError(f'{total} x {expected}')",),
        ('raise Exception("no")',),
    )

    def test_the_example_prints_what_it_says(self):
        example = self.definition.briefing.example
        self.assertEqual(run_code(example).error.detail, example.rpartition("# ")[2])

    def test_only_the_right_total_is_published(self):
        result = tested(StopReportSession, self.right_answers[0])
        self.assertEqual([row.actual for row in result.rows_preview], [stop.STOPPED, "published: 4812", stop.STOPPED])


class TestSameSecond(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = SameSecondSession, second, SAME_SECOND
    definition, line_numbers = SAME_SECOND_DEFINITION, [4, 5, 6]
    cases = (
        (("json.loads(text)", "", "counts.get(row[0], 0) + 1"), second.ERR_BLANK),
        (("text", "row[1] == 0", "counts.get(row[0], 0) + 1"), second.ERR_STILL_TEXT),
        (("json.loads(text)", "row[1] == 0", "counts[row[0]] + 1"), second.ERR_NO_RESERVE),
        (('json.loads("text")', "row[1] == 0", "counts.get(row[0], 0) + 1"), second.ERR_PYTHON),
        (("json.loads(text)", "row", "counts.get(row[0], 0) + 1"), second.ERR_EVERYONE),
        (("json.loads(text)", "row[1] >= 0", "counts.get(row[0], 0) + 1"), second.ERR_EVERYONE),
        (("json.loads(text)", "row[1] > 0", "counts.get(row[0], 0) + 1"), second.ERR_ONLY_PEOPLE),
        (("json.loads(text)", "row[1] == 0", "1"), second.ERR_ALWAYS_ONE),
        (("json.loads(text)", "row[1] == 0", "counts.get(row[0], 0)"), second.ERR_NEVER_ADDS),
        (("json.loads(text)", "row[1] == 0", "row[1] + 1"), second.ERR_ALWAYS_ONE),
        (("json.loads(text)", "row[0] == 0", "counts.get(row[0], 0) + 1"), second.ERR_OTHER_COUNTS),
    )
    right_answers = (
        ("json.loads(text)", "row[1] == 0", "counts.get(row[0], 0) + 1"),
        ("json.loads(text)", "not row[1]", "1 + counts.get(row[0], 0)"),
        ("json.loads(text)", "row[1] < 1", "counts.get(row[0], 0) + 1"),
    )


if __name__ == "__main__":
    unittest.main()
