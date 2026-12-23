"""Peças compartilhadas dos motores: passo a passo da Lia (`core.walkthrough`) e variantes de conteúdo."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

from engines.challenges.backpack_filter.content import CH00_FILTER_VARIANT
from engines.challenges.backpack_filter.variant import FilterVariant
from engines.challenges.loop_sum.content import LOOP_SUM_VARIANT
from engines.challenges.loop_sum.rules import ERR_ACCUMULATOR_RESET, SLOT_TOTAL_INIT
from engines.challenges.loop_sum.variant import LoopVariant
from engines.core.contracts import LANG_EN, LANG_PT_BR
from engines.core.walkthrough import CLOSED, UNLOCK_FAILED_TESTS, Walkthrough
from engines.data.datasets import ACTION_SELL, RARITY_SSR

FOCUS_SLOT = "slot_a"
STEPS = (
    (FOCUS_SLOT, {LANG_PT_BR: "Passo 1", LANG_EN: "Step 1"}),
    (None, {LANG_PT_BR: "Passo 2", LANG_EN: "Step 2"}),
)


class TestWalkthrough(unittest.TestCase):
    def setUp(self):
        self.walkthrough = Walkthrough(STEPS)

    def _unlock(self):
        for _ in range(UNLOCK_FAILED_TESTS):
            self.walkthrough.record_failed_test(saw_final_hint=True)

    def test_locked_until_a_failed_test_after_the_final_hint(self):
        self.walkthrough.record_failed_test(saw_final_hint=False)
        self.assertFalse(self.walkthrough.open())
        self.assertEqual(self.walkthrough.step, CLOSED)
        self._unlock()
        self.assertTrue(self.walkthrough.open())
        self.assertTrue(self.walkthrough.is_showing)

    def test_steps_focus_text_and_close_after_last(self):
        self._unlock()
        self.walkthrough.open()
        self.assertEqual((self.walkthrough.step_number, self.walkthrough.focus_id), (1, FOCUS_SLOT))
        self.assertEqual(self.walkthrough.text(LANG_EN), "Step 1")
        self.walkthrough.next_step()
        self.assertTrue(self.walkthrough.is_last_step)
        self.assertIsNone(self.walkthrough.focus_id)
        self.walkthrough.previous_step()
        self.walkthrough.previous_step()
        self.assertEqual(self.walkthrough.step_number, 1)
        self.walkthrough.next_step()
        self.walkthrough.next_step()
        self.assertFalse(self.walkthrough.is_showing)
        self.assertIsNone(self.walkthrough.focus_id)

    def test_no_steps_never_unlocks(self):
        empty = Walkthrough(())
        empty.record_failed_test(saw_final_hint=True)
        self.assertFalse(empty.open())


class TestContentVariants(unittest.TestCase):
    def test_filter_variant_keeps_or_overrides_the_canonical_rule(self):
        ssr_item = next(item for item in CH00_FILTER_VARIANT.items if item["rarity"] == RARITY_SSR)
        self.assertIsInstance(CH00_FILTER_VARIANT, FilterVariant)
        self.assertEqual(CH00_FILTER_VARIANT.expected_action(ssr_item), ssr_item["expected_action"])
        sell_all = FilterVariant(
            definition=CH00_FILTER_VARIANT.definition,
            items=CH00_FILTER_VARIANT.items,
            starter_rules=CH00_FILTER_VARIANT.starter_rules,
            feedback_messages=CH00_FILTER_VARIANT.feedback_messages,
            pretest_message=CH00_FILTER_VARIANT.pretest_message,
            expected_by_rarity={item["rarity"]: ACTION_SELL for item in CH00_FILTER_VARIANT.items},
        )
        self.assertEqual(sell_all.expected_action(ssr_item), ACTION_SELL)

    def test_loop_variant_maps_each_error_to_its_slot(self):
        self.assertIsInstance(LOOP_SUM_VARIANT, LoopVariant)
        self.assertEqual(LOOP_SUM_VARIANT.error_slot[ERR_ACCUMULATOR_RESET], SLOT_TOTAL_INIT)
        self.assertEqual(set(LOOP_SUM_VARIANT.error_slot), set(LOOP_SUM_VARIANT.wrong_value_errors.values()))


if __name__ == "__main__":
    unittest.main()
