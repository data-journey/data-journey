"""Invariantes do dataset canônico `items` do Capítulo 0 (Starlight Chronicles)."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.data.datasets import (
    ACTION_KEEP,
    ACTION_LOCK_SSR,
    ACTION_SELL,
    CH00_BACKPACK_ITEMS,
    RARITY_C,
    RARITY_R,
    RARITY_SR,
    RARITY_SSR,
)

VALID_RARITIES = {RARITY_C, RARITY_R, RARITY_SR, RARITY_SSR}
EXPECTED_ACTION_BY_RARITY = {
    RARITY_C: ACTION_SELL,
    RARITY_R: ACTION_KEEP,
    RARITY_SR: ACTION_KEEP,
    RARITY_SSR: ACTION_LOCK_SSR,
}
REQUIRED_COLUMNS = {"item_id", "item_name", "rarity", "sell_gold", "expected_action"}


class TestCh00BackpackDataset(unittest.TestCase):
    def test_every_row_has_the_canonical_columns(self):
        for row in CH00_BACKPACK_ITEMS:
            self.assertEqual(set(row), REQUIRED_COLUMNS, row)

    def test_item_ids_are_unique(self):
        ids = [row["item_id"] for row in CH00_BACKPACK_ITEMS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_rarities_are_valid_and_all_present(self):
        rarities = {row["rarity"] for row in CH00_BACKPACK_ITEMS}
        self.assertEqual(rarities, VALID_RARITIES)

    def test_expected_action_follows_the_rarity_rule(self):
        for row in CH00_BACKPACK_ITEMS:
            self.assertEqual(row["expected_action"], EXPECTED_ACTION_BY_RARITY[row["rarity"]], row)

    def test_identifiers_stay_in_plain_english(self):
        for row in CH00_BACKPACK_ITEMS:
            self.assertTrue(row["item_name"].isascii(), row)
            self.assertGreater(row["sell_gold"], 0, row)


if __name__ == "__main__":
    unittest.main()
