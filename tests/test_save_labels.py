"""Pontos de volta dos saves: todo Guia e desafio chamado na história precisa de `from after_<id>`."""

import re
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
GAME_DIR = REPO_ROOT / "game"
if str(GAME_DIR) not in sys.path:
    sys.path.insert(0, str(GAME_DIR))

from engines.challenges.active_player.content import CHALLENGE_ID_ACTIVE_PLAYER
from engines.challenges.call_mother.content import CHALLENGE_ID_CALL_MOTHER
from engines.challenges.champion.content import CHALLENGE_ID_CHAMPION
from engines.challenges.clean_name.content import CHALLENGE_ID_CLEAN_NAME
from engines.challenges.collect_ids.content import CHALLENGE_ID_COLLECT_IDS
from engines.challenges.count_countries.content import CHALLENGE_ID_COUNT_COUNTRIES
from engines.challenges.first_assert.content import CHALLENGE_ID_FIRST_ASSERT
from engines.challenges.first_function.content import CHALLENGE_ID_FIRST_FUNCTION
from engines.challenges.function_result.content import CHALLENGE_ID_FUNCTION_RESULT
from engines.challenges.goal_check.content import CHALLENGE_ID_GOAL_CHECK
from engines.challenges.greeting_label.content import CHALLENGE_ID_GREETING_LABEL
from engines.challenges.hourly_total.content import CHALLENGE_ID_HOURLY_TOTAL
from engines.challenges.import_hour.content import CHALLENGE_ID_IMPORT_HOUR
from engines.challenges.match_ids.content import CHALLENGE_ID_MATCH_IDS
from engines.challenges.missing_level.content import CHALLENGE_ID_MISSING_LEVEL
from engines.challenges.party_list.content import CHALLENGE_ID_PARTY_LIST
from engines.challenges.player_answers.content import CHALLENGE_ID_PLAYER_ANSWERS
from engines.challenges.player_card.content import CHALLENGE_ID_PLAYER_CARD
from engines.challenges.player_mould.content import CHALLENGE_ID_PLAYER_MOULD
from engines.challenges.player_stack.content import CHALLENGE_ID_PLAYER_STACK
from engines.challenges.player_status.content import CHALLENGE_ID_PLAYER_STATUS
from engines.challenges.podium.content import CHALLENGE_ID_PODIUM
from engines.challenges.read_csv.content import CHALLENGE_ID_READ_CSV
from engines.challenges.read_error.content import CHALLENGE_ID_READ_ERROR
from engines.challenges.read_hour.content import CHALLENGE_ID_READ_HOUR
from engines.challenges.same_second.content import CHALLENGE_ID_SAME_SECOND
from engines.challenges.skip_blank.content import CHALLENGE_ID_SKIP_BLANK
from engines.challenges.sort_cards.content import CHALLENGE_ID_SORT_CARDS
from engines.challenges.sort_points.content import CHALLENGE_ID_SORT_POINTS
from engines.challenges.stop_report.content import CHALLENGE_ID_STOP_REPORT
from engines.challenges.suspect_account.content import CHALLENGE_ID_SUSPECT_ACCOUNT
from engines.challenges.total_gems.content import CHALLENGE_ID_TOTAL_GEMS
from engines.challenges.unique_ids.content import CHALLENGE_ID_UNIQUE_IDS
from engines.challenges.weekly_report.content import CHALLENGE_ID_WEEKLY_REPORT
from engines.challenges.welcome_message.content import CHALLENGE_ID_WELCOME_MESSAGE
from engines.challenges.who_came_back.content import CHALLENGE_ID_WHO_CAME_BACK
from engines.data.glossary_ch00 import CH00_ENTRIES
from engines.data.glossary_model import (
    NOTE_ALGO_IF_ELSE,
    NOTE_AND_OR_NOT,
    NOTE_APPEND,
    NOTE_CLASS,
    NOTE_COMPARISON,
    NOTE_COMPREHENSION,
    NOTE_COUNT_GROUP,
    NOTE_CSV,
    NOTE_DATES,
    NOTE_DICT,
    NOTE_F_STRING,
    NOTE_FUNCTION,
    NOTE_GET,
    NOTE_IMPORT,
    NOTE_INHERITANCE,
    NOTE_JSON,
    NOTE_LAMBDA,
    NOTE_LIST_INDEX,
    NOTE_LIST_OF_DICTS,
    NOTE_LOOP_ACCUMULATOR,
    NOTE_MATCH_BY_ID,
    NOTE_METHOD,
    NOTE_RAISE,
    NOTE_READ_ERROR,
    NOTE_SCOPE,
    NOTE_SET,
    NOTE_SLICE,
    NOTE_SORTED,
    NOTE_SUPER,
    NOTE_TESTING,
    NOTE_TEXT_METHODS,
    NOTE_TRY_EXCEPT,
    NOTE_TYPES_INT,
    NOTE_VARIABLE_TEXT,
)
from engines.registry import CHALLENGE_ID_CH00, CHALLENGE_ID_FIX_FUNCTIONS, CHALLENGE_ID_LOOP_SUM

CALL = re.compile(r"^\s*call dj_run_\w+\(.*?\)(.*)$", re.MULTILINE)
RETURN_LABEL = re.compile(r"^ from after_(\w+)$")


class TestSaveLabels(unittest.TestCase):
    def test_every_call_has_a_stable_return_label(self):
        """Sem o `from`, o Ren'Py dá um nome novo ao ponto de volta em cada build e o save antigo quebra."""
        for chapter in (GAME_DIR / "chapters").glob("*.rpy"):
            for clause in CALL.findall(chapter.read_text(encoding="utf-8")):
                with self.subTest(chapter=chapter.name, clause=clause):
                    self.assertRegex(clause, RETURN_LABEL)

    def test_prologue_labels_match_the_ids(self):
        text = (GAME_DIR / "chapters" / "ch00_prologue.rpy").read_text(encoding="utf-8")
        labels = [RETURN_LABEL.match(clause).group(1) for clause in CALL.findall(text)]
        notes = [entry.note_id for entry in CH00_ENTRIES]
        challenges = (CHALLENGE_ID_CH00, CHALLENGE_ID_LOOP_SUM, CHALLENGE_ID_FIX_FUNCTIONS)
        expected = [step for pair in zip(notes, challenges, strict=True) for step in pair]
        self.assertEqual(labels, expected)

    def test_each_challenge_of_the_python_chapters_comes_right_after_its_note(self):
        steps_by_episode = {
            "ch01_ep1": (NOTE_VARIABLE_TEXT, CHALLENGE_ID_GREETING_LABEL, NOTE_F_STRING, CHALLENGE_ID_WELCOME_MESSAGE),
            "ch01_ep2": (NOTE_TEXT_METHODS, CHALLENGE_ID_CLEAN_NAME, NOTE_READ_ERROR, CHALLENGE_ID_READ_ERROR),
            "ch01_ep3": (NOTE_TYPES_INT, CHALLENGE_ID_TOTAL_GEMS, NOTE_COMPARISON, CHALLENGE_ID_GOAL_CHECK),
            "ch01_ep4": (NOTE_ALGO_IF_ELSE, CHALLENGE_ID_PLAYER_STATUS, NOTE_AND_OR_NOT, CHALLENGE_ID_ACTIVE_PLAYER),
            "ch01_ep5": (NOTE_LIST_INDEX, CHALLENGE_ID_CHAMPION, NOTE_SLICE, CHALLENGE_ID_PODIUM),
            "ch01_ep6": (NOTE_LOOP_ACCUMULATOR, CHALLENGE_ID_HOURLY_TOTAL, NOTE_APPEND, CHALLENGE_ID_PARTY_LIST),
            "ch01_ep7": (NOTE_DICT, CHALLENGE_ID_PLAYER_CARD, NOTE_LIST_OF_DICTS, CHALLENGE_ID_PLAYER_STACK),
            "ch01_ep8": (NOTE_FUNCTION, CHALLENGE_ID_FIRST_FUNCTION, NOTE_SCOPE, CHALLENGE_ID_FUNCTION_RESULT),
            # O desafio de fechamento não tem conceito novo, por isso não tem nota antes.
            "ch01_ep9": (NOTE_TESTING, CHALLENGE_ID_FIRST_ASSERT, CHALLENGE_ID_WEEKLY_REPORT),
            "ch02_ep1": (NOTE_TRY_EXCEPT, CHALLENGE_ID_SKIP_BLANK, NOTE_GET, CHALLENGE_ID_MISSING_LEVEL),
            "ch02_ep2": (NOTE_SORTED, CHALLENGE_ID_SORT_POINTS, NOTE_LAMBDA, CHALLENGE_ID_SORT_CARDS),
            "ch02_ep3": (NOTE_COMPREHENSION, CHALLENGE_ID_COLLECT_IDS, NOTE_SET, CHALLENGE_ID_UNIQUE_IDS),
            "ch02_ep4": (NOTE_COUNT_GROUP, CHALLENGE_ID_COUNT_COUNTRIES, NOTE_MATCH_BY_ID, CHALLENGE_ID_MATCH_IDS),
            "ch02_ep5": (NOTE_IMPORT, CHALLENGE_ID_IMPORT_HOUR, NOTE_DATES, CHALLENGE_ID_READ_HOUR),
            "ch02_ep6": (NOTE_CSV, CHALLENGE_ID_READ_CSV, NOTE_JSON, CHALLENGE_ID_WHO_CAME_BACK),
            "ch02_ep7": (NOTE_CLASS, CHALLENGE_ID_PLAYER_MOULD, NOTE_METHOD, CHALLENGE_ID_PLAYER_ANSWERS),
            "ch02_ep8": (NOTE_INHERITANCE, CHALLENGE_ID_SUSPECT_ACCOUNT, NOTE_SUPER, CHALLENGE_ID_CALL_MOTHER),
            "ch02_ep9": (NOTE_RAISE, CHALLENGE_ID_STOP_REPORT, CHALLENGE_ID_SAME_SECOND),
        }
        for episode, steps in steps_by_episode.items():
            with self.subTest(episode=episode):
                text = (GAME_DIR / "chapters" / f"{episode}.rpy").read_text(encoding="utf-8")
                calls = re.findall(r'call dj_run_(?:manga_panel|challenge)\("(\w+)"\) from after_(\w+)', text)
                # A nota já aberta em outro capítulo leva o episódio no nome do ponto de retorno.
                found = [(step, name.removeprefix(f"{episode}_")) for step, name in calls]
                self.assertEqual(found, [(step, step) for step in steps])


if __name__ == "__main__":
    unittest.main()
