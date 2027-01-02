"""Desafios 2.4 A (contar por grupo) e 2.4 B (cruzar duas listas por id)."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)
sys.path.insert(0, os.path.dirname(__file__))

from challenge_checks import ChallengeChecks

import engines.challenges.count_countries.rules as count
import engines.challenges.match_ids.rules as match
from engines.challenges.count_countries.content import COUNT_COUNTRIES_DEFINITION
from engines.challenges.count_countries.session import CountCountriesSession
from engines.challenges.match_ids.content import MATCH_IDS_DEFINITION
from engines.challenges.match_ids.session import MatchIdsSession
from engines.screenplay.chapter_02.ep4 import COUNT_COUNTRIES, MATCH_IDS


class TestCountCountries(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = CountCountriesSession, count, COUNT_COUNTRIES
    definition, line_numbers = COUNT_COUNTRIES_DEFINITION, [5, 6]
    cases = (
        (('"0"', "counts[country] + 1"), count.ERR_NOT_A_NUMBER),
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
        (('"player_id"',), match.ERR_EVERYONE),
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
