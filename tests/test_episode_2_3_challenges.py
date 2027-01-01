"""Desafios 2.3 A (ficar só com um campo de cada ficha) e 2.3 B (tirar os repetidos)."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)
sys.path.insert(0, os.path.dirname(__file__))

from challenge_checks import ChallengeChecks

import engines.challenges.collect_ids.rules as collect
import engines.challenges.unique_ids.rules as unique
from engines.challenges.collect_ids.content import COLLECT_IDS_DEFINITION
from engines.challenges.collect_ids.session import CollectIdsSession
from engines.challenges.unique_ids.content import UNIQUE_IDS_DEFINITION
from engines.challenges.unique_ids.session import UniqueIdsSession
from engines.screenplay.chapter_02.ep3 import COLLECT_IDS, UNIQUE_IDS


class TestCollectIds(ChallengeChecks, unittest.TestCase):
    session_class, rules, lines = CollectIdsSession, collect, COLLECT_IDS
    definition, line_numbers = COLLECT_IDS_DEFINITION, [5]
    cases = (
        ('"players"', collect.ERR_NO_FOR),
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
    definition, line_numbers = UNIQUE_IDS_DEFINITION, [2]
    cases = (
        ('"ids"', unique.ERR_OTHER_IDS),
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
