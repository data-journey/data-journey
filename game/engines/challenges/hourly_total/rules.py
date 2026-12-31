"""Vocabulary of the hourly-total challenge: its two lines around the loop, blocks, test lists and diagnosis."""

import re

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_BEFORE = "line_before"
LINE_INSIDE = "line_inside"
VARIABLE_TOTAL = "total"
INDENT = " " * 4
LOOP_LINE = "for players in new_players:"
CLOSING_LINES: tuple[str, ...] = (f"{INDENT}total = total + players", 'print(f"total = {total}")')
PRINTED_TOTAL = "total = {total}"

CASE_THREE_HOURS = "three_hours"
CASE_TWO_HOURS = "two_hours"
CASE_LATE_NIGHT = "late_night"

# New players per hour. The first list ends in 45, the wrong total of the scene; the real day only runs there.
HOURS: dict[str, tuple[int, ...]] = {
    CASE_THREE_HOURS: (30, 20, 45),
    CASE_TWO_HOURS: (12, 8),
    CASE_LATE_NIGHT: (7, 0, 0),
}
CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (f"new_players = {list(hours)}",), PRINTED_TOTAL.format(total=sum(hours)))
    for case_id, hours in HOURS.items()
)

BLOCK_BLANK = "blank"
BLOCK_ZERO = "zero"
BLOCK_LIST = "list"
BLOCK_ADD_AGAIN = "add_again"

BEFORE_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_LIST, BLOCK_ZERO)
# The right block of each line sits at a different position: picking the same position blindly never passes.
INSIDE_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_ZERO, BLOCK_ADD_AGAIN)
BLOCK_CODE: dict[str, str] = {
    BLOCK_BLANK: "",
    BLOCK_ZERO: "total = 0",
    BLOCK_LIST: "total = new_players",
    BLOCK_ADD_AGAIN: "total = total + players",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_BEFORE, "", "", "", BLOCK_BLANK, BEFORE_BLOCKS),
    PieceSlot(LINE_INSIDE, INDENT, "", BLOCK_CODE[BLOCK_ZERO], BLOCK_ZERO, INSIDE_BLOCKS, lines_above=(LOOP_LINE,)),
)

ERR_STILL_RESETS = "STILL_RESETS"
ERR_NO_TOTAL = "NO_TOTAL"
ERR_STARTS_FULL = "STARTS_FULL"
ERR_COUNTED_TWICE = "COUNTED_TWICE"
ERR_COMPARED = "COMPARED"
ERR_NOT_A_NUMBER = "NOT_A_NUMBER"
ERR_TOTAL_DIFFERS = "TOTAL_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_STILL_RESETS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_TOTAL: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_STARTS_FULL: (MENTOR_YARA, EXPR_SMUG),
    ERR_COUNTED_TWICE: (MENTOR_YARA, EXPR_SMUG),
    ERR_COMPARED: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NOT_A_NUMBER: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_TOTAL_DIFFERS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
}

_COMPARES_TOTAL = re.compile(r"\btotal\s*==")
# `total = 0`, `total = players`: a new value on every turn, without the old total on the right side.
_RESTARTS_TOTAL = re.compile(r"^\s*total\s*=(?!=)(?!.*\btotal\b)")
_NUMBER_START = re.compile(r"^\s*total\s*=\s*-?[1-9]")


def _printed(times: int) -> tuple[str, ...]:
    return tuple(PRINTED_TOTAL.format(total=sum(hours) * times) for hours in HOURS.values())


DOUBLED_TOTALS = _printed(2)


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
    """Why the total forgot an hour, or None when the three lists add up."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    before, inside = pieces
    error = python_error(rows)
    totals = tuple(row.actual or "" for row in rows)
    checks = (
        (any(_COMPARES_TOTAL.search(code_only(piece)) for piece in pieces), ERR_COMPARED),
        (error is None and _RESTARTS_TOTAL.search(inside) is not None, ERR_STILL_RESETS),
        (error is not None and error.kind is ErrorKind.NAME and error.detail == VARIABLE_TOTAL, ERR_NO_TOTAL),
        (error is not None and error.kind is ErrorKind.TYPE, ERR_NOT_A_NUMBER),
        (error is not None, ERR_PYTHON),
        (totals == DOUBLED_TOTALS, ERR_COUNTED_TWICE),
        (_NUMBER_START.search(before) is not None, ERR_STARTS_FULL),
    )
    return first_match(checks, ERR_TOTAL_DIFFERS)
