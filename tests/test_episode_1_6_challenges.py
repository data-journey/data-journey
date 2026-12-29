"""Desafios 1.6 A (for com soma) e 1.6 B (append com filtro): linhas do jogador em volta de um laço pronto."""

import os
import pickle
import sys
import unittest
from itertools import product

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.hourly_total import rules as hourly
from engines.challenges.hourly_total.content import CHALLENGE_ID_HOURLY_TOTAL, HOURLY_TOTAL_DEFINITION
from engines.challenges.hourly_total.engine import HourlyTotalEngine
from engines.challenges.hourly_total.session import HourlyTotalSession
from engines.challenges.party_list import rules as party
from engines.challenges.party_list.content import CHALLENGE_ID_PARTY_LIST, PARTY_LIST_DEFINITION
from engines.challenges.party_list.engine import PartyListEngine
from engines.challenges.party_list.session import PartyListSession
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
from engines.core.typed_engine import MAX_PIECE_CHARS
from engines.registry import SCREEN_TYPED_PIECE, resume_or_create_session, screen_for_challenge

ZERO = "total = 0"
TOTAL_ANSWER = (ZERO, "")
EMPTY = "played = []"
APPEND = "played.append(matches)"
PARTY_ANSWER = (EMPTY, APPEND)
SCENE_RESULT = "968"
CHALLENGES = (
    (CHALLENGE_ID_HOURLY_TOTAL, HourlyTotalSession, HourlyTotalEngine, HOURLY_TOTAL_DEFINITION, TOTAL_ANSWER),
    (CHALLENGE_ID_PARTY_LIST, PartyListSession, PartyListEngine, PARTY_LIST_DEFINITION, PARTY_ANSWER),
)


def typed(session_class, pieces):
    session = session_class()
    for slot, piece in zip(session.engine.slots, pieces, strict=True):
        session.set_piece(slot.line_id, piece)
    return session


class DiagnosisCase:
    """Contrato: `CASES`, `RIGHT`, `session_class` e `rules`."""

    def test_each_mistake_has_its_error(self):
        for pieces, error_code in self.CASES:
            with self.subTest(pieces=pieces):
                self.assertEqual(typed(self.session_class, pieces).run_tests().error_code, error_code)

    def test_every_error_is_covered_here(self):
        self.assertEqual({error_code for _pieces, error_code in self.CASES}, set(self.rules.ERROR_MENTOR_DISPATCH))

    def test_right_answers_pass(self):
        for pieces in self.RIGHT:
            with self.subTest(pieces=pieces):
                self.assertTrue(typed(self.session_class, pieces).run_tests().passed)


class TestHourlyTotal(DiagnosisCase, unittest.TestCase):
    session_class = HourlyTotalSession
    rules = hourly
    CASES = (
        (("", ZERO), hourly.ERR_STILL_RESETS),
        ((ZERO, ZERO), hourly.ERR_STILL_RESETS),
        ((ZERO, "total = players"), hourly.ERR_STILL_RESETS),
        (("", ""), hourly.ERR_NO_TOTAL),
        (("Total = 0", ""), hourly.ERR_NO_TOTAL),
        (("total = 1", ""), hourly.ERR_STARTS_FULL),
        ((ZERO, "total = total + players"), hourly.ERR_COUNTED_TWICE),
        ((ZERO, "total += players"), hourly.ERR_COUNTED_TWICE),
        (("total == 0", ""), hourly.ERR_COMPARED),
        (('total = "0"', ""), hourly.ERR_NOT_A_NUMBER),
        (("total = new_players", ""), hourly.ERR_NOT_A_NUMBER),
        ((ZERO, "total = total + 1"), hourly.ERR_TOTAL_DIFFERS),
        (("total = zero", ""), hourly.ERR_PYTHON),
        (("total 0", ""), hourly.ERR_PYTHON),
    )
    RIGHT = (TOTAL_ANSWER, ("total=0", "   "), (ZERO, "pass"), ("total = 0.0 * 0 or 0", ""))

    def test_the_first_test_repeats_the_scene(self):
        row = HourlyTotalSession().run_tests().rows_preview[0]
        self.assertEqual((row.expected, row.actual), ("total = 95", "total = 45"))


class TestPartyList(DiagnosisCase, unittest.TestCase):
    session_class = PartyListSession
    rules = party
    CASES = (
        (("", ""), party.ERR_BOTH_BLANK),
        ((EMPTY, ""), party.ERR_NO_APPEND),
        (("", APPEND), party.ERR_NO_LIST),
        (("played == []", APPEND), party.ERR_NO_LIST),
        (("played = 0", APPEND), party.ERR_NOT_A_LIST),
        (('played = ""', APPEND), party.ERR_NOT_A_LIST),
        (("played = [0]", APPEND), party.ERR_STARTS_FULL),
        (("played = matches_today", APPEND), party.ERR_STARTS_FULL),
        ((EMPTY, "played = played.append(matches)"), party.ERR_ASSIGNED_APPEND),
        ((EMPTY, "append(matches)"), party.ERR_LOOSE_APPEND),
        ((EMPTY, "played.append[matches]"), party.ERR_SQUARE_APPEND),
        ((EMPTY, "played = played + matches"), party.ERR_ADDED),
        ((EMPTY, "played += matches"), party.ERR_ADDED),
        ((EMPTY, "played = [matches]"), party.ERR_REPLACED),
        ((EMPTY, "played = matches"), party.ERR_REPLACED),
        ((EMPTY, "played = []"), party.ERR_REPLACED),
        ((EMPTY, "played.append(matches_today)"), party.ERR_OTHER_ITEM),
        ((EMPTY, 'played.append("matches")'), party.ERR_OTHER_ITEM),
        ((EMPTY, "played.append(1)"), party.ERR_OTHER_ITEM),
        ((EMPTY, "played.add(matches)"), party.ERR_PYTHON),
        ((EMPTY, "played.append matches"), party.ERR_PYTHON),
        ((EMPTY, "played.append(match)"), party.ERR_PYTHON),
    )
    RIGHT = (PARTY_ANSWER, ("played = [ ]", "played.append( matches )"), (EMPTY, "played = played + [matches]"))


class TestLinesAbove(unittest.TestCase):
    """O laço é só de leitura e fica entre as duas linhas do jogador."""

    def test_the_editor_shows_the_loop_between_the_fields(self):
        lines = HourlyTotalSession().code_lines()
        self.assertEqual([line.line_no for line in lines], list(range(1, 7)))
        self.assertEqual([line.line_id for line in lines if line.line_id], [hourly.LINE_BEFORE, hourly.LINE_INSIDE])
        self.assertEqual(lines[2].code, hourly.LOOP_LINE)
        self.assertEqual([line.line_no for line in lines if line.line_id], [2, 4])

    def test_the_error_marks_the_right_field(self):
        cases = (
            (HourlyTotalSession, ("total = zero", ""), hourly.LINE_BEFORE),
            (PartyListSession, (EMPTY, "played.append(match)"), party.LINE_APPEND),
        )
        for session_class, pieces, line_id in cases:
            session = typed(session_class, pieces)
            session.run_tests()
            self.assertEqual([line.line_id for line in session.code_lines() if line.is_flagged], [line_id])

    def test_an_error_on_a_ready_line_marks_no_field(self):
        session = typed(HourlyTotalSession, ("", ""))
        session.run_tests()
        self.assertFalse([line for line in session.code_lines() if line.is_flagged])


class TestBothChallenges(unittest.TestCase):
    def test_definition_and_screen(self):
        for challenge_id, _session, _engine, definition, _answer in CHALLENGES:
            mentor_id = MENTOR_YARA if challenge_id == CHALLENGE_ID_HOURLY_TOTAL else MENTOR_LIA
            self.assertEqual(screen_for_challenge(challenge_id), SCREEN_TYPED_PIECE)
            self.assertEqual((definition.mentor_id, definition.effective_reward_mentors), (mentor_id, ()))

    def test_only_one_combination_of_blocks_passes(self):
        for _challenge_id, session_class, engine_class, definition, answer in CHALLENGES:
            engine = engine_class()
            combinations = [
                tuple(engine.block_code(token, "") for token in tokens)
                for tokens in product(*(slot.blocks for slot in engine.slots))
            ]
            passing = [pieces for pieces in combinations if typed(session_class, pieces).run_tests().passed]
            self.assertEqual(passing, [answer])
            self.assertLess(definition.max_failed_tests_for_s, len(combinations) - 1)

    def test_answer_fits_the_field_and_no_hint_gives_it_away(self):
        for _challenge_id, _session, engine_class, definition, answer in CHALLENGES:
            self.assertLessEqual(max(map(len, answer)), MAX_PIECE_CHARS)
            for language in SUPPORTED_LANGUAGES:
                texts = [*engine_class().expected_lines(language), definition.briefing.example]
                texts += [hint[language] for hint in definition.hints.values()]
                self.assertFalse([text for text in texts for piece in answer if piece and piece in text])

    def test_no_challenge_reveals_the_result_of_the_scene(self):
        for _challenge_id, _session, engine_class, definition, _answer in CHALLENGES:
            shown = [case.expected for case in engine_class().cases]
            shown += [definition.prompt[language] for language in SUPPORTED_LANGUAGES]
            self.assertNotIn(SCENE_RESULT, "\n".join(shown))

    def test_save_and_load_keep_the_text(self):
        for challenge_id, session_class, _engine, _definition, answer in CHALLENGES:
            loaded = resume_or_create_session(pickle.loads(pickle.dumps(typed(session_class, answer))), challenge_id)
            self.assertIsInstance(loaded, session_class)
            self.assertTrue(loaded.run_tests().passed)


if __name__ == "__main__":
    unittest.main()
