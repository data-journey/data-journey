"""Desafios 1.4 A (if/elif) e 1.4 B (and/or/not): as primeiras linhas escritas inteiras."""

import os
import pickle
import sys
import unittest
from itertools import product
from pathlib import Path

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.active_player import rules as active
from engines.challenges.active_player.content import ACTIVE_PLAYER_DEFINITION, CHALLENGE_ID_ACTIVE_PLAYER
from engines.challenges.active_player.engine import ActivePlayerEngine
from engines.challenges.active_player.session import ActivePlayerSession
from engines.challenges.player_status import rules as status
from engines.challenges.player_status.content import CHALLENGE_ID_PLAYER_STATUS, PLAYER_STATUS_DEFINITION
from engines.challenges.player_status.engine import PlayerStatusEngine
from engines.challenges.player_status.session import PlayerStatusSession
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
from engines.core.typed_engine import MAX_PIECE_CHARS
from engines.registry import SCREEN_TYPED_PIECE, resume_or_create_session, screen_for_challenge
from engines.screenplay.ui_labels import BLANK_LINE_LABEL
from engines.story.free_time import BOND_INVITE_EPISODES

ELIF = "elif days_away <= 7:"
RESTING = 'status = "RESTING"'
STATUS_ANSWER = (ELIF, RESTING)
PLAYED = "has_played = matches > 0"
ACTIVE_ANSWER = (PLAYED, "active = recent_login and has_played")
CHALLENGES = (
    (CHALLENGE_ID_PLAYER_STATUS, PlayerStatusSession, PLAYER_STATUS_DEFINITION, STATUS_ANSWER, MENTOR_YARA),
    (CHALLENGE_ID_ACTIVE_PLAYER, ActivePlayerSession, ACTIVE_PLAYER_DEFINITION, ACTIVE_ANSWER, MENTOR_LIA),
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
        self.assertEqual({case[1] for case in self.CASES}, set(self.rules.ERROR_MENTOR_DISPATCH))

    def test_right_answers_pass(self):
        for pieces in self.RIGHT:
            with self.subTest(pieces=pieces):
                self.assertTrue(typed(self.session_class, pieces).run_tests().passed)


class TestPlayerStatus(DiagnosisCase, unittest.TestCase):
    session_class = PlayerStatusSession
    rules = status
    CASES = (
        (("", ""), status.ERR_TWO_ANSWERS),
        (("  ", ""), status.ERR_TWO_ANSWERS),
        (("", RESTING), status.ERR_NO_CONDITION),
        (("", "status = RESTING"), status.ERR_NO_CONDITION),
        (("elif days_away <= 7: # week", "status = RESTING"), status.ERR_NO_QUOTES),
        ((ELIF, 'status=="RESTING"'), status.ERR_COMPARED),
        ((ELIF, ""), status.ERR_NO_STATUS),
        (("else if days_away <= 7:", RESTING), status.ERR_ELSE_WITH_QUESTION),
        (("else:", RESTING), status.ERR_ELSE_WITH_QUESTION),
        (("elif days_away <= 7", RESTING), status.ERR_NO_COLON),
        ((ELIF, 'status == "RESTING"'), status.ERR_COMPARED),
        ((ELIF, "status = RESTING"), status.ERR_NO_QUOTES),
        ((ELIF, "status = resting"), status.ERR_NO_QUOTES),
        (("elif days <= 7:", RESTING), status.ERR_PYTHON),
        (("elif days_away =< 7:", RESTING), status.ERR_SWAPPED_SYMBOL),
        (("elif days_away => 7:", RESTING), status.ERR_SWAPPED_SYMBOL),
        (("elif days_away != 8:", RESTING), status.ERR_WRONG_RANGE),
        (("if days_away <= 7:", RESTING), status.ERR_SECOND_IF),
        (("elif days_away < 7:", RESTING), status.ERR_SEVEN_MISSED),
        (("elif days_away >= 7:", RESTING), status.ERR_REVERSED),
        (("elif days_away > 7:", RESTING), status.ERR_REVERSED),
        ((ELIF, 'status = "resting"'), status.ERR_OTHER_WORD),
        ((ELIF, 'status = "LOST"'), status.ERR_OTHER_WORD),
        (("elif days_away <= 30:", RESTING), status.ERR_WRONG_RANGE),
        (("elif days_away == 2:", RESTING), status.ERR_SEVEN_MISSED),
    )
    RIGHT = (
        STATUS_ANSWER,
        ("elif days_away < 8:", "status = 'RESTING'"),
        ("elif 1 < days_away <= 7:", RESTING),
        ("elif days_away > 1 and days_away <= 7:", RESTING),
    )

    def test_the_first_account_is_his_and_starts_lost(self):
        row = PlayerStatusSession().run_tests().rows_preview[0]
        self.assertEqual((row.expected, row.actual), ("status = RESTING", "status = LOST"))

    def test_python_error_marks_the_player_line(self):
        session = typed(PlayerStatusSession, ("elif days <= 7:", RESTING))
        session.run_tests()
        flagged = [line.line_id for line in session.code_lines() if line.is_flagged]
        self.assertEqual(flagged, [status.LINE_CONDITION])

    def test_the_indent_is_ready(self):
        line = next(line for line in PlayerStatusSession().code_lines() if line.line_id == status.LINE_STATUS)
        self.assertEqual(line.prefix, status.INDENT)


class TestActivePlayer(DiagnosisCase, unittest.TestCase):
    session_class = ActivePlayerSession
    rules = active
    CASES = (
        (("", "active = recent_login"), active.ERR_LOGIN_ONLY),
        ((PLAYED, "active = recent_login"), active.ERR_LOGIN_ONLY),
        (("has_played = matches >= 0", ACTIVE_ANSWER[1]), active.ERR_ZERO_COUNTS),
        ((PLAYED, "active = recent_login or has_played"), active.ERR_EITHER),
        ((PLAYED, "active = has_played"), active.ERR_PLAYED_ONLY),
        (("has_played = matches >= 0", "active = has_played"), active.ERR_ZERO_COUNTS),
        ((PLAYED, "active = True"), active.ERR_ANSWERS_DIFFER),
        ((PLAYED, "active = recent_logim # !"), active.ERR_PYTHON),
        (("has_played = matches > 1", ACTIVE_ANSWER[1]), active.ERR_ONE_MATCH_COUNTS),
        (("", ACTIVE_ANSWER[1]), active.ERR_NO_HAS_PLAYED),
        ((PLAYED, "active = recent_login && has_played"), active.ERR_SYMBOL),
        ((PLAYED, "active = recent_login & has_played"), active.ERR_SYMBOL),
        (("has_played = matches", ACTIVE_ANSWER[1]), active.ERR_NOT_YES_OR_NO),
        ((PLAYED, "active = recent_login and not has_played"), active.ERR_ANSWERS_DIFFER),
        ((PLAYED, "active = not recent_login"), active.ERR_ANSWERS_DIFFER),
        ((PLAYED, "active = recent_logim and has_played"), active.ERR_PYTHON),
        ((PLAYED, ""), active.ERR_PYTHON),
    )
    RIGHT = (
        ACTIVE_ANSWER,
        ("has_played = matches >= 1", "active = has_played and recent_login"),
        ("has_played = matches != 0", ACTIVE_ANSWER[1]),
        ("has_played = not matches == 0", ACTIVE_ANSWER[1]),
        ("", "active = recent_login and matches > 0"),
    )

    def test_first_test_shows_the_account_of_the_scene(self):
        row = ActivePlayerSession().run_tests().rows_preview[0]
        self.assertEqual((row.expected, row.actual), ("active = False", "active = True"))


class TestBothChallenges(unittest.TestCase):
    def test_definition_and_screen(self):
        for challenge_id, _session_class, definition, _answer, mentor_id in CHALLENGES:
            self.assertEqual(screen_for_challenge(challenge_id), SCREEN_TYPED_PIECE)
            self.assertEqual((definition.mentor_id, definition.effective_reward_mentors), (mentor_id, ()))

    def test_only_one_combination_of_blocks_passes(self):
        for engine, answer in ((PlayerStatusEngine(), STATUS_ANSWER), (ActivePlayerEngine(), ACTIVE_ANSWER)):
            session_class = PlayerStatusSession if isinstance(engine, PlayerStatusEngine) else ActivePlayerSession
            passing = []
            combinations = list(product(*(slot.blocks for slot in engine.slots)))
            for tokens in combinations:
                pieces = tuple(engine.block_code(token, "") for token in tokens)
                if typed(session_class, pieces).run_tests().passed:
                    passing.append(pieces)
            self.assertEqual(passing, [answer])
            self.assertLess(engine.definition.max_failed_tests_for_s, len(combinations) - 1)

    def test_a_blank_block_says_it_is_blank(self):
        for _challenge_id, session_class, _definition, _answer, _mentor in CHALLENGES:
            session = session_class()
            session.switch_mode()
            line_id = session.engine.slots[0].line_id
            for language in SUPPORTED_LANGUAGES:
                labels = [option.label for option in session.line_options(line_id, language)]
                self.assertEqual(labels[0], BLANK_LINE_LABEL[language])
                self.assertEqual(set(labels[1:]), {None})

    def test_answer_fits_the_field_and_no_text_gives_it_away(self):
        for _challenge_id, session_class, definition, answer, _mentor in CHALLENGES:
            self.assertLessEqual(max(map(len, answer)), MAX_PIECE_CHARS)
            for language in SUPPORTED_LANGUAGES:
                texts = [*session_class().engine.expected_lines(language), definition.briefing.example]
                texts += [hint[language] for hint in definition.hints.values()]
                self.assertFalse([text for text in texts for piece in answer if piece in text])

    def test_save_and_load_keep_the_text(self):
        for challenge_id, session_class, _definition, answer, _mentor in CHALLENGES:
            loaded = resume_or_create_session(pickle.loads(pickle.dumps(typed(session_class, answer))), challenge_id)
            self.assertIsInstance(loaded, session_class)
            self.assertTrue(loaded.run_tests().passed)


class TestBondScenes(unittest.TestCase):
    def test_every_invite_of_a_finished_episode_has_its_scene(self):
        """Convite sem cena travaria o jogo: o label é chamado pelo nome do evento."""
        chapters = Path(GAME_DIR) / "chapters"
        scripts = "\n".join(path.read_text(encoding="utf-8") for path in sorted(chapters.glob("*.rpy")))
        for event_id, episode_id in BOND_INVITE_EPISODES.items():
            if f"label {episode_id}:" in scripts:
                self.assertIn(f"label {event_id}:", scripts)
                self.assertIn(f"label {event_id}_invite:", scripts)


if __name__ == "__main__":
    unittest.main()
