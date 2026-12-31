"""Desafios 1.7 A (dicionário) e 1.7 B (lista de dicionários), e o recuo feito pelo jogador."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.player_card.rules as card
import engines.challenges.player_stack.rules as stack
from engines.challenges.player_card.content import CHALLENGE_ID_PLAYER_CARD, PLAYER_CARD_DEFINITION
from engines.challenges.player_card.engine import PlayerCardEngine
from engines.challenges.player_card.session import PlayerCardSession
from engines.challenges.player_stack.content import CHALLENGE_ID_PLAYER_STACK, PLAYER_STACK_DEFINITION
from engines.challenges.player_stack.engine import PlayerStackEngine
from engines.challenges.player_stack.session import PlayerStackSession
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.core.mentors import MENTOR_LIA
from engines.core.typed_editor import EditMode
from engines.core.typed_engine import INDENT, MAX_PIECE_CHARS
from engines.registry import SCREEN_TYPED_PIECE, resume_or_create_session, screen_for_challenge
from engines.screenplay.chapter_01.ep7 import PLAYER_CARD, PLAYER_STACK

CARD_ANSWER = 'matches = player["matches"]'
STACK_ANSWER = 'total = total + player["matches"]'
# What the stacks print at the end of the scene: the challenge never shows it.
SCENE_RESULT = "232 players"
CHALLENGES = (
    (CHALLENGE_ID_PLAYER_CARD, PlayerCardSession, PlayerCardEngine, PLAYER_CARD_DEFINITION, CARD_ANSWER, 0),
    (CHALLENGE_ID_PLAYER_STACK, PlayerStackSession, PlayerStackEngine, PLAYER_STACK_DEFINITION, STACK_ANSWER, 1),
)


def typed(session_class, piece, indent_level=0):
    """A session with `piece` written on its only line, pushed `indent_level` levels to the right."""
    session = session_class()
    line_id = session.engine.slots[0].line_id
    session.set_piece(line_id, piece)
    session.indent_line(line_id, indent_level)
    return session


class DiagnosisCase:
    """Contrato: `CASES` (texto, recuo, erro), `RIGHT`, `session_class` e `rules`."""

    def test_each_mistake_has_its_error(self):
        for piece, indent_level, error_code in self.CASES:
            with self.subTest(piece=piece, indent_level=indent_level):
                result = typed(self.session_class, piece, indent_level).run_tests()
                self.assertEqual(result.error_code, error_code)

    def test_every_error_is_covered_here(self):
        covered = {error_code for _piece, _indent, error_code in self.CASES}
        self.assertEqual(covered, set(self.rules.ERROR_MENTOR_DISPATCH))

    def test_every_error_has_its_line_in_the_screenplay(self):
        self.assertLessEqual(set(self.rules.ERROR_MENTOR_DISPATCH), set(self.lines.feedback))

    def test_right_answers_pass(self):
        for piece, indent_level in self.RIGHT:
            with self.subTest(piece=piece):
                self.assertTrue(typed(self.session_class, piece, indent_level).run_tests().passed)


class TestPlayerCard(DiagnosisCase, unittest.TestCase):
    session_class = PlayerCardSession
    rules = card
    lines = PLAYER_CARD
    CASES = (
        ("matches = player[2]", 0, card.ERR_BY_POSITION),
        ("matches = player[0]", 0, card.ERR_BY_POSITION),
        ("matches = player[matches]", 0, card.ERR_KEY_WITHOUT_QUOTES),
        ('matches = player["match"]', 0, card.ERR_NO_SUCH_KEY),
        ('matches = player["Matches"]', 0, card.ERR_NO_SUCH_KEY),
        ('matches = player["level"]', 0, card.ERR_OTHER_FIELD),
        ("matches = 3", 0, card.ERR_FIXED_NUMBER),
        ("", 0, card.ERR_NO_MATCHES),
        ('match = player["matches"]', 0, card.ERR_NO_MATCHES),
        ('matches = player["name"]', 0, card.ERR_CARD_DIFFERS),
        ("matches = 7", 0, card.ERR_CARD_DIFFERS),
        (f" {CARD_ANSWER}", 0, card.ERR_EXTRA_SPACE),
        ('matches = player("matches")', 0, card.ERR_PYTHON),
        ('matches = player["matches"', 0, card.ERR_PYTHON),
    )
    RIGHT = ((CARD_ANSWER, 0), ("matches=player['matches']", 0), ('matches = player.get("matches")', 0))

    def test_the_first_test_is_the_card_of_the_scene(self):
        row = PlayerCardSession().run_tests().rows_preview[0]
        self.assertEqual(row.expected, "Kiko: level 14, 3 matches")


class TestPlayerStack(DiagnosisCase, unittest.TestCase):
    session_class = PlayerStackSession
    rules = stack
    lines = PLAYER_STACK
    CASES = (
        ("", 0, stack.ERR_EMPTY_BODY),
        ("", 1, stack.ERR_EMPTY_BODY),
        (STACK_ANSWER, 0, stack.ERR_NO_INDENT),
        ('total = total + players["matches"]', 1, stack.ERR_WHOLE_STACK),
        ('total = player["matches"]', 1, stack.ERR_LAST_ONLY),
        ("total = total + player[matches]", 1, stack.ERR_KEY_WITHOUT_QUOTES),
        ('total = total + player["match"]', 1, stack.ERR_NO_SUCH_KEY),
        ("# soma", 1, stack.ERR_EMPTY_BODY),
        ('total = total + player["name"]', 1, stack.ERR_OTHER_FIELD),
        ("total = player['name']", 1, stack.ERR_OTHER_FIELD),
        ("if player:", 1, stack.ERR_PYTHON),
        ("total = total + 1", 1, stack.ERR_TOTAL_DIFFERS),
        ("total = total + player(matches)", 1, stack.ERR_PYTHON),
    )
    RIGHT = ((STACK_ANSWER, 1), ('total += player["matches"]', 1), ("total = total+player['matches']", 1))

    def test_the_stack_is_read_only_and_the_field_is_line_8(self):
        lines = PlayerStackSession().code_lines()
        self.assertEqual([line.line_no for line in lines if line.line_id], [8])
        self.assertEqual(lines[6].code, "for player in players:")

    def test_the_field_line_has_the_indent_buttons(self):
        line = next(line for line in PlayerStackSession().code_lines() if line.line_id)
        self.assertTrue(line.can_indent)


class TestIndentation(unittest.TestCase):
    """Decisão S1: do 1.7 em diante o jogador recua a linha; antes o recuo vinha pronto."""

    def setUp(self):
        self.session = PlayerStackSession()
        self.line_id = stack.LINE_BODY

    def field(self):
        return next(line for line in self.session.code_lines() if line.line_id == self.line_id)

    def test_starts_with_no_indentation(self):
        self.assertEqual((self.field().indent_level, self.field().code), (0, ""))

    def test_indent_goes_into_the_code_and_asks_for_a_new_test(self):
        self.session.run_tests()
        self.session.set_piece(self.line_id, STACK_ANSWER)
        self.session.run_tests()
        self.session.indent_line(self.line_id, 1)
        self.assertTrue(self.session.has_untested_edits)
        self.assertEqual(self.field().code, INDENT + STACK_ANSWER)
        self.assertEqual(self.session.current_submission().pieces, (INDENT + STACK_ANSWER,))

    def test_indent_stays_between_zero_and_the_slot_limit(self):
        self.session.indent_line(self.line_id, -1)
        self.assertEqual(self.field().indent_level, 0)
        self.session.indent_line(self.line_id, 5)
        self.assertEqual(self.field().indent_level, stack.BODY_MAX_INDENT)

    def test_an_indent_that_changes_nothing_keeps_the_last_test(self):
        self.session.run_tests()
        self.session.indent_line(self.line_id, -1)
        self.assertFalse(self.session.has_untested_edits)

    def test_tab_indents_only_lines_that_can_be_indented(self):
        self.assertTrue(PlayerStackSession().can_indent_active_line)
        self.assertFalse(PlayerCardSession().can_indent_active_line)

    def test_indenting_is_editing_and_restoring_undoes_it(self):
        self.session.indent_line(self.line_id, 1)
        self.assertTrue(self.session.has_progress)
        self.assertTrue(self.field().is_edited)
        self.session.reset_draft()
        self.assertEqual(self.field().indent_level, 0)

    def test_both_modes_share_the_indentation(self):
        self.session.indent_line(self.line_id, 1)
        self.session.switch_mode()
        self.assertEqual(self.session.edit_mode, EditMode.BLOCKS)
        self.assertEqual(self.field().indent_level, 1)
        options = self.session.line_options(self.line_id)
        self.assertTrue(all(option.code.startswith(INDENT) for option in options if option.code.strip()))


class TestBothChallenges(unittest.TestCase):
    def test_definition_and_screen(self):
        for challenge_id, _session, _engine, definition, _answer, _indent in CHALLENGES:
            self.assertEqual(screen_for_challenge(challenge_id), SCREEN_TYPED_PIECE)
            self.assertEqual((definition.mentor_id, definition.effective_reward_mentors), (MENTOR_LIA, ()))

    def test_only_one_block_passes(self):
        for _challenge_id, session_class, engine_class, definition, answer, indent_level in CHALLENGES:
            engine = engine_class()
            blocks = [engine.block_code(token, "") for token in engine.slots[0].blocks]
            passing = [piece for piece in blocks if typed(session_class, piece, indent_level).run_tests().passed]
            self.assertEqual(passing, [answer])
            self.assertLess(definition.max_failed_tests_for_s, len(blocks) - 1)

    def test_answer_fits_the_field_and_no_hint_gives_it_away(self):
        for _challenge_id, _session, engine_class, definition, answer, _indent in CHALLENGES:
            self.assertLessEqual(len(answer), MAX_PIECE_CHARS)
            for language in SUPPORTED_LANGUAGES:
                texts = [*engine_class().expected_lines(language), definition.briefing.example]
                texts += [hint[language] for hint in definition.hints.values()]
                self.assertFalse([text for text in texts if answer in text])

    def test_no_challenge_reveals_the_result_of_the_scene(self):
        for _challenge_id, _session, engine_class, definition, _answer, _indent in CHALLENGES:
            shown = [case.expected for case in engine_class().cases]
            shown += [definition.prompt[language] for language in SUPPORTED_LANGUAGES]
            self.assertNotIn(SCENE_RESULT, "\n".join(shown))

    def test_save_and_load_keep_the_text_and_the_indentation(self):
        for challenge_id, session_class, _engine, _definition, answer, indent_level in CHALLENGES:
            saved = pickle.dumps(typed(session_class, answer, indent_level))
            loaded = resume_or_create_session(pickle.loads(saved), challenge_id)
            self.assertIsInstance(loaded, session_class)
            self.assertTrue(loaded.run_tests().passed)

    def test_a_save_older_than_the_indentation_keeps_the_draft(self):
        for challenge_id, session_class, _engine, _definition, answer, _indent in CHALLENGES:
            old_session = typed(session_class, answer)
            old_session.request_hint()
            del old_session.__dict__["indent_levels"]
            loaded = resume_or_create_session(pickle.loads(pickle.dumps(old_session)), challenge_id)
            with self.subTest(challenge=challenge_id):
                self.assertEqual(list(loaded.typed_pieces.values()), [answer])
                self.assertEqual(list(loaded.indent_levels.values()), [0])
                self.assertEqual(loaded.max_hint_tier, old_session.max_hint_tier)


if __name__ == "__main__":
    unittest.main()
