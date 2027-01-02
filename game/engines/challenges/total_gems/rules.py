"""Vocabulary of the total-gems challenge: its line, blocks, test sales and diagnosis."""

import re

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_TOTAL = "line_total"
PRINT_LINE = 'print(f"total = {total}")'
PRINTED_TOTAL = "total = {total}"

CASE_TODAY = "today"
CASE_YESTERDAY = "yesterday"
CASE_ONE_SALE = "one_sale"

# Sales of each store, in thousands of gems. The first pair is the one on the paper in the scene.
SALES: dict[str, tuple[int, int]] = {
    CASE_TODAY: (300, 50),
    CASE_YESTERDAY: (120, 80),
    CASE_ONE_SALE: (75, 1),
}


def _case(case_id: str, store_a: int, store_b: int) -> FileCase:
    """The two stores send their numbers as text."""
    given_lines = (f'store_a = "{store_a}"', f'store_b = "{store_b}"')
    return FileCase(case_id, given_lines, PRINTED_TOTAL.format(total=store_a + store_b))


CASES: tuple[FileCase, ...] = tuple(_case(case_id, *sales) for case_id, sales in SALES.items())
GLUED_TOTALS: list[str] = [PRINTED_TOTAL.format(total=f"{store_a}{store_b}") for store_a, store_b in SALES.values()]

BLOCK_GLUED = "glued"
BLOCK_CONVERTED_LATE = "converted_late"
BLOCK_HALF_CONVERTED = "half_converted"
BLOCK_QUOTED = "quoted"
BLOCK_FIXED = "fixed"
BLOCK_CONVERTED = "converted"

BLOCK_CODE: dict[str, str] = {
    BLOCK_GLUED: "store_a + store_b",
    BLOCK_CONVERTED_LATE: "int(store_a + store_b)",
    BLOCK_HALF_CONVERTED: "int(store_a) + store_b",
    BLOCK_QUOTED: 'int("store_a") + int("store_b")',
    BLOCK_CONVERTED: "int(store_a) + int(store_b)",
    BLOCK_FIXED: "350",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        line_id=LINE_TOTAL,
        prefix="total = ",
        suffix="",
        starter=BLOCK_CODE[BLOCK_GLUED],
        starter_block=BLOCK_GLUED,
        blocks=tuple(BLOCK_CODE),
    ),
)

ERR_GLUED = "GLUED"
ERR_CONVERTED_LATE = "CONVERTED_LATE"
ERR_HALF_CONVERTED = "HALF_CONVERTED"
ERR_NOT_A_NUMBER = "NOT_A_NUMBER"
ERR_SQUARE_BRACKETS = "SQUARE_BRACKETS"
ERR_FIXED_TOTAL = "FIXED_TOTAL"
ERR_TOTAL_DIFFERS = "TOTAL_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_GLUED: (MENTOR_LIA, EXPR_PANIC),
    ERR_CONVERTED_LATE: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_HALF_CONVERTED: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NOT_A_NUMBER: (MENTOR_LIA, EXPR_PANIC),
    ERR_SQUARE_BRACKETS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_FIXED_TOTAL: (MENTOR_LIA, EXPR_PANIC),
    ERR_TOTAL_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}
ERROR_BY_KIND: dict[ErrorKind, str] = {ErrorKind.TYPE: ERR_HALF_CONVERTED, ErrorKind.VALUE: ERR_NOT_A_NUMBER}


_CONVERTS = re.compile(r"\bint\s*\(")
_SQUARE_BRACKETS = re.compile(r"\bint\s*\[")


def diagnose(rows: list[OutputRow], piece: str) -> str:
    """Why the total is wrong, from what Python said or from the number that came out."""
    error = python_error(rows)
    if error is not None:
        if _SQUARE_BRACKETS.search(piece):
            return ERR_SQUARE_BRACKETS
        if "," in piece:
            return ERR_PYTHON
        return ERROR_BY_KIND.get(error.kind, ERR_PYTHON)
    outputs = [row.actual for row in rows]
    is_glued = outputs == GLUED_TOTALS
    is_same_for_all = len(set(outputs)) == 1
    checks = (
        (is_glued and _CONVERTS.search(piece) is not None, ERR_CONVERTED_LATE),
        (is_glued, ERR_GLUED),
        (is_same_for_all and any(row.status == STATUS_PASS for row in rows), ERR_FIXED_TOTAL),
    )
    return first_match(checks, ERR_TOTAL_DIFFERS)
