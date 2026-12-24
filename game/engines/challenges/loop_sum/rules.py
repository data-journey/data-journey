"""Vocabulary of the loop challenge: slots, options, error codes, code lines and the simulator."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from engines.challenges.shared.item_code import (
    COND_NOT_SSR,
    COND_RARITY_C,
    COND_RARITY_SSR,
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_KEPT_ITEMS,
    ERR_SUMS_SSR,
    POSITION_AFTER_LOOP,
    POSITION_BEFORE_LOOP,
    POSITION_INSIDE_LOOP,
    code_line,
    matches,
)
from engines.core.contracts import STATUS_FAIL, STATUS_PASS, STATUS_SKIPPED, ResultRow
from engines.core.mentors import (
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_PANIC,
    EXPR_SHOCK,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.datasets import KEY_SELL_GOLD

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

# (slot, wrong value) -> error code, in priority order (the first wrong slot found is the reaction).
# Every option except the correct one needs an entry (`tests/test_ch00_trio_engines.py` checks it).
WRONG_VALUE_ERRORS: dict[tuple[str, str], str] = {
    (SLOT_RETURN, POSITION_INSIDE_LOOP): ERR_RETURN_INSIDE_LOOP,
    (SLOT_CONDITION, COND_RARITY_SSR): ERR_SUMS_SSR,
    (SLOT_CONDITION, COND_NOT_SSR): ERR_SUMS_KEPT_ITEMS,
    (SLOT_TOTAL_INIT, POSITION_INSIDE_LOOP): ERR_ACCUMULATOR_RESET,
    (SLOT_OPERATION, OP_ASSIGN_GOLD): ERR_TOTAL_OVERWRITTEN,
    (SLOT_OPERATION, OP_ADD_ONE): ERR_COUNTS_INSTEAD_OF_SUM,
}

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


@dataclass(frozen=True)
class TraceStep:
    """One iteration of the drafted loop: did the item enter the `if`, and `total` after it.

    `matched` is None when the iteration never ran (a `return` inside the loop stopped it).
    """

    matched: bool | None
    total: int | None


SKIPPED_STEP = TraceStep(matched=None, total=None)


@dataclass(frozen=True, kw_only=True)
class LoopRow(ResultRow):
    """One item of the trace table: the drafted loop vs the correct one."""

    item_name: str
    rarity: str
    matched: bool | None
    entered_if: str
    actual_total: int | None
    expected_total: int


@dataclass(frozen=True)
class LoopCodeLine:
    """One line of the code view; a ghost line marks where S1/S4 could move to (no code)."""

    line_no: int
    code: str
    slot_id: str | None
    is_ghost: bool


@dataclass(frozen=True)
class SlotDisplay:
    """Value shown on a slot button: localized words for positions, code for the rest."""

    text: str
    is_code: bool


@dataclass(frozen=True)
class TotalSummary:
    """Returned total vs expected: the verdict line under the trace."""

    actual: int | None
    expected: int
    status: str


FUNCTION_SIGNATURE = "sell_total(items)"
CODE_FOR = code_line(1, "for item in items:")
CODE_INIT = "total = 0"
CODE_RETURN = "return total"


def simulate_sell_total(draft: dict[str, str], items: Sequence[dict[str, Any]]) -> tuple[list[TraceStep], int]:
    """Run the drafted `sell_total` over `items` and return (per-item trace, returned total).

    With `total = 0` inside the loop it resets at the start of every iteration; with
    `return total` inside the loop the function stops after the first item.
    """
    operation = OPERATIONS[draft[SLOT_OPERATION]]
    resets_each_item = draft[SLOT_TOTAL_INIT] == POSITION_INSIDE_LOOP
    returns_early = draft[SLOT_RETURN] == POSITION_INSIDE_LOOP
    total = 0
    trace: list[TraceStep] = []
    for item in items:
        if trace and returns_early:
            trace.append(SKIPPED_STEP)
            continue
        if resets_each_item:
            total = 0
        matched = matches(draft[SLOT_CONDITION], item)
        if matched:
            total = operation(total, item)
        trace.append(TraceStep(matched=matched, total=total))
    if returns_early and trace:
        return trace, trace[0].total
    return trace, total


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
