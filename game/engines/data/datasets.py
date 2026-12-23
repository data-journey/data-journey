"""Canonical datasets and domain constants for Starlight Chronicles (PixelNeko Studios).

Matches `openspec/specs/in-game-tech-engines/spec.md` and `beat-sheet.md`.
All table/column identifiers and action tokens stay in plain English across all
UI languages (PT-BR, EN, JA).
"""

from typing import Any

TABLE_ITEMS = "items"

# Columns of the `items` table.
KEY_ITEM_ID = "item_id"
KEY_ITEM_NAME = "item_name"
KEY_RARITY = "rarity"
KEY_SELL_GOLD = "sell_gold"
KEY_EXPECTED_ACTION = "expected_action"

RARITY_C = "C"
RARITY_R = "R"
RARITY_SR = "SR"
RARITY_SSR = "SSR"

ACTION_LOCK_SSR = "LOCK_SSR"
ACTION_KEEP = "KEEP"
ACTION_SELL = "SELL"

CH00_BACKPACK_ITEMS: list[dict[str, Any]] = [
    {
        KEY_ITEM_ID: 101,
        KEY_ITEM_NAME: "Broken Wooden Stick",
        KEY_RARITY: RARITY_C,
        KEY_SELL_GOLD: 10,
        KEY_EXPECTED_ACTION: ACTION_SELL,
    },
    {
        KEY_ITEM_ID: 102,
        KEY_ITEM_NAME: "Slime Jelly",
        KEY_RARITY: RARITY_C,
        KEY_SELL_GOLD: 25,
        KEY_EXPECTED_ACTION: ACTION_SELL,
    },
    {
        KEY_ITEM_ID: 201,
        KEY_ITEM_NAME: "Silver Knight Shield",
        KEY_RARITY: RARITY_R,
        KEY_SELL_GOLD: 250,
        KEY_EXPECTED_ACTION: ACTION_KEEP,
    },
    {
        KEY_ITEM_ID: 301,
        KEY_ITEM_NAME: "Moonlight Bow",
        KEY_RARITY: RARITY_SR,
        KEY_SELL_GOLD: 900,
        KEY_EXPECTED_ACTION: ACTION_KEEP,
    },
    {
        KEY_ITEM_ID: 401,
        KEY_ITEM_NAME: "Astral Dragon Blade",
        KEY_RARITY: RARITY_SSR,
        KEY_SELL_GOLD: 5000,
        KEY_EXPECTED_ACTION: ACTION_LOCK_SSR,
    },
]

# Extra row of the same canonical `items` table (used by the training extras of the event).
ITEM_STARLIT_HAIRPIN: dict[str, Any] = {
    KEY_ITEM_ID: 302,
    KEY_ITEM_NAME: "Starlit Hairpin",
    KEY_RARITY: RARITY_SR,
    KEY_SELL_GOLD: 700,
    KEY_EXPECTED_ACTION: ACTION_KEEP,
}

# Event backpack: the Ch. 0 backpack plus a second SR right before the SSR,
# so "only the SR" sums more than one item.
CH00_EVENT_BACKPACK_ITEMS: list[dict[str, Any]] = [
    *(item for item in CH00_BACKPACK_ITEMS if item[KEY_RARITY] != RARITY_SSR),
    ITEM_STARLIT_HAIRPIN,
    *(item for item in CH00_BACKPACK_ITEMS if item[KEY_RARITY] == RARITY_SSR),
]
