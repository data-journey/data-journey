"""Vocabulary of the fix challenge: lines, options, test cases, error codes and runners."""

from typing import Any

from engines.challenges.shared.item_code import (
    COND_NOT_SSR,
    COND_RARITY_C,
    COND_RARITY_SR,
    COND_RARITY_SSR,
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_KEPT_ITEMS,
    ERR_SUMS_SSR,
    KEY_SELL_GOLD,
    POSITION_AFTER_LOOP,
    POSITION_INSIDE_LOOP,
    matches,
)
from engines.core.contracts import (
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
)
from engines.core.mentors import (
    EXPR_EXCITED,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_PANIC,
    EXPR_SHOCK,
    EXPR_SMUG,
    FEEDBACK_PASS_B,
    FEEDBACK_PASS_HIGH,
    MENTOR_LIA,
    MENTOR_YARA,
)

HINT_TIER_SHOWS_BUG_LINES = 2
NONE_TEXT = "None"
PENDING_TEXT = "—"

FUNC_COUNT_SSR = "count_ssr"
FUNC_SELL_TOTAL = "sell_total"

LINE_COUNT_CONDITION = "LINE_COUNT_CONDITION"
LINE_COUNT_STEP = "LINE_COUNT_STEP"
LINE_SELL_CONDITION = "LINE_SELL_CONDITION"
LINE_SELL_RETURN = "LINE_SELL_RETURN"
LINE_ORDER: tuple[str, ...] = (LINE_COUNT_CONDITION, LINE_COUNT_STEP, LINE_SELL_CONDITION, LINE_SELL_RETURN)

STEP_ADD_ONE = "ADD_ONE"
STEP_ADD_GOLD = "ADD_GOLD"

INDENT = "    "

# line_id -> options in display order (index 0 = original). Each option: (shown code, semantic token).
LINE_OPTIONS: dict[str, tuple[tuple[str, str], ...]] = {
    LINE_COUNT_CONDITION: (
        (INDENT * 2 + "if " + COND_RARITY_SR + ":", COND_RARITY_SR),
        (INDENT * 2 + "if " + COND_RARITY_SSR + ":", COND_RARITY_SSR),
        (INDENT * 2 + "if " + COND_NOT_SSR + ":", COND_NOT_SSR),
    ),
    LINE_COUNT_STEP: (
        (INDENT * 3 + "count += 1", STEP_ADD_ONE),
        (INDENT * 3 + 'count += item["sell_gold"]', STEP_ADD_GOLD),
    ),
    LINE_SELL_CONDITION: (
        (INDENT * 2 + "if " + COND_RARITY_C + ":", COND_RARITY_C),
        (INDENT * 2 + "if " + COND_RARITY_SSR + ":", COND_RARITY_SSR),
        (INDENT * 2 + "if " + COND_NOT_SSR + ":", COND_NOT_SSR),
    ),
    LINE_SELL_RETURN: (
        (INDENT * 2 + "return total", POSITION_INSIDE_LOOP),
        (INDENT + "return total", POSITION_AFTER_LOOP),
    ),
}
ORIGINAL_OPTION = 0
STARTER_CHOICES: dict[str, int] = dict.fromkeys(LINE_ORDER, ORIGINAL_OPTION)
CORRECT_CHOICES: dict[str, int] = {
    LINE_COUNT_CONDITION: 1,
    LINE_COUNT_STEP: 0,
    LINE_SELL_CONDITION: 0,
    LINE_SELL_RETURN: 1,
}
BUG_LINES: tuple[str, ...] = tuple(
    line_id for line_id in LINE_ORDER if CORRECT_CHOICES[line_id] != STARTER_CHOICES[line_id]
)

OPTION_LABELS: dict[tuple[str, int], dict[str, str]] = {
    (LINE_SELL_RETURN, 0): {LANG_PT_BR: "dentro do for", LANG_EN: "inside the for", LANG_JA: "for の中"},
    (LINE_SELL_RETURN, 1): {LANG_PT_BR: "depois do for", LANG_EN: "after the for", LANG_JA: "for のあと"},
}

# Function code layout: (line_id or None for fixed lines, fixed code).
FUNCTION_LAYOUT: dict[str, tuple[tuple[str | None, str], ...]] = {
    FUNC_COUNT_SSR: (
        (None, "def count_ssr(items):"),
        (None, INDENT + "count = 0"),
        (None, INDENT + "for item in items:"),
        (LINE_COUNT_CONDITION, ""),
        (LINE_COUNT_STEP, ""),
        (None, INDENT + "return count"),
    ),
    FUNC_SELL_TOTAL: (
        (None, "def sell_total(items):"),
        (None, INDENT + "total = 0"),
        (None, INDENT + "for item in items:"),
        (LINE_SELL_CONDITION, ""),
        (None, INDENT * 3 + 'total += item["sell_gold"]'),
        (LINE_SELL_RETURN, ""),
    ),
}
FUNCTION_ORDER: tuple[str, ...] = (FUNC_COUNT_SSR, FUNC_SELL_TOTAL)
FUNCTION_SIGNATURES: dict[str, str] = {FUNC_COUNT_SSR: "count_ssr(items)", FUNC_SELL_TOTAL: "sell_total(items)"}

CASE_FULL_BACKPACK = "CASE_FULL_BACKPACK"
CASE_NO_SSR = "CASE_NO_SSR"
CASE_RARE_ONLY = "CASE_RARE_ONLY"
CASE_EMPTY = "CASE_EMPTY"
FULL_BACKPACK_IDS: tuple[int, ...] = (101, 102, 201, 301, 401)

TEST_CASES: tuple[tuple[str, str, tuple[int, ...]], ...] = (
    (FUNC_COUNT_SSR, CASE_FULL_BACKPACK, FULL_BACKPACK_IDS),
    (FUNC_COUNT_SSR, CASE_NO_SSR, (101, 102, 201, 301)),
    (FUNC_COUNT_SSR, CASE_EMPTY, ()),
    (FUNC_SELL_TOTAL, CASE_FULL_BACKPACK, FULL_BACKPACK_IDS),
    (FUNC_SELL_TOTAL, CASE_RARE_ONLY, (201, 301, 401)),
    (FUNC_SELL_TOTAL, CASE_EMPTY, ()),
)
CASE_LABELS: dict[str, dict[str, str]] = {
    CASE_FULL_BACKPACK: {LANG_PT_BR: "mochila toda", LANG_EN: "full backpack", LANG_JA: "バッグ全部"},
    CASE_NO_SSR: {LANG_PT_BR: "mochila sem SSR", LANG_EN: "backpack without SSR", LANG_JA: "SSRなしのバッグ"},
    CASE_RARE_ONLY: {LANG_PT_BR: "só itens raros", LANG_EN: "rare items only", LANG_JA: "レアアイテムだけ"},
    CASE_EMPTY: {LANG_PT_BR: "mochila vazia", LANG_EN: "empty backpack", LANG_JA: "空のバッグ"},
}

ROW_FUNCTION = "function_name"
ROW_CASE = "case_id"
ROW_INPUT_IDS = "input_item_ids"
ROW_EXPECTED = "expected"
ROW_ACTUAL = "actual"
ROW_STATUS = "status"

ERR_INVALID_CHOICES = "INVALID_CHOICES"
ERR_WRONG_RARITY_SR = "WRONG_RARITY_SR"
ERR_COUNTS_NON_SSR = "COUNTS_NON_SSR"
ERR_COUNT_ADDS_GOLD = "COUNT_ADDS_GOLD"

# (line_id, wrong option index) -> error code. Priority = LINE_ORDER (reading order, top to bottom).
WRONG_OPTION_ERRORS: dict[tuple[str, int], str] = {
    (LINE_COUNT_CONDITION, 0): ERR_WRONG_RARITY_SR,
    (LINE_COUNT_CONDITION, 2): ERR_COUNTS_NON_SSR,
    (LINE_COUNT_STEP, 1): ERR_COUNT_ADDS_GOLD,
    (LINE_SELL_CONDITION, 1): ERR_SUMS_SSR,
    (LINE_SELL_CONDITION, 2): ERR_SUMS_KEPT_ITEMS,
    (LINE_SELL_RETURN, 0): ERR_RETURN_INSIDE_LOOP,
}

ERROR_MENTOR_DISPATCH: dict[str, tuple[str, str]] = {
    ERR_INVALID_CHOICES: (MENTOR_LIA, EXPR_PANIC),
    ERR_WRONG_RARITY_SR: (MENTOR_YARA, EXPR_SMUG),
    ERR_COUNTS_NON_SSR: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_COUNT_ADDS_GOLD: (MENTOR_LIA, EXPR_PANIC),
    ERR_SUMS_SSR: (MENTOR_YARA, EXPR_SHOCK),
    ERR_SUMS_KEPT_ITEMS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_RETURN_INSIDE_LOOP: (MENTOR_LIA, EXPR_PANIC),
    FEEDBACK_PASS_HIGH: (MENTOR_LIA, EXPR_EXCITED),
    FEEDBACK_PASS_B: (MENTOR_LIA, EXPR_GRIN),
}


def option_token(choices: dict[str, int], line_id: str) -> str:
    """Semantic token of the option chosen for `line_id`."""
    return LINE_OPTIONS[line_id][choices[line_id]][1]


def run_count_ssr(choices: dict[str, int], items: list[dict[str, Any]]) -> int:
    """Simulate the drafted `count_ssr` over `items`."""
    condition = option_token(choices, LINE_COUNT_CONDITION)
    adds_gold = option_token(choices, LINE_COUNT_STEP) == STEP_ADD_GOLD
    count = 0
    for item in items:
        if matches(condition, item):
            count += item[KEY_SELL_GOLD] if adds_gold else 1
    return count


def run_sell_total(choices: dict[str, int], items: list[dict[str, Any]]) -> int | None:
    """Simulate the drafted `sell_total`; `return` inside the loop returns after item 1 (None when empty)."""
    condition = option_token(choices, LINE_SELL_CONDITION)
    returns_inside = option_token(choices, LINE_SELL_RETURN) == POSITION_INSIDE_LOOP
    total = 0
    for item in items:
        if matches(condition, item):
            total += item[KEY_SELL_GOLD]
        if returns_inside:
            return total
    return None if returns_inside else total


FUNCTION_RUNNERS = {FUNC_COUNT_SSR: run_count_ssr, FUNC_SELL_TOTAL: run_sell_total}


def is_valid_choices(choices: Any) -> bool:
    """True when every editable line has an existing option index."""
    if not isinstance(choices, dict):
        return False
    return all(
        isinstance(choices.get(line_id), int) and 0 <= choices[line_id] < len(LINE_OPTIONS[line_id])
        for line_id in LINE_ORDER
    )


def format_value(value: int | None) -> str:
    """Show a returned value the way Python prints it (None stays `None`)."""
    return NONE_TEXT if value is None else str(value)
