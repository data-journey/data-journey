"""Desafios 1.5 A (lista e índice) e 1.5 B (fatia): três listas de tamanhos diferentes em cada um."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.champion import rules as champion
from engines.challenges.champion.content import CHALLENGE_ID_CHAMPION, CHAMPION_DEFINITION
from engines.challenges.champion.engine import ChampionEngine
from engines.challenges.champion.session import ChampionSession
from engines.challenges.podium import rules as podium
from engines.challenges.podium.content import CHALLENGE_ID_PODIUM, PODIUM_DEFINITION
from engines.challenges.podium.engine import PodiumEngine
from engines.challenges.podium.session import PodiumSession
from engines.challenges.shared.rankings import ranking_line
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.mentors import MENTOR_LIA
from engines.core.typed_engine import MAX_PIECE_CHARS
from engines.registry import SCREEN_TYPED_PIECE, resume_or_create_session, screen_for_challenge

CHAMPION_ANSWER = "champion = top_players[0]"
PODIUM_ANSWER = "podium = top_players[0:3]"
THIRD_PLACE = "ZecaPudim"
CHALLENGES = (
    (CHALLENGE_ID_CHAMPION, ChampionSession, ChampionEngine, CHAMPION_DEFINITION, CHAMPION_ANSWER),
    (CHALLENGE_ID_PODIUM, PodiumSession, PodiumEngine, PODIUM_DEFINITION, PODIUM_ANSWER),
)


def typed(session_class, piece):
    session = session_class()
    session.set_piece(session.engine.slots[0].line_id, piece)
    return session


class DiagnosisCase:
    """Contrato: `CASES`, `RIGHT`, `session_class` e `rules`."""

    def test_each_mistake_has_its_error(self):
        for piece, error_code in self.CASES:
            with self.subTest(piece=piece):
                self.assertEqual(typed(self.session_class, piece).run_tests().error_code, error_code)

    def test_every_error_is_covered_here(self):
        self.assertEqual({error_code for _piece, error_code in self.CASES}, set(self.rules.ERROR_MENTOR_DISPATCH))

    def test_right_answers_pass(self):
        for piece in self.RIGHT:
            with self.subTest(piece=piece):
                self.assertTrue(typed(self.session_class, piece).run_tests().passed)


class TestChampion(DiagnosisCase, unittest.TestCase):
    session_class = ChampionSession
    rules = champion
    CASES = (
        ("champion = top_players[1]", champion.ERR_SECOND),
        ("champion = top_players[-1]", champion.ERR_LAST),
        ('champion = "CometaRuim"', champion.ERR_FIXED_NAME),
        ("champion = top_players", champion.ERR_WHOLE_LIST),
        ("champion = top_players[0:1]", champion.ERR_WHOLE_LIST),
        ("champion = top_players[-2]", champion.ERR_OTHER_PLAYER),
        ("champion = top_players(0)", champion.ERR_PARENTHESES),
        ('champion = top_players["0"]', champion.ERR_NOT_A_NUMBER),
        ("champion = top_players[0, 1]", champion.ERR_NOT_A_NUMBER),
        ("champion = top_players[2]", champion.ERR_OUT_OF_LIST),
        ("", champion.ERR_NO_CHAMPION),
        ("champion == top_players[0]", champion.ERR_NO_CHAMPION),
        ("champion = top_player[0]", champion.ERR_PYTHON),
        ("champion = top_players[0", champion.ERR_PYTHON),
    )
    RIGHT = (CHAMPION_ANSWER, "champion=top_players[ 0 ]", "champion = top_players[0:1][0]")

    def test_the_first_test_repeats_the_scene(self):
        row = ChampionSession().run_tests().rows_preview[0]
        self.assertEqual((row.expected, row.actual), ("1st place: CometaRuim", "1st place: Kaiten9"))


class TestPodium(DiagnosisCase, unittest.TestCase):
    session_class = PodiumSession
    rules = podium
    CASES = (
        ("podium = top_players[0:2]", podium.ERR_STILL_TWO),
        ("podium = top_players[:2]", podium.ERR_STILL_TWO),
        ("podium = top_players[0:4]", podium.ERR_ONE_TOO_MANY),
        ("podium = top_players[1:3]", podium.ERR_CHAMPION_LEFT_OUT),
        ("podium = top_players[1:4]", podium.ERR_CHAMPION_LEFT_OUT),
        ("podium = top_players", podium.ERR_WHOLE_LIST),
        ("podium = top_players[0:]", podium.ERR_WHOLE_LIST),
        ("podium = top_players[2]", podium.ERR_ONE_PERSON),
        ("podium = top_players[3]", podium.ERR_ONE_PERSON),
        ("podium = top_players[2:3]", podium.ERR_LIST_DIFFERS),
        ("podium = top_players[0:1]", podium.ERR_LIST_DIFFERS),
        ("podium = top_players[0, 3]", podium.ERR_COMMA),
        ("podium = top_players[0-3]", podium.ERR_DASH),
        ("podium = top_players(0:3)", podium.ERR_PARENTHESES),
        ("", podium.ERR_NO_PODIUM),
        ("podiun = top_players[0:3]", podium.ERR_NO_PODIUM),
        ("podium = top_players[0:3", podium.ERR_PYTHON),
        ("podium = top_players[0;3]", podium.ERR_PYTHON),
    )
    RIGHT = (PODIUM_ANSWER, "podium = top_players[:3]", "podium = top_players[0 : 3]")


class TestBothChallenges(unittest.TestCase):
    def test_definition_and_screen(self):
        for challenge_id, _session, _engine, definition, _answer in CHALLENGES:
            self.assertEqual(screen_for_challenge(challenge_id), SCREEN_TYPED_PIECE)
            self.assertEqual((definition.mentor_id, definition.effective_reward_mentors), (MENTOR_LIA, ()))

    def test_only_one_block_passes_and_trying_them_all_costs_the_rank(self):
        for _challenge_id, session_class, engine_class, definition, answer in CHALLENGES:
            engine = engine_class()
            codes = [engine.block_code(token, "") for token in engine.slots[0].blocks]
            passing = [code for code in codes if typed(session_class, code).run_tests().passed]
            self.assertEqual(passing, [answer])
            self.assertLess(definition.max_failed_tests_for_s, len(codes) - 1)

    def test_answer_fits_the_field_and_no_text_gives_it_away(self):
        for _challenge_id, _session, engine_class, definition, answer in CHALLENGES:
            self.assertLessEqual(len(answer), MAX_PIECE_CHARS)
            for language in SUPPORTED_LANGUAGES:
                texts = [*engine_class().expected_lines(language), definition.briefing.example]
                texts += [hint[language] for hint in definition.hints.values()]
                self.assertFalse([text for text in texts if answer in text])

    def test_no_challenge_reveals_the_third_place(self):
        """O nome só aparece quando a moldura de bronze acende, depois do desafio B."""
        for _challenge_id, _session, engine_class, definition, _answer in CHALLENGES:
            rankings = "\n".join(line for case in engine_class().cases for line in case.given_lines)
            texts = [text[language] for language in SUPPORTED_LANGUAGES for text in definition.hints.values()]
            self.assertNotIn(THIRD_PLACE, "\n".join((rankings, *texts)))

    def test_ranking_line_is_valid_python(self):
        self.assertEqual(ranking_line(("Mochi", "Rex")), 'top_players = ["Mochi", "Rex"]')

    def test_save_and_load_keep_the_text(self):
        for challenge_id, session_class, _engine, _definition, answer in CHALLENGES:
            loaded = resume_or_create_session(pickle.loads(pickle.dumps(typed(session_class, answer))), challenge_id)
            self.assertIsInstance(loaded, session_class)
            self.assertTrue(loaded.run_tests().passed)


if __name__ == "__main__":
    unittest.main()
