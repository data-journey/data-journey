"""Canonical datasets and domain constants for Starlight Chronicles (PixelNeko Studios).

Matches `openspec/specs/in-game-tech-engines/spec.md` and `beat-sheet.md`.
All table/column identifiers and action tokens stay in plain English across all
UI languages (PT-BR, EN, JA).
"""

from typing import Any

TABLE_ITEMS = "items"

RARITY_C = "C"
RARITY_R = "R"
RARITY_SR = "SR"
RARITY_SSR = "SSR"

ACTION_LOCK_SSR = "LOCK_SSR"
ACTION_KEEP = "KEEP"
ACTION_SELL = "SELL"

CH00_BACKPACK_ITEMS: list[dict[str, Any]] = [
    {
        "item_id": 101,
        "item_name": "Broken Wooden Stick",
        "rarity": RARITY_C,
        "sell_gold": 10,
        "expected_action": ACTION_SELL,
    },
    {
        "item_id": 102,
        "item_name": "Slime Jelly",
        "rarity": RARITY_C,
        "sell_gold": 25,
        "expected_action": ACTION_SELL,
    },
    {
        "item_id": 201,
        "item_name": "Silver Knight Shield",
        "rarity": RARITY_R,
        "sell_gold": 250,
        "expected_action": ACTION_KEEP,
    },
    {
        "item_id": 301,
        "item_name": "Moonlight Bow",
        "rarity": RARITY_SR,
        "sell_gold": 900,
        "expected_action": ACTION_KEEP,
    },
    {
        "item_id": 401,
        "item_name": "Astral Dragon Blade",
        "rarity": RARITY_SSR,
        "sell_gold": 5000,
        "expected_action": ACTION_LOCK_SSR,
    },
]

# Extra row of the same canonical `items` table (used by the training extras of the event).
ITEM_STARLIT_HAIRPIN: dict[str, Any] = {
    "item_id": 302,
    "item_name": "Starlit Hairpin",
    "rarity": RARITY_SR,
    "sell_gold": 700,
    "expected_action": ACTION_KEEP,
}

# Event backpack: the Ch. 0 backpack plus a second SR, so "only the SR" sums more than one item.
CH00_EVENT_BACKPACK_ITEMS: list[dict[str, Any]] = [
    *CH00_BACKPACK_ITEMS[:4],
    ITEM_STARLIT_HAIRPIN,
    *CH00_BACKPACK_ITEMS[4:],
]
