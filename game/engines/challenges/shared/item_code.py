"""Code tokens shared by the Chapter 0 code challenges (loop sum and fix functions).

Both challenges show real Python over the canonical `items` table and simulate it
with dispatch tables (never `exec`/`eval`). Conditions and the shared diagnostic
codes live here so both engines mean exactly the same thing by them.
"""

from collections.abc import Callable, Sequence
from typing import Any

from engines.data.datasets import KEY_ITEM_ID, KEY_RARITY, RARITY_C, RARITY_SR, RARITY_SSR

INDENT = "    "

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
ERR_SUMS_SOLD_ITEMS = "SUMS_SOLD_ITEMS"
ERR_SUMS_NON_SR_ITEMS = "SUMS_NON_SR_ITEMS"


def code_line(depth: int, code: str) -> str:
    """`code` indented `depth` levels (4 spaces each), the way the Notebook shows it."""
    return INDENT * depth + code


def if_line(depth: int, condition: str) -> str:
    """`if <condition>:` indented `depth` levels."""
    return code_line(depth, f"if {condition}:")


def matches(condition: str, item: dict[str, Any]) -> bool:
    """True when `item` passes the displayed condition token (unknown tokens never match)."""
    predicate = CONDITION_PREDICATES.get(condition)
    return bool(predicate and predicate(item))


def items_by_ids(items: Sequence[dict[str, Any]], item_ids: tuple[int, ...]) -> list[dict[str, Any]]:
    """Subset of `items` in the order of `item_ids` (unknown ids are skipped)."""
    by_id = {item[KEY_ITEM_ID]: item for item in items}
    return [by_id[item_id] for item_id in item_ids if item_id in by_id]
