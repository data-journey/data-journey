"""Desafios 2.2 A (ordenar do maior para o menor) e 2.2 B (dizer ao `sorted` qual campo comparar)."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.sort_cards.rules as cards
import engines.challenges.sort_points.rules as points
from engines.challenges.sort_cards.content import SORT_CARDS_DEFINITION
from engines.challenges.sort_cards.session import SortCardsSession
from engines.challenges.sort_points.content import SORT_POINTS_DEFINITION
from engines.challenges.sort_points.session import SortPointsSession
from engines.core.typed_output import shown_expected
from engines.python_runner.runner import run_code
from engines.screenplay.chapter_02.ep2 import SORT_CARDS, SORT_POINTS


def tested(session_class, piece):
    session = session_class()
    session.set_piece(session.engine.slots[0].line_id, piece)
    return session.run_tests()


class ChallengeChecks:
    """Cada classe filha diz a Session, as regras, as falas, os erros e as respostas certas."""

    def test_each_mistake_has_its_error(self):
        for piece, error_code in self.cases:
            with self.subTest(piece=piece):
                self.assertEqual(tested(self.session_class, piece).error_code, error_code)

    def test_every_error_is_covered_and_has_its_line(self):
        self.assertEqual({error_code for _piece, error_code in self.cases}, set(self.rules.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(self.rules.ERROR_MENTOR_DISPATCH), set(self.lines.feedback))

    def test_right_answers_pass(self):
        for piece in self.right_answers:
            with self.subTest(piece=piece):
                self.assertTrue(tested(self.session_class, piece).passed)

    def test_going_down_the_blocks_costs_the_s(self):
        engine = self.session_class().engine
        codes = [engine.block_codes[block] for block in engine.slots[0].blocks]
        failures = next(index for index, code in enumerate(codes) if tested(self.session_class, code).passed)
        self.assertGreater(failures, engine.definition.max_failed_tests_for_s)

    def test_the_field_is_the_line_the_prompt_names(self):
        editable = [line.line_no for line in self.session_class().code_lines() if line.line_id]
        self.assertEqual(editable, [self.line_no])

    def test_the_example_prints_what_it_says(self):
        example = self.definition.briefing.example
        said = tuple(text[2:] for text in example.splitlines() if text.startswith("# "))
        self.assertEqual(run_code(example).output, said)

    def test_the_session_survives_a_save(self):
        session = self.session_class()
        session.run_tests()
        self.assertEqual(pickle.loads(pickle.dumps(session)).file_label, session.file_label)


class TestSortPoints(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = SortPointsSession, points, SORT_POINTS
    definition, line_no = SORT_POINTS_DEFINITION, 2
    cases = (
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
    definition, line_no = SORT_CARDS_DEFINITION, 8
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
