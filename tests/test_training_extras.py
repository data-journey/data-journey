"""Desafios extras do modo treino: Faxina Pré-Evento (Yara) e Estoque SR (Lia), sobre os motores existentes."""

import itertools
import os
import re
import sys
import unittest

GAME_DIR = os.path.join(os.path.dirname(__file__), "..", "game")
sys.path.insert(0, GAME_DIR)

from engines.challenges.backpack_filter.rules import (
    COND_ELSE,
    COND_SR,
    COND_SSR,
    ERR_ELSE_BEFORE_IF,
    ERR_SSR_SOLD,
    ERR_WRONG_ACTION,
    VALID_ACTIONS,
    VALID_CONDITIONS,
)
from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.challenges.loop_sum.rules import SLOT_CONDITION, SLOT_IDS, SLOT_RETURN
from engines.challenges.loop_sum.session import LoopSumSession
from engines.challenges.shared.item_code import ERR_RETURN_INSIDE_LOOP
from engines.challenges.training_extras.event_filter import (
    CHALLENGE_ID_EXTRA_EVENT_FILTER,
    EXTRA_EVENT_FILTER_DEFINITION,
    EXTRA_EVENT_FILTER_SOLUTION,
    EXTRA_EVENT_FILTER_VARIANT,
    build_extra_event_filter_engine,
)
from engines.challenges.training_extras.sr_stock import (
    CHALLENGE_ID_EXTRA_SR_STOCK,
    ERR_SUMS_NON_SR_ITEMS,
    ERR_SUMS_SOLD_ITEMS,
    EXTRA_SR_STOCK_DEFINITION,
    EXTRA_SR_STOCK_VARIANT,
    FILE_LABEL_SR_STOCK,
    FUNCTION_SIGNATURE_SR_STOCK,
    SR_STOCK_CORRECT_DRAFT,
    SR_STOCK_SLOT_OPTIONS,
    build_extra_sr_stock_engine,
)
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, MAX_HINT_TIER, MODE_LOGIC_BLOCKS, STATUS_PASS
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
from engines.data.datasets import (
    ACTION_KEEP,
    ACTION_LOCK_SSR,
    ACTION_SELL,
    CH00_EVENT_BACKPACK_ITEMS,
    RARITY_C,
    RARITY_R,
    RARITY_SR,
    RARITY_SSR,
)
from engines.progression.services.mastery import RANK_B, RANK_S
from engines.progression.services.training import ENTRY_MENTOR_ID
from engines.registry import (
    DEFAULT_REGISTRY,
    DEFAULT_TRAINING,
    SCREEN_LOGIC_BLOCKS,
    SCREEN_LOOP_BLOCKS,
    TRAINING_CHALLENGE_IDS,
    screen_for_challenge,
)

SR_STOCK_EXPECTED_TOTAL = sum(item["sell_gold"] for item in CH00_EVENT_BACKPACK_ITEMS if item["rarity"] == RARITY_SR)
EXTRA_RULE_COUNT = 3
YARA_TRAINING_CHALLENGES = 3
LIA_TRAINING_CHALLENGES = 2
WALKTHROUGH_STEP_COUNT = 4
PLACEHOLDER_IMAGES_PATH = os.path.join(GAME_DIR, "images", "placeholders.rpy")
IMAGE_DECLARATION = re.compile(r"^image (\w+) (\w+) =", re.MULTILINE)


def _rules(pairs):
    return [{"condition": condition, "action": action} for condition, action in pairs]


def _declared_sprites():
    with open(PLACEHOLDER_IMAGES_PATH, encoding="utf-8") as handle:
        return set(IMAGE_DECLARATION.findall(handle.read()))


class TestEventFilterExtra(unittest.TestCase):
    def setUp(self):
        self.engine = build_extra_event_filter_engine()

    def test_starter_has_two_lines_to_fix(self):
        result = self.engine.evaluate(self.engine.default_submission())
        self.assertEqual(result.error_code, ERR_WRONG_ACTION)
        failing = [row.rarity for row in result.rows_preview if row.status != STATUS_PASS]
        self.assertEqual(set(failing), {RARITY_R, RARITY_C})

    def test_starter_is_yesterdays_filter_with_ssr_on_top(self):
        """Hint 2 says "the top stays SSR": the starter must open with it."""
        self.assertEqual(self.engine.default_submission()[0], _rules(EXTRA_EVENT_FILTER_SOLUTION)[0])

    def test_solution_passes_with_rank_s_and_yara(self):
        result = self.engine.evaluate(_rules(EXTRA_EVENT_FILTER_SOLUTION))
        self.assertTrue(result.passed)
        self.assertEqual((result.mastery_rank, result.mentor_id), (RANK_S, MENTOR_YARA))
        with_cheat_sheet = self.engine.evaluate(_rules(EXTRA_EVENT_FILTER_SOLUTION), max_hint_tier=MAX_HINT_TIER)
        self.assertEqual(with_cheat_sheet.mastery_rank, RANK_B)

    def test_expected_actions_follow_the_new_rule(self):
        expected = {item["rarity"]: EXTRA_EVENT_FILTER_VARIANT.expected_action(item) for item in self.engine.items}
        new_rule = {RARITY_C: ACTION_SELL, RARITY_R: ACTION_SELL, RARITY_SR: ACTION_KEEP, RARITY_SSR: ACTION_LOCK_SSR}
        self.assertEqual(expected, new_rule)

    def test_only_the_new_rule_passes_brute_force(self):
        passing = []
        rule_choices = list(itertools.product(VALID_CONDITIONS, VALID_ACTIONS))
        for combo in itertools.product(rule_choices, repeat=EXTRA_RULE_COUNT):
            if self.engine.evaluate(_rules(combo)).passed:
                passing.append(combo)
        self.assertIn(tuple(EXTRA_EVENT_FILTER_SOLUTION), passing)
        for combo in passing:
            self.assertEqual(combo[-1], (COND_ELSE, ACTION_SELL))
            self.assertEqual(set(combo[:2]), {(COND_SSR, ACTION_LOCK_SSR), (COND_SR, ACTION_KEEP)})

    def test_structural_and_ssr_errors_still_work(self):
        else_first = _rules(((COND_ELSE, ACTION_SELL), (COND_SSR, ACTION_LOCK_SSR), (COND_SR, ACTION_KEEP)))
        self.assertEqual(self.engine.evaluate(else_first).error_code, ERR_ELSE_BEFORE_IF)
        sells_ssr = _rules(((COND_SR, ACTION_KEEP), (COND_ELSE, ACTION_SELL)))
        self.assertEqual(self.engine.evaluate(sells_ssr).error_code, ERR_SSR_SOLD)

    def test_session_uses_the_variant(self):
        session = BackpackFilterSession(self.engine)
        self.assertEqual(len(session.results.rows()), len(CH00_EVENT_BACKPACK_ITEMS))
        self.assertEqual(session.results.rows()[2].expected_action, ACTION_SELL)
        pretest_text = session.mentor_panel.content(LANG_EN)[2]
        self.assertEqual(pretest_text, EXTRA_EVENT_FILTER_DEFINITION.pretest_message[LANG_EN])


class TestSrStockExtra(unittest.TestCase):
    def setUp(self):
        self.engine = build_extra_sr_stock_engine()

    def test_starter_returns_inside_the_loop(self):
        self.assertEqual(self.engine.evaluate(self.engine.default_submission()).error_code, ERR_RETURN_INSIDE_LOOP)

    def test_correct_draft_sums_both_sr(self):
        self.assertEqual(self.engine.expected_total, SR_STOCK_EXPECTED_TOTAL)
        result = self.engine.evaluate(dict(SR_STOCK_CORRECT_DRAFT))
        self.assertTrue(result.passed)
        self.assertEqual((result.mentor_id, result.mastery_rank), (MENTOR_LIA, RANK_S))

    def test_only_the_correct_draft_passes_brute_force(self):
        passing = [
            combo
            for combo in itertools.product(*(SR_STOCK_SLOT_OPTIONS[slot] for slot in SLOT_IDS))
            if self.engine.evaluate(dict(zip(SLOT_IDS, combo, strict=True))).passed
        ]
        self.assertEqual(passing, [tuple(SR_STOCK_CORRECT_DRAFT[slot] for slot in SLOT_IDS)])

    def test_new_condition_errors(self):
        draft = dict(SR_STOCK_CORRECT_DRAFT)
        for condition, error_code in (
            (SR_STOCK_SLOT_OPTIONS[SLOT_CONDITION][0], ERR_SUMS_SOLD_ITEMS),
            (SR_STOCK_SLOT_OPTIONS[SLOT_CONDITION][2], ERR_SUMS_NON_SR_ITEMS),
        ):
            draft[SLOT_CONDITION] = condition
            self.assertEqual(self.engine.evaluate(dict(draft)).error_code, error_code)

    def test_every_error_has_localized_feedback(self):
        for code in (*EXTRA_SR_STOCK_VARIANT.wrong_value_errors.values(), *EXTRA_SR_STOCK_VARIANT.error_mentors):
            self.assertEqual(set(EXTRA_SR_STOCK_VARIANT.feedback_messages[code]), {LANG_PT_BR, LANG_EN, LANG_JA})

    def test_session_shows_the_new_function(self):
        session = LoopSumSession(self.engine)
        self.assertEqual(session.file_label, FILE_LABEL_SR_STOCK)
        self.assertEqual(session.code_lines()[0].code, f"def {FUNCTION_SIGNATURE_SR_STOCK}:")
        session.choose_line_option(SLOT_CONDITION, SR_STOCK_SLOT_OPTIONS[SLOT_CONDITION][1])
        self.assertEqual(session.draft[SLOT_CONDITION], SR_STOCK_SLOT_OPTIONS[SLOT_CONDITION][1])
        session.run_tests()
        self.assertTrue(session.is_flagged_slot(SLOT_RETURN))


class TestExtrasWiring(unittest.TestCase):
    def test_registered_with_their_screens_and_mentors(self):
        self.assertEqual(screen_for_challenge(CHALLENGE_ID_EXTRA_EVENT_FILTER), SCREEN_LOGIC_BLOCKS)
        self.assertEqual(screen_for_challenge(CHALLENGE_ID_EXTRA_SR_STOCK), SCREEN_LOOP_BLOCKS)
        self.assertTrue(DEFAULT_REGISTRY.has(CHALLENGE_ID_EXTRA_EVENT_FILTER))
        self.assertIn(CHALLENGE_ID_EXTRA_SR_STOCK, TRAINING_CHALLENGE_IDS)
        mentors = [row[ENTRY_MENTOR_ID] for row in DEFAULT_TRAINING.entries({})]
        self.assertEqual(mentors.count(MENTOR_YARA), YARA_TRAINING_CHALLENGES)
        self.assertEqual(mentors.count(MENTOR_LIA), LIA_TRAINING_CHALLENGES)

    def test_extras_never_pay_story_affinity_and_have_full_content(self):
        for definition in (EXTRA_EVENT_FILTER_DEFINITION, EXTRA_SR_STOCK_DEFINITION):
            self.assertFalse(definition.awards_affinity)
            self.assertEqual(set(definition.hints), {1, 2, MAX_HINT_TIER})
            for text in (definition.title, definition.prompt, *definition.hints.values()):
                self.assertEqual(set(text), {LANG_PT_BR, LANG_EN, LANG_JA})
            self.assertEqual(len(definition.walkthrough), WALKTHROUGH_STEP_COUNT)

    def test_every_mentor_expression_has_a_sprite(self):
        declared = _declared_sprites()
        sr_stock_used = set(EXTRA_SR_STOCK_VARIANT.error_mentors.values())
        sr_stock_used.update(EXTRA_SR_STOCK_VARIANT.pass_mentors.values())
        self.assertLessEqual(sr_stock_used, declared)
        for engine in (build_extra_event_filter_engine(), build_extra_sr_stock_engine()):
            is_filter = engine.definition.mode == MODE_LOGIC_BLOCKS
            session = BackpackFilterSession(engine) if is_filter else LoopSumSession(engine)
            self.assertIn(session.engine.definition.pretest_mentor, declared)


if __name__ == "__main__":
    unittest.main()
