"""Desafios 2.2 A (ordenar do maior para o menor) e 2.2 B (dizer ao `sorted` qual campo comparar)."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)
sys.path.insert(0, os.path.dirname(__file__))

from challenge_checks import ChallengeChecks, tested

import engines.challenges.sort_cards.rules as cards
import engines.challenges.sort_points.rules as points
from engines.challenges.sort_cards.content import SORT_CARDS_DEFINITION
from engines.challenges.sort_cards.session import SortCardsSession
from engines.challenges.sort_points.content import SORT_POINTS_DEFINITION
from engines.challenges.sort_points.session import SortPointsSession
from engines.core.typed_output import shown_expected
from engines.screenplay.chapter_02.ep2 import SORT_CARDS, SORT_POINTS


class TestSortPoints(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = SortPointsSession, points, SORT_POINTS
    definition, line_numbers = SORT_POINTS_DEFINITION, [2]
    cases = (
        ('"points"', points.ERR_OTHER_LIST),
        ("", points.ERR_NO_ORDER),
        ("# sorted", points.ERR_NO_ORDER),
        ("sorted(points)", points.ERR_ASCENDING),
        ("sorted(points, reverse=False)", points.ERR_ASCENDING),
        ("points", points.ERR_ARRIVAL),
        ("max(points)", points.ERR_OTHER_LIST),
        ("sorted(points, reverse=true)", points.ERR_PYTHON),
        ("sorted(points, reverse)", points.ERR_PYTHON),
        ("sorted(points reverse=True)", points.ERR_PYTHON),
        ("points.sort(reverse=True)", points.ERR_PYTHON),
    )
    right_answers = ("sorted(points, reverse=True)", "sorted( points,reverse = True )", "sorted(points)[::-1]")


class TestSortCards(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = SortCardsSession, cards, SORT_CARDS
    definition, line_numbers = SORT_CARDS_DEFINITION, [8]
    cases = (
        ("", cards.ERR_NO_KEY),
        ("# lambda", cards.ERR_NO_KEY),
        ('"points"', cards.ERR_TEXT_KEY),
        ('player["points"]', cards.ERR_NO_LAMBDA),
        ("points", cards.ERR_NO_LAMBDA),
        ("lambda player: player", cards.ERR_WHOLE_CARD),
        ("lambda player: points", cards.ERR_PYTHON),
        ('lambda player player["points"]', cards.ERR_PYTHON),
        ('lambda player: player["score"]', cards.ERR_PYTHON),
        ('lambda player: "points"', cards.ERR_NOT_ORDERED),
        ('lambda player: -player["points"]', cards.ERR_UPSIDE_DOWN),
        ('lambda p: (p["points"], p["id"])', cards.ERR_TIE_BROKEN),
        ('lambda player: player["id"]', cards.ERR_OTHER_FIELD),
    )
    right_answers = ('lambda player: player["points"]', "lambda p: p['points']", 'lambda card : card["points"] * 2')

    def test_the_tie_keeps_the_order_of_arrival(self):
        rows = {row.case_id: row.actual for row in tested(SortCardsSession, self.right_answers[0]).rows_preview}
        self.assertEqual(rows[cards.CASE_TIE].split("\n"), ["P31", "P25", "P12", "P40", "P04"])

    def test_lines_of_output_share_one_line_of_the_terminal(self):
        for row in tested(SortCardsSession, '"points"').rows_preview:
            self.assertNotIn("\n", shown_expected(row, is_stale=False))


if __name__ == "__main__":
    unittest.main()
