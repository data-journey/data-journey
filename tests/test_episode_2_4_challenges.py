"""Desafios 2.4 A (contar por grupo) e 2.4 B (cruzar duas listas por id)."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.count_countries.rules as count
import engines.challenges.match_ids.rules as match
from engines.challenges.count_countries.content import COUNT_COUNTRIES_DEFINITION
from engines.challenges.count_countries.session import CountCountriesSession
from engines.challenges.match_ids.content import MATCH_IDS_DEFINITION
from engines.challenges.match_ids.session import MatchIdsSession
from engines.python_runner.runner import run_code
from engines.screenplay.chapter_02.ep4 import COUNT_COUNTRIES, MATCH_IDS


def tested(session_class, pieces):
    session = session_class()
    for slot, piece in zip(session.engine.slots, pieces, strict=True):
        session.set_piece(slot.line_id, piece)
    return session.run_tests()


class ChallengeChecks:
    """Cada classe filha diz a Session, as regras, as falas, os erros e as respostas certas."""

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
        said = tuple(text[2:] for text in example.splitlines() if text.startswith("# "))
        self.assertEqual(run_code(example).output, said)

    def test_the_session_survives_a_save(self):
        session = self.session_class()
        session.run_tests()
        self.assertEqual(pickle.loads(pickle.dumps(session)).file_label, session.file_label)


class TestCountCountries(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = CountCountriesSession, count, COUNT_COUNTRIES
    definition, line_numbers = COUNT_COUNTRIES_DEFINITION, [5, 6]
    cases = (
        (("", "counts[country] + 1"), count.ERR_BLANK),
        (("0", "# + 1"), count.ERR_BLANK),
        (("0", "counts + 1"), count.ERR_NOT_A_NUMBER),
        (("country", "counts[country] + 1"), count.ERR_NOT_A_NUMBER),
        (("0", "counts(country) + 1"), count.ERR_NOT_A_NUMBER),
        (("0", "counts[brazil] + 1"), count.ERR_PYTHON),
        (("0", "counts[country + 1"), count.ERR_PYTHON),
        (("1", "1"), count.ERR_ALWAYS_ONE),
        (("0", "1"), count.ERR_ALWAYS_ONE),
        (("1", "counts[country]"), count.ERR_ALWAYS_ONE),
        (("0", "counts[country]"), count.ERR_ALWAYS_ZERO),
        (("1", "counts[country] + 1"), count.ERR_ONE_TOO_MANY),
        (("0", "counts[country] + 2"), count.ERR_OTHER_COUNTS),
    )
    right_answers = (
        ("0", "counts[country] + 1"),
        ("0", "1 + counts[country]"),
        ("0", "counts.get(country, 0) + 1"),
    )


class TestMatchIds(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = MatchIdsSession, match, MATCH_IDS
    definition, line_numbers = MATCH_IDS_DEFINITION, [5]
    cases = (
        (("",), match.ERR_NO_QUESTION),
        (("# in",), match.ERR_NO_QUESTION),
        (("player_id event_ids",), match.ERR_PYTHON),
        (("player in event_ids",), match.ERR_PYTHON),
        (("player_id in country_ids",), match.ERR_EVERYONE),
        (("event_ids",), match.ERR_EVERYONE),
        (("player_id == event_ids",), match.ERR_NOBODY),
        (("country_ids in event_ids",), match.ERR_NOBODY),
        (("player_id not in event_ids",), match.ERR_BACKWARDS),
        (('player_id == "P12"',), match.ERR_OTHER_PLAYERS),
    )
    right_answers = (("player_id in event_ids",), ("player_id in set(event_ids)",))

    def test_the_island_prints_zero_of_four(self):
        """O zero da cena é resposta certa, não falta de dado."""
        island = next(case for case in match.CASES if case.case_id == match.CASE_TUVALU)
        self.assertEqual(island.expected, "0 of 4: []")


if __name__ == "__main__":
    unittest.main()
