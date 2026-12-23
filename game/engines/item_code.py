"""Code tokens shared by the Chapter 0 code challenges (loop sum and fix functions).

Both challenges show real Python over the canonical `items` table and simulate it
with dispatch tables (never `exec`/`eval`). Conditions and the shared diagnostic
codes live here so both engines mean exactly the same thing by them.
"""

from collections.abc import Callable
from typing import Any

from engines.datasets import RARITY_C, RARITY_SR, RARITY_SSR

KEY_RARITY = "rarity"
KEY_SELL_GOLD = "sell_gold"
KEY_ITEM_ID = "item_id"
KEY_ITEM_NAME = "item_name"

COND_RARITY_C = 'item["rarity"] == "C"'
COND_RARITY_SSR = 'item["rarity"] == "SSR"'
COND_RARITY_SR = 'item["rarity"] == "SR"'
COND_NOT_SSR = 'item["rarity"] != "SSR"'

CONDITION_PREDICATES: dict[str, Callable[[dict[str, Any]], bool]] = {
    COND_RARITY_C: lambda item: item[KEY_RARITY] == RARITY_C,
    COND_RARITY_SSR: lambda item: item[KEY_RARITY] == RARITY_SSR,
    COND_RARITY_SR: lambda item: item[KEY_RARITY] == RARITY_SR,
    COND_NOT_SSR: lambda item: item[KEY_RARITY] != RARITY_SSR,
}

# Placement of a statement relative to the `for` loop.
POSITION_BEFORE_LOOP = "BEFORE_LOOP"
POSITION_INSIDE_LOOP = "INSIDE_LOOP"
POSITION_AFTER_LOOP = "AFTER_LOOP"

# Diagnostic codes with the same meaning in both challenges (each challenge has its own line).
ERR_SUMS_SSR = "SUMS_SSR"
ERR_SUMS_KEPT_ITEMS = "SUMS_KEPT_ITEMS"
ERR_RETURN_INSIDE_LOOP = "RETURN_INSIDE_LOOP"

MENTOR_YARA = "yara"
MENTOR_LIA = "lia"

EXPR_BLUSH = "blush"
EXPR_EXCITED = "excited"
EXPR_EXPLAINING = "explaining"
EXPR_GRIN = "grin"
EXPR_HAPPY = "happy"
EXPR_PANIC = "panic"
EXPR_SHOCK = "shock"
EXPR_SMUG = "smug"

FEEDBACK_PASS_HIGH = "PASS_HIGH"
FEEDBACK_PASS_B = "PASS_B"

# Same hint deliverers as challenge 1: concept (Lia), scaffold (Yara), cheat sheet (Lia).
HINT_MENTOR_DISPATCH: dict[int, tuple[str, str]] = {
    1: (MENTOR_LIA, EXPR_EXPLAINING),
    2: (MENTOR_YARA, EXPR_EXPLAINING),
    3: (MENTOR_LIA, EXPR_GRIN),
}


def matches(condition: str, item: dict[str, Any]) -> bool:
    """True when `item` passes the displayed condition token (unknown tokens never match)."""
    predicate = CONDITION_PREDICATES.get(condition)
    return bool(predicate and predicate(item))


def items_by_ids(items: list[dict[str, Any]], item_ids: tuple[int, ...]) -> list[dict[str, Any]]:
    """Subset of `items` in the order of `item_ids` (unknown ids are skipped)."""
    by_id = {item[KEY_ITEM_ID]: item for item in items}
    return [by_id[item_id] for item_id in item_ids if item_id in by_id]
