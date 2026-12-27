"""Unit tests for the Chapter 0 Backpack Filter Engine."""

import itertools
import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.backpack_filter.engine import DEFAULT_ENGINE
from engines.challenges.backpack_filter.rules import VALID_ACTIONS, VALID_CONDITIONS
from engines.core.contracts import STATUS_PASS


def evaluate_backpack_rules(rules, language="pt_br", max_hint_tier=0):
    return DEFAULT_ENGINE.evaluate(rules, language=language, max_hint_tier=max_hint_tier)


class TestBackpackFilterEngine(unittest.TestCase):
    def test_valid_three_rule_solution_rank_s(self):
        rules = [
            {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
            {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
            {"condition": "ELSE", "action": "SELL"},
        ]
        result = evaluate_backpack_rules(rules, language="pt_br", max_hint_tier=0)

        self.assertTrue(result.passed)
        self.assertIsNone(result.error_code)
        self.assertEqual(result.mastery_rank, "S")
        self.assertEqual(result.mentor_id, "yara")
        self.assertEqual(result.mentor_expression, "blush")
        self.assertEqual(len(result.rows_preview), 5)
        self.assertTrue(all(row.status == "PASS" for row in result.rows_preview))

    def test_valid_four_rule_explicit_solution_with_single_quotes(self):
        rules = [
            {"condition": "rarity == 'SR'", "action": "KEEP"},
            {"condition": "rarity == 'R'", "action": "KEEP"},
            {"condition": "rarity == 'SSR'", "action": "LOCK_SSR"},
            {"condition": "rarity == 'C'", "action": "SELL"},
        ]
        result = evaluate_backpack_rules(rules, language="en", max_hint_tier=2)

        self.assertTrue(result.passed)
        self.assertEqual(result.mastery_rank, "A")
        self.assertIn("All 5 items passed", result.feedback_message)

    def test_valid_solution_with_tier_3_hint_gives_rank_b(self):
        rules = [
            {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
            {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
            {"condition": "ELSE", "action": "SELL"},
        ]
        result = evaluate_backpack_rules(rules, language="japanese", max_hint_tier=3)

        self.assertTrue(result.passed)
        self.assertEqual(result.mastery_rank, "B")
        self.assertEqual(result.mentor_expression, "happy")
        self.assertIn("合格", result.feedback_message)

    def test_starter_opens_with_the_order_mistake(self):
        """The first thing to fix is the `else` in the middle: the lesson of the Manga Guide."""
        result = evaluate_backpack_rules(DEFAULT_ENGINE.default_submission(), language=None)
        self.assertEqual(result.error_code, "ELSE_BEFORE_IF")

    def test_starter_with_else_moved_down_sells_the_ssr(self):
        first_rule, else_rule, last_rule = DEFAULT_ENGINE.default_submission()
        result = evaluate_backpack_rules([first_rule, last_rule, else_rule], language=None)

        self.assertFalse(result.passed)
        self.assertEqual(result.error_code, "SSR_SOLD")
        self.assertEqual(result.mentor_id, "yara")
        self.assertEqual(result.mentor_expression, "shock")
        self.assertIn("ASTRAL DRAGON BLADE", result.feedback_message)

    def test_kept_item_sold_has_its_own_reaction(self):
        """Forgetting the R/SR rule is the most common mistake: the line must say what to do."""
        rules = [{"condition": 'rarity == "SSR"', "action": "LOCK_SSR"}, {"condition": "ELSE", "action": "SELL"}]
        self.assertEqual(evaluate_backpack_rules(rules).error_code, "KEPT_ITEM_SOLD")
        rules[1]["action"] = "KEEP"
        self.assertEqual(evaluate_backpack_rules(rules).error_code, "WRONG_ACTION")

    def test_else_before_other_rules_is_detected(self):
        rules = [
            {"condition": "ELSE", "action": "SELL"},
            {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
            {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
        ]
        result = evaluate_backpack_rules(rules, language="pt_br")

        self.assertFalse(result.passed)
        self.assertEqual(result.error_code, "ELSE_BEFORE_IF")
        self.assertEqual(result.mentor_id, "yara")
        self.assertEqual(result.mentor_expression, "smug")
        self.assertIsNone(result.mastery_rank)

    def test_row_status_never_contradicts_expected_vs_got(self):
        """Any draft (a misplaced ELSE included): FAIL only where the action differs, and at least one FAIL."""
        rules = [
            {"condition": condition, "action": action} for condition in VALID_CONDITIONS for action in VALID_ACTIONS
        ]
        for draft in itertools.product(rules, repeat=3):
            result = DEFAULT_ENGINE.evaluate(draft)
            matches = [row.expected_action == row.actual_action for row in result.rows_preview]
            self.assertEqual([row.status == STATUS_PASS for row in result.rows_preview], matches)
            self.assertEqual(result.passed, all(matches))

    def test_ssr_kept_instead_of_locked(self):
        rules = [
            {"condition": 'rarity == "SSR"', "action": "KEEP"},
            {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
            {"condition": "ELSE", "action": "SELL"},
        ]
        result = evaluate_backpack_rules(rules, language="en")

        self.assertFalse(result.passed)
        self.assertEqual(result.error_code, "SSR_NOT_LOCKED")
        self.assertEqual(result.mentor_id, "yara")
        self.assertEqual(result.mentor_expression, "explaining")

    def test_unmatched_item_when_missing_else(self):
        rules = [
            {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
            {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
        ]
        result = evaluate_backpack_rules(rules, language="pt_br")

        self.assertFalse(result.passed)
        self.assertEqual(result.error_code, "UNMATCHED_ITEM")
        self.assertEqual(result.mentor_id, "lia")
        self.assertEqual(result.mentor_expression, "panic")
        unmatched_rows = [r for r in result.rows_preview if r.actual_action == "NONE"]
        self.assertEqual(len(unmatched_rows), 2)

    def test_wrong_action_on_common_items(self):
        rules = [
            {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
            {"condition": "ELSE", "action": "KEEP"},
        ]
        result = evaluate_backpack_rules(rules, language="pt_br")

        self.assertFalse(result.passed)
        self.assertEqual(result.error_code, "WRONG_ACTION")
        self.assertEqual(result.mentor_id, "lia")

    def test_empty_and_invalid_rules(self):
        empty_res = evaluate_backpack_rules([], language="pt_br")
        self.assertFalse(empty_res.passed)
        self.assertEqual(empty_res.error_code, "EMPTY_RULES")

        invalid_res = evaluate_backpack_rules(
            [{"condition": "DROP TABLE items", "action": "HACK"}],
            language="en",
        )
        self.assertFalse(invalid_res.passed)
        self.assertEqual(invalid_res.error_code, "INVALID_RULE")

    def test_submission_that_is_not_a_list_is_diagnosed(self):
        for submission in (5, "IF", {"condition": "else"}):
            with self.subTest(submission=submission):
                self.assertEqual(evaluate_backpack_rules(submission).error_code, "INVALID_RULE")

    def test_definition_and_hints_exist_for_all_languages(self):
        definition = DEFAULT_ENGINE.definition
        self.assertEqual(definition.challenge_id, "ch00_backpack_filter")
        self.assertEqual(definition.mode, "logic_blocks")
        for lang in ("pt_br", "en", "ja", None, "english", "japanese"):
            for tier in (1, 2, 3):
                hint = DEFAULT_ENGINE.get_hint(tier, lang)
                self.assertTrue(len(hint) > 10)


if __name__ == "__main__":
    unittest.main()
