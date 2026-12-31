"""Roteiro (`engines.screenplay`): peças de fala, passo a passo e cobertura das falas por desafio."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

from engines.challenges.active_player.rules import ERROR_MENTOR_DISPATCH as ACTIVE_ERROR_MENTORS
from engines.challenges.backpack_filter.rules import ERROR_MENTOR_DISPATCH as FILTER_ERROR_MENTORS
from engines.challenges.champion.rules import ERROR_MENTOR_DISPATCH as CHAMPION_ERROR_MENTORS
from engines.challenges.clean_name.rules import ERROR_MENTOR_DISPATCH as CLEAN_ERROR_MENTORS
from engines.challenges.fix_functions.rules import ERROR_MENTOR_DISPATCH as FIX_ERROR_MENTORS
from engines.challenges.goal_check.rules import ERROR_MENTOR_DISPATCH as GOAL_ERROR_MENTORS
from engines.challenges.greeting_label.rules import ERROR_MENTOR_DISPATCH as GREETING_ERROR_MENTORS
from engines.challenges.hourly_total.rules import ERROR_MENTOR_DISPATCH as HOURLY_ERROR_MENTORS
from engines.challenges.loop_sum.rules import ERR_INVALID_DRAFT
from engines.challenges.loop_sum.rules import ERROR_MENTOR_DISPATCH as LOOP_ERROR_MENTORS
from engines.challenges.party_list.rules import ERROR_MENTOR_DISPATCH as PARTY_ERROR_MENTORS
from engines.challenges.player_status.rules import ERROR_MENTOR_DISPATCH as STATUS_ERROR_MENTORS
from engines.challenges.podium.rules import ERROR_MENTOR_DISPATCH as PODIUM_ERROR_MENTORS
from engines.challenges.read_error.rules import ERROR_MENTOR_DISPATCH as READ_ERROR_MENTORS
from engines.challenges.total_gems.rules import ERROR_MENTOR_DISPATCH as TOTAL_ERROR_MENTORS
from engines.challenges.training_extras.sr_stock import SR_STOCK_ERROR_MENTORS
from engines.challenges.welcome_message.rules import ERROR_MENTOR_DISPATCH as WELCOME_ERROR_MENTORS
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_YARA
from engines.screenplay.chapter_00 import BACKPACK_FILTER, FIX_FUNCTIONS, LOOP_SUM
from engines.screenplay.chapter_01.ep1 import GREETING_LABEL, WELCOME_MESSAGE
from engines.screenplay.chapter_01.ep2 import CLEAN_NAME, READ_ERROR
from engines.screenplay.chapter_01.ep3 import GOAL_CHECK, TOTAL_GEMS
from engines.screenplay.chapter_01.ep4 import ACTIVE_PLAYER, PLAYER_STATUS
from engines.screenplay.chapter_01.ep5 import CHAMPION, PODIUM
from engines.screenplay.chapter_01.ep6 import HOURLY_TOTAL, PARTY_LIST
from engines.screenplay.lines import SPEAKER_NAMES, ChallengeLines, line, say, step, walkthrough
from engines.screenplay.training import EVENT_FILTER, SR_STOCK

ALL_LANGS = (LANG_PT_BR, LANG_EN, LANG_JA)
FOCUS_SLOT = "slot_a"
HINT_TIERS = (1, 2, 3)
CH00_LINES = (BACKPACK_FILTER, LOOP_SUM, FIX_FUNCTIONS, EVENT_FILTER, SR_STOCK)
ALL_LINES = (
    *CH00_LINES,
    GREETING_LABEL,
    WELCOME_MESSAGE,
    CLEAN_NAME,
    READ_ERROR,
    TOTAL_GEMS,
    GOAL_CHECK,
    PLAYER_STATUS,
    ACTIVE_PLAYER,
    CHAMPION,
    PODIUM,
    HOURLY_TOTAL,
    PARTY_LIST,
)

# Reações que cada roteiro precisa ter: todo erro com mentora definida + os 2 finais de aprovação.
REQUIRED_FEEDBACK: dict[str, tuple[ChallengeLines, set[str]]] = {
    "backpack_filter": (BACKPACK_FILTER, set(FILTER_ERROR_MENTORS)),
    "loop_sum": (LOOP_SUM, set(LOOP_ERROR_MENTORS)),
    "fix_functions": (FIX_FUNCTIONS, set(FIX_ERROR_MENTORS)),
    "sr_stock": (SR_STOCK, set(SR_STOCK_ERROR_MENTORS)),
    "greeting_label": (GREETING_LABEL, set(GREETING_ERROR_MENTORS)),
    "welcome_message": (WELCOME_MESSAGE, set(WELCOME_ERROR_MENTORS)),
    "clean_name": (CLEAN_NAME, set(CLEAN_ERROR_MENTORS)),
    "read_error": (READ_ERROR, set(READ_ERROR_MENTORS)),
    "total_gems": (TOTAL_GEMS, set(TOTAL_ERROR_MENTORS)),
    "goal_check": (GOAL_CHECK, set(GOAL_ERROR_MENTORS)),
    "player_status": (PLAYER_STATUS, set(STATUS_ERROR_MENTORS)),
    "active_player": (ACTIVE_PLAYER, set(ACTIVE_ERROR_MENTORS)),
    "champion": (CHAMPION, set(CHAMPION_ERROR_MENTORS)),
    "podium": (PODIUM, set(PODIUM_ERROR_MENTORS)),
    "hourly_total": (HOURLY_TOTAL, set(HOURLY_ERROR_MENTORS)),
    "party_list": (PARTY_LIST, set(PARTY_ERROR_MENTORS)),
}


def every_text(lines: ChallengeLines) -> list[dict[str, str]]:
    texts = [lines.title, lines.prompt, lines.pretest, *lines.hints.values(), *lines.feedback.values()]
    return texts + [text for _focus, text in lines.walkthrough]


class TestLinePieces(unittest.TestCase):
    def test_say_leaves_the_name_to_the_panel(self) -> None:
        self.assertEqual(say(MENTOR_YARA, pt_br="Oi", en="Hi", ja="やあ"), line(pt_br="Oi", en="Hi", ja="やあ"))

    def test_line_has_no_tag(self) -> None:
        self.assertEqual(line(pt_br="A", en="B", ja="C"), {LANG_PT_BR: "A", LANG_EN: "B", LANG_JA: "C"})

    def test_unknown_speaker_fails_loudly(self) -> None:
        with self.assertRaises(KeyError):
            say("nobody", pt_br="", en="", ja="")

    def test_walkthrough_keeps_order_and_focus(self) -> None:
        steps = walkthrough(step(pt_br="Um", en="One", ja="一"), step(FOCUS_SLOT, pt_br="Dois", en="Two", ja="二"))
        self.assertEqual(steps[0], (None, line(pt_br="Um", en="One", ja="一")))
        self.assertEqual(steps[1], (FOCUS_SLOT, line(pt_br="Dois", en="Two", ja="二")))


class TestScreenplayCoverage(unittest.TestCase):
    def test_every_text_has_all_languages(self) -> None:
        for lines in ALL_LINES:
            for text in every_text(lines):
                with self.subTest(text=text.get(LANG_PT_BR, "")[:40]):
                    self.assertEqual(set(text), set(ALL_LANGS))
                    self.assertTrue(all(text[lang].strip() for lang in ALL_LANGS))

    def test_hints_cover_three_tiers_and_there_is_a_walkthrough(self) -> None:
        for lines in ALL_LINES:
            self.assertEqual(tuple(sorted(lines.hints)), HINT_TIERS)
            self.assertTrue(lines.walkthrough)

    def test_no_text_repeats_the_name_the_panel_already_shows(self) -> None:
        names = tuple(name for names in SPEAKER_NAMES.values() for name in names.values())
        prefixes = tuple(name + separator for name in names for separator in (":", "："))
        for lines in ALL_LINES:
            for text in every_text(lines):
                with self.subTest(text=text[LANG_PT_BR][:40]):
                    self.assertFalse([lang for lang in ALL_LANGS if text[lang].startswith(prefixes)])

    def test_every_dispatched_error_and_pass_has_a_line(self) -> None:
        for name, (lines, error_codes) in REQUIRED_FEEDBACK.items():
            with self.subTest(challenge=name):
                missing = (error_codes | {FEEDBACK_PASS_HIGH, FEEDBACK_PASS_B}) - set(lines.feedback)
                self.assertFalse(missing, f"{name}: faltam falas para {sorted(missing)}")

    def test_training_reuses_chapter_line_instead_of_copying(self) -> None:
        self.assertIs(SR_STOCK.feedback[ERR_INVALID_DRAFT], LOOP_SUM.feedback[ERR_INVALID_DRAFT])


if __name__ == "__main__":
    unittest.main()
