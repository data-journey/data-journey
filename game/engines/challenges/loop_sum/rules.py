"""Vocabulary of the loop challenge: slots, options, error codes, code lines and the simulator."""

from collections.abc import Callable, Sequence
from typing import Any

from engines.challenges.shared.item_code import (
    COND_NOT_SSR,
    COND_RARITY_C,
    COND_RARITY_SSR,
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_KEPT_ITEMS,
    ERR_SUMS_SSR,
    KEY_SELL_GOLD,
    POSITION_AFTER_LOOP,
    POSITION_BEFORE_LOOP,
    POSITION_INSIDE_LOOP,
    matches,
)
from engines.core.contracts import (
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_SKIPPED,
)
from engines.core.mentors import (
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_PANIC,
    EXPR_SHOCK,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)

SLOT_TOTAL_INIT = "init_position"
SLOT_CONDITION = "condition"
SLOT_OPERATION = "operation"
SLOT_RETURN = "return_position"
SLOT_IDS: tuple[str, ...] = (SLOT_TOTAL_INIT, SLOT_CONDITION, SLOT_OPERATION, SLOT_RETURN)
SLOT_TAGS: dict[str, str] = {
    SLOT_TOTAL_INIT: "S1",
    SLOT_CONDITION: "S2",
    SLOT_OPERATION: "S3",
    SLOT_RETURN: "S4",
}

OP_ADD_GOLD = 'total += item["sell_gold"]'
OP_ADD_ONE = "total += 1"
OP_ASSIGN_GOLD = 'total = item["sell_gold"]'

SLOT_OPTIONS: dict[str, tuple[str, ...]] = {
    SLOT_TOTAL_INIT: (POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP),
    SLOT_CONDITION: (COND_RARITY_C, COND_RARITY_SSR, COND_NOT_SSR),
    SLOT_OPERATION: (OP_ADD_GOLD, OP_ADD_ONE, OP_ASSIGN_GOLD),
    SLOT_RETURN: (POSITION_AFTER_LOOP, POSITION_INSIDE_LOOP),
}
POSITION_SLOTS: tuple[str, ...] = (SLOT_TOTAL_INIT, SLOT_RETURN)

CORRECT_DRAFT: dict[str, str] = {
    SLOT_TOTAL_INIT: POSITION_BEFORE_LOOP,
    SLOT_CONDITION: COND_RARITY_C,
    SLOT_OPERATION: OP_ADD_GOLD,
    SLOT_RETURN: POSITION_AFTER_LOOP,
}
STARTER_DRAFT: dict[str, str] = {
    SLOT_TOTAL_INIT: POSITION_INSIDE_LOOP,
    SLOT_CONDITION: COND_NOT_SSR,
    SLOT_OPERATION: OP_ADD_GOLD,
    SLOT_RETURN: POSITION_AFTER_LOOP,
}

OPERATIONS: dict[str, Callable[[int, dict[str, Any]], int]] = {
    OP_ADD_GOLD: lambda total, item: total + item[KEY_SELL_GOLD],
    OP_ADD_ONE: lambda total, _item: total + 1,
    OP_ASSIGN_GOLD: lambda _total, item: item[KEY_SELL_GOLD],
}

ERR_INVALID_DRAFT = "INVALID_DRAFT"
ERR_ACCUMULATOR_RESET = "ACCUMULATOR_RESET"
ERR_TOTAL_OVERWRITTEN = "TOTAL_OVERWRITTEN"
ERR_COUNTS_INSTEAD_OF_SUM = "COUNTS_INSTEAD_OF_SUM"

# (slot, wrong value) -> error code; priority order below.
WRONG_VALUE_ERRORS: dict[tuple[str, str], str] = {
    (SLOT_RETURN, POSITION_INSIDE_LOOP): ERR_RETURN_INSIDE_LOOP,
    (SLOT_CONDITION, COND_RARITY_SSR): ERR_SUMS_SSR,
    (SLOT_CONDITION, COND_NOT_SSR): ERR_SUMS_KEPT_ITEMS,
    (SLOT_TOTAL_INIT, POSITION_INSIDE_LOOP): ERR_ACCUMULATOR_RESET,
    (SLOT_OPERATION, OP_ASSIGN_GOLD): ERR_TOTAL_OVERWRITTEN,
    (SLOT_OPERATION, OP_ADD_ONE): ERR_COUNTS_INSTEAD_OF_SUM,
}
ERROR_PRIORITY: tuple[str, ...] = (
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_SSR,
    ERR_SUMS_KEPT_ITEMS,
    ERR_ACCUMULATOR_RESET,
    ERR_TOTAL_OVERWRITTEN,
    ERR_COUNTS_INSTEAD_OF_SUM,
)
ERROR_SLOT: dict[str, str] = {code: slot for (slot, _value), code in WRONG_VALUE_ERRORS.items()}

ERROR_MENTOR_DISPATCH: dict[str, tuple[str, str]] = {
    ERR_INVALID_DRAFT: (MENTOR_LIA, EXPR_PANIC),
    ERR_RETURN_INSIDE_LOOP: (MENTOR_YARA, EXPR_SMUG),
    ERR_SUMS_SSR: (MENTOR_YARA, EXPR_SHOCK),
    ERR_SUMS_KEPT_ITEMS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ACCUMULATOR_RESET: (MENTOR_LIA, EXPR_PANIC),
    ERR_TOTAL_OVERWRITTEN: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_COUNTS_INSTEAD_OF_SUM: (MENTOR_LIA, EXPR_GRIN),
}

ENTERED_YES = "yes"
ENTERED_NO = "no"
ENTERED_SKIPPED = "skipped"

ROW_ITEM_NAME = "item_name"
ROW_RARITY = "rarity"
ROW_MATCHED = "matched"
ROW_ENTERED = "entered_if"
ROW_ACTUAL_TOTAL = "actual_total"
ROW_EXPECTED_MATCHED = "expected_matched"
ROW_EXPECTED_TOTAL = "expected_total"
ROW_STATUS = "status"
ROW_IS_SUMMARY = "is_summary"

ENTERED_LABELS: dict[str, dict[str, str]] = {
    ENTERED_YES: {LANG_PT_BR: "sim", LANG_EN: "yes", LANG_JA: "はい"},
    ENTERED_NO: {LANG_PT_BR: "não", LANG_EN: "no", LANG_JA: "いいえ"},
    ENTERED_SKIPPED: {LANG_PT_BR: "não rodou", LANG_EN: "skipped", LANG_JA: "未実行"},
}
SLOT_LABELS: dict[str, dict[str, str]] = {
    SLOT_TOTAL_INIT: {LANG_PT_BR: "Onde zera o total", LANG_EN: "Where total starts", LANG_JA: "total の初期化"},
    SLOT_CONDITION: {LANG_PT_BR: "Condição do if", LANG_EN: "The if condition", LANG_JA: "if の条件"},
    SLOT_OPERATION: {LANG_PT_BR: "Conta no total", LANG_EN: "Total operation", LANG_JA: "total の計算"},
    SLOT_RETURN: {LANG_PT_BR: "Onde devolve", LANG_EN: "Where it returns", LANG_JA: "return の位置"},
}
POSITION_LABELS: dict[str, dict[str, str]] = {
    POSITION_BEFORE_LOOP: {LANG_PT_BR: "antes do for", LANG_EN: "before the for", LANG_JA: "for の前"},
    POSITION_INSIDE_LOOP: {LANG_PT_BR: "dentro do for", LANG_EN: "inside the for", LANG_JA: "for の中"},
    POSITION_AFTER_LOOP: {LANG_PT_BR: "depois do for", LANG_EN: "after the for", LANG_JA: "for のあと"},
}

INDENT = "    "
CODE_DEF = "def sell_total(items):"
CODE_FOR = INDENT + "for item in items:"
CODE_INIT = "total = 0"
CODE_RETURN = "return total"


def simulate_sell_total(draft: dict[str, str], items: Sequence[dict[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    """Run the drafted `sell_total` over `items` and return (per-item trace, returned total).

    With `total = 0` inside the loop it resets at the start of every iteration; with
    `return total` inside the loop the function stops after the first item.
    """
    operation = OPERATIONS[draft[SLOT_OPERATION]]
    resets_each_item = draft[SLOT_TOTAL_INIT] == POSITION_INSIDE_LOOP
    returns_early = draft[SLOT_RETURN] == POSITION_INSIDE_LOOP
    total = 0
    returned = 0
    trace: list[dict[str, Any]] = []
    for item in items:
        if trace and returns_early:
            trace.append({ROW_MATCHED: None, ROW_ACTUAL_TOTAL: None})
            continue
        if resets_each_item:
            total = 0
        matched = matches(draft[SLOT_CONDITION], item)
        if matched:
            total = operation(total, item)
        trace.append({ROW_MATCHED: matched, ROW_ACTUAL_TOTAL: total})
        if returns_early:
            returned = total
    return trace, returned if returns_early and trace else total


def is_valid_draft(draft: Any, slot_options: dict[str, tuple[str, ...]] = SLOT_OPTIONS) -> bool:
    """True when `draft` has a known option in every slot."""
    if not isinstance(draft, dict):
        return False
    return all(draft.get(slot) in slot_options[slot] for slot in SLOT_IDS)


def row_status(matched: bool | None, row_passed: bool) -> str:
    """SKIPPED when the iteration never ran (return inside the loop), else PASS/FAIL."""
    if matched is None:
        return STATUS_SKIPPED
    return STATUS_PASS if row_passed else STATUS_FAIL


def entered_key(matched: bool | None) -> str:
    if matched is None:
        return ENTERED_SKIPPED
    return ENTERED_YES if matched else ENTERED_NO
