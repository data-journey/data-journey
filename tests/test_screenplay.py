"""Roteiro (`engines.screenplay`): peças de fala, numeração do passo a passo e cobertura das falas por desafio."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

from engines.challenges.backpack_filter.rules import ERROR_MENTOR_DISPATCH as FILTER_ERROR_MENTORS
from engines.challenges.fix_functions.rules import ERROR_MENTOR_DISPATCH as FIX_ERROR_MENTORS
from engines.challenges.loop_sum.rules import ERR_INVALID_DRAFT
from engines.challenges.loop_sum.rules import ERROR_MENTOR_DISPATCH as LOOP_ERROR_MENTORS
from engines.challenges.training_extras.sr_stock import SR_STOCK_ERROR_MENTORS
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.screenplay.chapter_00 import BACKPACK_FILTER, FIX_FUNCTIONS, LOOP_SUM
from engines.screenplay.lines import SPEAKER_TAGS, ChallengeLines, line, say, step, walkthrough
from engines.screenplay.training import EVENT_FILTER, SR_STOCK

ALL_LANGS = (LANG_PT_BR, LANG_EN, LANG_JA)
FOCUS_SLOT = "slot_a"
HINT_TIERS = (1, 2, 3)

# Reações que cada roteiro precisa ter: todo erro com mentora definida + os 2 finais de aprovação.
REQUIRED_FEEDBACK: dict[str, tuple[ChallengeLines, set[str]]] = {
    "backpack_filter": (BACKPACK_FILTER, set(FILTER_ERROR_MENTORS)),
    "loop_sum": (LOOP_SUM, set(LOOP_ERROR_MENTORS)),
    "fix_functions": (FIX_FUNCTIONS, set(FIX_ERROR_MENTORS)),
    "sr_stock": (SR_STOCK, set(SR_STOCK_ERROR_MENTORS)),
}


def every_text(lines: ChallengeLines) -> list[dict[str, str]]:
    texts = [lines.title, lines.prompt, lines.pretest, *lines.hints.values(), *lines.feedback.values()]
    return texts + [text for _focus, text in lines.walkthrough]


class TestLinePieces(unittest.TestCase):
    def test_say_prepends_speaker_tag_per_language(self) -> None:
        spoken = say(MENTOR_YARA, pt_br="Oi", en="Hi", ja="やあ")
        self.assertEqual(spoken[LANG_PT_BR], "Yara: Oi")
        self.assertEqual(spoken[LANG_JA], "ヤラ：やあ")

    def test_line_has_no_tag(self) -> None:
        self.assertEqual(line(pt_br="A", en="B", ja="C"), {LANG_PT_BR: "A", LANG_EN: "B", LANG_JA: "C"})

    def test_unknown_speaker_fails_loudly(self) -> None:
        with self.assertRaises(KeyError):
            say("nobody", pt_br="", en="", ja="")

    def test_walkthrough_numbers_steps_and_keeps_focus(self) -> None:
        steps = walkthrough(step(pt_br="um", en="one", ja="一"), step(FOCUS_SLOT, pt_br="dois", en="two", ja="二"))
        self.assertEqual(steps[0], (None, {LANG_PT_BR: "Lia: Passo 1 — um", LANG_EN: "Lia: Step 1 — one",
                                           LANG_JA: "リア：ステップ1、一"}))
        self.assertEqual(steps[1][0], FOCUS_SLOT)
        self.assertEqual(steps[1][1][LANG_PT_BR], "Lia: Passo 2 — dois")


class TestScreenplayCoverage(unittest.TestCase):
    def test_every_text_has_all_languages(self) -> None:
        for lines in (BACKPACK_FILTER, LOOP_SUM, FIX_FUNCTIONS, EVENT_FILTER, SR_STOCK):
            for text in every_text(lines):
                with self.subTest(text=text.get(LANG_PT_BR, "")[:40]):
                    self.assertEqual(set(text), set(ALL_LANGS))
                    self.assertTrue(all(text[lang].strip() for lang in ALL_LANGS))

    def test_hints_cover_three_tiers_and_walkthrough_is_lias(self) -> None:
        lia_tags = SPEAKER_TAGS[MENTOR_LIA]
        for lines in (BACKPACK_FILTER, LOOP_SUM, FIX_FUNCTIONS, EVENT_FILTER, SR_STOCK):
            self.assertEqual(tuple(sorted(lines.hints)), HINT_TIERS)
            self.assertTrue(lines.walkthrough)
            for _focus, text in lines.walkthrough:
                self.assertTrue(all(text[lang].startswith(lia_tags[lang]) for lang in ALL_LANGS))

    def test_every_dispatched_error_and_pass_has_a_line(self) -> None:
        for name, (lines, error_codes) in REQUIRED_FEEDBACK.items():
            with self.subTest(challenge=name):
                missing = (error_codes | {FEEDBACK_PASS_HIGH, FEEDBACK_PASS_B}) - set(lines.feedback)
                self.assertFalse(missing, f"{name}: faltam falas para {sorted(missing)}")

    def test_training_reuses_chapter_line_instead_of_copying(self) -> None:
        self.assertIs(SR_STOCK.feedback[ERR_INVALID_DRAFT], LOOP_SUM.feedback[ERR_INVALID_DRAFT])


if __name__ == "__main__":
    unittest.main()
