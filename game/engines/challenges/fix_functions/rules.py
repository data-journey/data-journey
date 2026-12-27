"""Vocabulary of the fix challenge: lines, options, test cases, error codes and runners.

Every option is identified by its semantic token (never by its position in the picker),
so reordering `LINE_OPTIONS` cannot change what a choice means.
"""

from dataclasses import dataclass
from typing import Any

from engines.challenges.shared.item_code import (
    COND_NOT_SSR,
    COND_RARITY_C,
    COND_RARITY_SR,
    COND_RARITY_SSR,
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_KEPT_ITEMS,
    ERR_SUMS_SSR,
    POSITION_AFTER_LOOP,
    POSITION_INSIDE_LOOP,
    code_line,
    if_line,
    matches,
)
from engines.core.contracts import ResultRow
from engines.core.mentors import (
    EXPR_EXPLAINING,
    EXPR_PANIC,
    EXPR_SHOCK,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.datasets import KEY_SELL_GOLD

HINT_TIER_SHOWS_BUG_LINES = 2
NONE_TEXT = "None"

FUNC_COUNT_SSR = "count_ssr"
FUNC_SELL_TOTAL = "sell_total"

LINE_COUNT_CONDITION = "LINE_COUNT_CONDITION"
LINE_COUNT_STEP = "LINE_COUNT_STEP"
LINE_SELL_CONDITION = "LINE_SELL_CONDITION"
LINE_SELL_RETURN = "LINE_SELL_RETURN"
LINE_ORDER: tuple[str, ...] = (LINE_COUNT_CONDITION, LINE_COUNT_STEP, LINE_SELL_CONDITION, LINE_SELL_RETURN)

STEP_ADD_ONE = "ADD_ONE"
STEP_ADD_GOLD = "ADD_GOLD"

# line_id -> {semantic token: shown code}, in picker order (the original option first).
LINE_OPTIONS: dict[str, dict[str, str]] = {
    LINE_COUNT_CONDITION: {
        COND_RARITY_SR: if_line(2, COND_RARITY_SR),
        COND_RARITY_SSR: if_line(2, COND_RARITY_SSR),
        COND_NOT_SSR: if_line(2, COND_NOT_SSR),
    },
    LINE_COUNT_STEP: {
        STEP_ADD_ONE: code_line(3, "count += 1"),
        STEP_ADD_GOLD: code_line(3, 'count += item["sell_gold"]'),
    },
    LINE_SELL_CONDITION: {
        COND_RARITY_C: if_line(2, COND_RARITY_C),
        COND_RARITY_SSR: if_line(2, COND_RARITY_SSR),
        COND_NOT_SSR: if_line(2, COND_NOT_SSR),
    },
    LINE_SELL_RETURN: {
        POSITION_INSIDE_LOOP: code_line(2, "return total"),
        POSITION_AFTER_LOOP: code_line(1, "return total"),
    },
}
# Lia's original code: 2 bugs (count condition, return position) and 2 correct lines.
STARTER_CHOICES: dict[str, str] = {
    LINE_COUNT_CONDITION: COND_RARITY_SR,
    LINE_COUNT_STEP: STEP_ADD_ONE,
    LINE_SELL_CONDITION: COND_RARITY_C,
    LINE_SELL_RETURN: POSITION_INSIDE_LOOP,
}
CORRECT_CHOICES: dict[str, str] = {
    LINE_COUNT_CONDITION: COND_RARITY_SSR,
    LINE_COUNT_STEP: STEP_ADD_ONE,
    LINE_SELL_CONDITION: COND_RARITY_C,
    LINE_SELL_RETURN: POSITION_AFTER_LOOP,
}
BUG_LINES: tuple[str, ...] = tuple(
    line_id for line_id in LINE_ORDER if CORRECT_CHOICES[line_id] != STARTER_CHOICES[line_id]
)

# Function code layout: (line_id or None for fixed lines, fixed code).
FUNCTION_LAYOUT: dict[str, tuple[tuple[str | None, str], ...]] = {
    FUNC_COUNT_SSR: (
        (None, "def count_ssr(items):"),
        (None, code_line(1, "count = 0")),
        (None, code_line(1, "for item in items:")),
        (LINE_COUNT_CONDITION, ""),
        (LINE_COUNT_STEP, ""),
        (None, code_line(1, "return count")),
    ),
    FUNC_SELL_TOTAL: (
        (None, "def sell_total(items):"),
        (None, code_line(1, "total = 0")),
        (None, code_line(1, "for item in items:")),
        (LINE_SELL_CONDITION, ""),
        (None, code_line(3, 'total += item["sell_gold"]')),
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


@dataclass(frozen=True, kw_only=True)
class CaseRow(ResultRow):
    """One test case: what the drafted function returned vs the correct one."""

    function_id: str
    case_id: str
    input_item_ids: tuple[int, ...]
    expected: int | None
    actual: int | None


# Kept only so saves made before the NekoCode editor still load (they pickled these rows). Nothing builds them.
@dataclass(frozen=True)
class FixCodeLine:
    """Old code line of the fix challenge; replaced by `EditorLine`."""

    line_id: str | None
    line_no: int
    code: str
    is_editable: bool
    is_edited: bool
    is_blank: bool


@dataclass(frozen=True)
class LineOption:
    """Old picker option; replaced by `engines.core.code_editor.LineOption`."""

    token: str
    code: str
    label: str | None
    is_current: bool
    is_original: bool


@dataclass(frozen=True, kw_only=True)
class CaseView(ResultRow):
    """A test case as the right-hand table shows it (localized input name, printed values)."""

    input_text: str
    expected_text: str
    actual_text: str
    actual_is_error: bool


@dataclass(frozen=True)
class FunctionCaseGroup:
    """The cases of one function, with its PASS counter (a dash after an untested edit)."""

    function_id: str
    function_signature: str
    passed: int
    total: int
    passed_text: str
    is_done: bool
    cases: tuple[CaseView, ...]


ERR_INVALID_CHOICES = "INVALID_CHOICES"
ERR_WRONG_RARITY_SR = "WRONG_RARITY_SR"
ERR_COUNTS_NON_SSR = "COUNTS_NON_SSR"
ERR_COUNT_ADDS_GOLD = "COUNT_ADDS_GOLD"

# (line_id, wrong token) -> error code, in priority order (the first wrong line found is the reaction).
# `count_ssr` first, top to bottom. In `sell_total` the early `return` comes before the condition: while the
# function stops at item 1, the results on screen do not show what the condition lets through.
# Every option except the correct one needs an entry (`tests/test_ch00_trio_engines.py` checks it).
WRONG_OPTION_ERRORS: dict[tuple[str, str], str] = {
    (LINE_COUNT_CONDITION, COND_RARITY_SR): ERR_WRONG_RARITY_SR,
    (LINE_COUNT_CONDITION, COND_NOT_SSR): ERR_COUNTS_NON_SSR,
    (LINE_COUNT_STEP, STEP_ADD_GOLD): ERR_COUNT_ADDS_GOLD,
    (LINE_SELL_RETURN, POSITION_INSIDE_LOOP): ERR_RETURN_INSIDE_LOOP,
    (LINE_SELL_CONDITION, COND_RARITY_SSR): ERR_SUMS_SSR,
    (LINE_SELL_CONDITION, COND_NOT_SSR): ERR_SUMS_KEPT_ITEMS,
}

ERROR_MENTOR_DISPATCH: dict[str, tuple[str, str]] = {
    ERR_INVALID_CHOICES: (MENTOR_LIA, EXPR_PANIC),
    ERR_WRONG_RARITY_SR: (MENTOR_YARA, EXPR_SMUG),
    ERR_COUNTS_NON_SSR: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_COUNT_ADDS_GOLD: (MENTOR_LIA, EXPR_PANIC),
    ERR_SUMS_SSR: (MENTOR_YARA, EXPR_SHOCK),
    ERR_SUMS_KEPT_ITEMS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_RETURN_INSIDE_LOOP: (MENTOR_LIA, EXPR_PANIC),
}


def run_count_ssr(choices: dict[str, str], items: list[dict[str, Any]]) -> int:
    """Simulate the drafted `count_ssr` over `items`."""
    condition = choices[LINE_COUNT_CONDITION]
    adds_gold = choices[LINE_COUNT_STEP] == STEP_ADD_GOLD
    count = 0
    for item in items:
        if matches(condition, item):
            count += item[KEY_SELL_GOLD] if adds_gold else 1
    return count


def run_sell_total(choices: dict[str, str], items: list[dict[str, Any]]) -> int | None:
    """Simulate the drafted `sell_total`; `return` inside the loop returns after item 1 (None when empty)."""
    condition = choices[LINE_SELL_CONDITION]
    returns_inside = choices[LINE_SELL_RETURN] == POSITION_INSIDE_LOOP
    total = 0
    for item in items:
        if matches(condition, item):
            total += item[KEY_SELL_GOLD]
        if returns_inside:
            return total
    return None if returns_inside else total


FUNCTION_RUNNERS = {FUNC_COUNT_SSR: run_count_ssr, FUNC_SELL_TOTAL: run_sell_total}


def is_valid_choices(choices: Any) -> bool:
    """True when every editable line holds one of its option tokens."""
    if not isinstance(choices, dict):
        return False
    return all(
        isinstance(choices.get(line_id), str) and choices[line_id] in LINE_OPTIONS[line_id] for line_id in LINE_ORDER
    )


def format_value(value: int | None) -> str:
    """Show a returned value the way Python prints it (None stays `None`)."""
    return NONE_TEXT if value is None else str(value)
