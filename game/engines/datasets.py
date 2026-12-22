"""Canonical datasets and domain constants for Starlight Chronicles (PixelNeko Studios).

Matches `openspec/specs/in-game-tech-engines/spec.md` and `beat-sheet.md`.
All table/column identifiers and action tokens stay in plain English across all
UI languages (PT-BR, EN, JA).
"""

from typing import Any, Dict, List

TABLE_ITEMS = "items"

RARITY_C = "C"
RARITY_R = "R"
RARITY_SR = "SR"
RARITY_SSR = "SSR"

ACTION_LOCK_SSR = "LOCK_SSR"
ACTION_KEEP = "KEEP"
ACTION_SELL = "SELL"

CH00_BACKPACK_ITEMS: List[Dict[str, Any]] = [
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
