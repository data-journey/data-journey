"""Desafios 2.1 A (pular e contar a ficha em branco) e 2.1 B (pedir um campo que pode não existir)."""

import os
import pickle
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

import engines.challenges.missing_level.rules as level
import engines.challenges.skip_blank.rules as skip
from engines.challenges.missing_level.content import MISSING_LEVEL_DEFINITION
from engines.challenges.missing_level.engine import MissingLevelEngine
from engines.challenges.missing_level.session import MissingLevelSession
from engines.challenges.skip_blank.content import SKIP_BLANK_DEFINITION
from engines.challenges.skip_blank.engine import SkipBlankEngine
from engines.challenges.skip_blank.session import SkipBlankSession
from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.data.glossary_ch02 import CH02_ENTRIES
from engines.python_runner.runner import run_code
from engines.screenplay.chapter_02.ep1 import MISSING_LEVEL, SKIP_BLANK

EXCEPT, COUNT = "except ValueError:", "skipped = skipped + 1"
RESERVE = 'player.get("level", "no level")'


def skip_tested(except_piece=EXCEPT, skip_piece=COUNT):
    session = SkipBlankSession()
    session.set_piece(skip.LINE_EXCEPT, except_piece)
    session.set_piece(skip.LINE_SKIP, skip_piece)
    return session.run_tests()


def level_tested(piece):
    session = MissingLevelSession()
    session.set_piece(level.LINE_LEVEL, piece)
    return session.run_tests()


def failures_before_passing(engine):
    """Testes reprovados de quem desce as listas de blocos, uma combinação por vez."""
    slots = engine.slots
    positions = range(max(len(slot.blocks) for slot in slots))
    session_class = SkipBlankSession if len(slots) > 1 else MissingLevelSession
    for failed, position in enumerate(positions):
        session = session_class()
        for slot in slots:
            block = slot.blocks[min(position, len(slot.blocks) - 1)]
            session.set_piece(slot.line_id, engine.block_codes[block])
        if session.run_tests().passed:
            return failed
    return len(positions)


class TestSkipBlank(unittest.TestCase):
    CASES = (
        ("except KeyError:", "pass", skip.ERR_OTHER_ERROR),
        ("except TypeError:", COUNT, skip.ERR_OTHER_ERROR),
        ("", COUNT, skip.ERR_NO_EXCEPT),
        ("# except", COUNT, skip.ERR_NO_EXCEPT),
        (EXCEPT, "", skip.ERR_NO_ACTION),
        ("except:", COUNT, skip.ERR_CATCHES_ALL),
        ("except Exception:", COUNT, skip.ERR_CATCHES_ALL),
        ("except (ValueError, KeyError):", COUNT, skip.ERR_CATCHES_ALL),
        (EXCEPT, "pass", skip.ERR_NOT_COUNTED),
        (EXCEPT, 'print("blank")', skip.ERR_NOT_COUNTED),
        (EXCEPT, "total = total + 1", skip.ERR_COUNTED_AS_PLAYER),
        (EXCEPT, "skipped = 1", skip.ERR_WRONG_COUNT),
        (EXCEPT, 'total = "blank"', skip.ERR_PYTHON),
        (EXCEPT, "skiped = skiped + 1", skip.ERR_PYTHON),
        ("except ValueError", COUNT, skip.ERR_PYTHON),
        ("except valueError:", COUNT, skip.ERR_PYTHON),
    )

    def test_each_mistake_has_its_error(self):
        for except_piece, skip_piece, error_code in self.CASES:
            with self.subTest(pieces=(except_piece, skip_piece)):
                self.assertEqual(skip_tested(except_piece, skip_piece).error_code, error_code)

    def test_every_error_is_covered_and_has_its_line(self):
        self.assertEqual({case[-1] for case in self.CASES}, set(skip.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(skip.ERROR_MENTOR_DISPATCH), set(SKIP_BLANK.feedback))

    def test_right_answers_pass(self):
        for except_piece, skip_piece in (
            (EXCEPT, COUNT),
            ("except ValueError as error:", "skipped += 1"),
            ("except (ValueError):", "skipped = 1 + skipped"),
        ):
            with self.subTest(pieces=(except_piece, skip_piece)):
                self.assertTrue(skip_tested(except_piece, skip_piece).passed)

    def test_the_surprise_must_stop_the_file(self):
        rows = {row.case_id: row.actual for row in skip_tested().rows_preview}
        self.assertEqual(rows[skip.CASE_ONE_BLANK], "2 skipped: 1")
        self.assertEqual(rows[skip.CASE_TWO_BLANKS], "1 skipped: 2")
        self.assertEqual(rows[skip.CASE_SURPRISE], skip.SURPRISE)

    def test_the_fields_are_the_lines_the_prompt_names(self):
        self.assertEqual([line.line_no for line in SkipBlankSession().code_lines() if line.line_id], [11, 12])


class TestMissingLevel(unittest.TestCase):
    CASES = (
        ("", level.ERR_NO_LEVEL),
        ("# level", level.ERR_NO_LEVEL),
        ('player["level"]', level.ERR_BRACKET),
        ('player["lvl"]', level.ERR_BRACKET),
        ('player.get("level")', level.ERR_NO_RESERVE),
        ('player.get("level", None)', level.ERR_NO_RESERVE),
        ('"no level"', level.ERR_LOST_LEVEL),
        ('player.get("no level", "level")', level.ERR_LOST_LEVEL),
        ('player.get("lvl", "no level")', level.ERR_LOST_LEVEL),
        ('player.get("level") or "no level"', level.ERR_BLANK_REPLACED),
        ('player.get("level", "0")', level.ERR_OTHER_RESERVE),
        ('player.get("level", "No level")', level.ERR_OTHER_RESERVE),
        ("player.get(level, no_level)", level.ERR_PYTHON),
        ('player.get["level"]', level.ERR_PYTHON),
        ('player.get("level" "no level"', level.ERR_PYTHON),
    )

    def test_each_mistake_has_its_error(self):
        for piece, error_code in self.CASES:
            with self.subTest(piece=piece):
                self.assertEqual(level_tested(piece).error_code, error_code)

    def test_every_error_is_covered_and_has_its_line(self):
        self.assertEqual({error_code for _piece, error_code in self.CASES}, set(level.ERROR_MENTOR_DISPATCH))
        self.assertLessEqual(set(level.ERROR_MENTOR_DISPATCH), set(MISSING_LEVEL.feedback))

    def test_right_answers_pass(self):
        for piece in (RESERVE, "player.get('level', 'no level')", 'player.get("level","no level")'):
            with self.subTest(piece=piece):
                self.assertTrue(level_tested(piece).passed)

    def test_a_blank_level_is_not_a_missing_one(self):
        rows = {row.case_id: row.actual for row in level_tested(RESERVE).rows_preview}
        self.assertEqual(rows[level.CASE_BLANK], "['', 'no level', '7']")

    def test_the_field_is_the_line_the_prompt_names(self):
        self.assertEqual([line.line_no for line in MissingLevelSession().code_lines() if line.line_id], [7])


class TestEpisode(unittest.TestCase):
    def test_going_down_the_blocks_costs_the_s_or_never_passes(self):
        for engine in (SkipBlankEngine(), MissingLevelEngine()):
            with self.subTest(engine=type(engine).__name__):
                limit = engine.definition.max_failed_tests_for_s
                self.assertGreater(failures_before_passing(engine), limit - 1)

    def test_the_examples_print_what_they_say(self):
        for definition in (SKIP_BLANK_DEFINITION, MISSING_LEVEL_DEFINITION):
            example = definition.briefing.example
            said = tuple(text[2:] for text in example.splitlines() if text.startswith("# "))
            with self.subTest(challenge=definition.challenge_id):
                self.assertEqual(run_code(example).output, said)

    def test_sessions_survive_a_save(self):
        for session in (SkipBlankSession(), MissingLevelSession()):
            session.run_tests()
            restored = pickle.loads(pickle.dumps(session))
            self.assertEqual(restored.file_label, session.file_label)

    def test_each_note_has_four_slides_in_every_language(self):
        for entry in CH02_ENTRIES:
            self.assertEqual(len(entry.slides), 4)
            for slide in entry.slides:
                self.assertTrue(all(slide.caption[language] for language in SUPPORTED_LANGUAGES))


if __name__ == "__main__":
    unittest.main()
