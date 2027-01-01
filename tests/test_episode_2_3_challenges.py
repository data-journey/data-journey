"""Desafios 2.3 A (ficar só com um campo de cada ficha) e 2.3 B (tirar os repetidos)."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.collect_ids.rules as collect
import engines.challenges.unique_ids.rules as unique
from engines.challenges.collect_ids.content import COLLECT_IDS_DEFINITION
from engines.challenges.collect_ids.session import CollectIdsSession
from engines.challenges.unique_ids.content import UNIQUE_IDS_DEFINITION
from engines.challenges.unique_ids.session import UniqueIdsSession
from engines.python_runner.runner import run_code
from engines.screenplay.chapter_02.ep3 import COLLECT_IDS, UNIQUE_IDS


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


class TestCollectIds(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = CollectIdsSession, collect, COLLECT_IDS
    definition, line_no = COLLECT_IDS_DEFINITION, 5
    cases = (
        ("", collect.ERR_NO_LIST),
        ("# for", collect.ERR_NO_LIST),
        ("players", collect.ERR_WHOLE_CARDS),
        ("[player for player in players]", collect.ERR_WHOLE_CARDS),
        ('player["id"]', collect.ERR_NO_FOR),
        ('players["id"]', collect.ERR_NO_FOR),
        ('[player["id"]]', collect.ERR_NO_FOR),
        ('player["id"] for player in players', collect.ERR_NO_BRACKETS),
        ('(player["id"] for player in players)', collect.ERR_NO_BRACKETS),
        ("[player[id] for player in players]", collect.ERR_PYTHON),
        ('[for player in players: player["id"]]', collect.ERR_PYTHON),
        ('[player["name"] for player in players]', collect.ERR_PYTHON),
        ('[player["points"] for player in players]', collect.ERR_OTHER_LIST),
        ('["id" for player in players]', collect.ERR_OTHER_LIST),
        ('{player["id"] for player in players}', collect.ERR_NO_BRACKETS),
    )
    right_answers = (
        '[player["id"] for player in players]',
        "[p['id'] for p in players]",
        '[ card.get("id") for card in players ]',
        'list(player["id"] for player in players)',
    )


class TestUniqueIds(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = UniqueIdsSession, unique, UNIQUE_IDS
    definition, line_no = UNIQUE_IDS_DEFINITION, 2
    cases = (
        ("", unique.ERR_NO_SET),
        ("# set", unique.ERR_NO_SET),
        ("set ids", unique.ERR_PYTHON),
        ("Set(ids)", unique.ERR_PYTHON),
        ("{ids}", unique.ERR_PYTHON),
        ("len(set(ids))", unique.ERR_PYTHON),
        ("ids", unique.ERR_REPEATED),
        ("sorted(ids)", unique.ERR_REPEATED),
        ("[id for id in ids]", unique.ERR_REPEATED),
        ("ids[0]", unique.ERR_OTHER_IDS),
        ("set(ids[0])", unique.ERR_OTHER_IDS),
    )
    right_answers = ("set(ids)", "set( ids )", "list(set(ids))", "{player for player in ids}")


if __name__ == "__main__":
    unittest.main()
