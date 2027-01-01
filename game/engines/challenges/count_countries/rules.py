"""Vocabulary of the count-countries challenge: open a counter per country, add one each time, and the diagnosis."""

from collections import Counter

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_OPEN = "line_open"
LINE_ADD = "line_add"
OPEN_PREFIX = "        counts[country] = "
ADD_PREFIX = "    counts[country] = "
LINES_ABOVE: tuple[str, ...] = ("counts = {}", "for country in countries:", "    if country not in counts:")
CLOSING_LINES: tuple[str, ...] = ("print(counts)",)

CASE_HANDFUL = "handful"
CASE_ISLAND = "island"
CASE_ONE_EACH = "one_each"

# Two countries per list: with three, the right and the printed dictionaries overlap in the test table.
COUNTRIES: dict[str, tuple[str, ...]] = {
    CASE_HANDFUL: ("Brazil", "Tuvalu", "Brazil", "Brazil"),
    CASE_ISLAND: ("Tuvalu", "Tuvalu", "Mexico", "Tuvalu", "Tuvalu"),
    CASE_ONE_EACH: ("Japan", "Mexico"),
}


def _file_line(countries: tuple[str, ...]) -> str:
    return f"countries = {list(countries)}".replace("'", '"')


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (_file_line(countries),), str(dict(Counter(countries))))
    for case_id, countries in COUNTRIES.items()
)


def _handful_with(change: int) -> str:
    """What the first case prints when every counter is off by `change`."""
    return str({country: total + change for country, total in Counter(COUNTRIES[CASE_HANDFUL]).items()})


ALWAYS_ONE = str(dict.fromkeys(COUNTRIES[CASE_HANDFUL], 1))
ALWAYS_ZERO = str(dict.fromkeys(COUNTRIES[CASE_HANDFUL], 0))
ONE_TOO_MANY = _handful_with(1)

BLOCK_ONE = "one"
BLOCK_ZERO = "zero"
BLOCK_COUNTRY = "country"
BLOCK_SAME = "same"
BLOCK_ADD_ONE = "add_one"
BLOCK_WHOLE_DICT = "whole_dict"

BLOCK_CODE: dict[str, str] = {
    BLOCK_ONE: "1",
    BLOCK_ZERO: "0",
    BLOCK_COUNTRY: "country",
    BLOCK_SAME: "counts[country]",
    BLOCK_ADD_ONE: "counts[country] + 1",
    BLOCK_WHOLE_DICT: "counts + 1",
}
# The right block of each line sits at a different position: picking the same position blindly never passes.
OPEN_BLOCKS: tuple[str, ...] = (BLOCK_ONE, BLOCK_ZERO, BLOCK_COUNTRY)
ADD_BLOCKS: tuple[str, ...] = (BLOCK_ONE, BLOCK_SAME, BLOCK_WHOLE_DICT, BLOCK_ADD_ONE)

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_OPEN, OPEN_PREFIX, "", BLOCK_CODE[BLOCK_ONE], BLOCK_ONE, OPEN_BLOCKS, lines_above=LINES_ABOVE),
    PieceSlot(LINE_ADD, ADD_PREFIX, "", BLOCK_CODE[BLOCK_ONE], BLOCK_ONE, ADD_BLOCKS),
)

ERR_BLANK = "BLANK"
ERR_NOT_A_NUMBER = "NOT_A_NUMBER"
ERR_PYTHON = "PYTHON"
ERR_ALWAYS_ONE = "ALWAYS_ONE"
ERR_ALWAYS_ZERO = "ALWAYS_ZERO"
ERR_ONE_TOO_MANY = "ONE_TOO_MANY"
ERR_OTHER_COUNTS = "OTHER_COUNTS"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BLANK: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NOT_A_NUMBER: (MENTOR_LIA, EXPR_PANIC),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_ALWAYS_ONE: (MENTOR_LIA, EXPR_GRIN),
    ERR_ALWAYS_ZERO: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_ONE_TOO_MANY: (MENTOR_LIA, EXPR_PANIC),
    ERR_OTHER_COUNTS: (MENTOR_LIA, EXPR_PANIC),
}


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
    """What is wrong with the counters, or None when each country has its own right total."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    printed = next(row.actual for row in rows if row.case_id == CASE_HANDFUL)
    checks = (
        (any(not code_only(piece).strip() for piece in pieces), ERR_BLANK),
        (error is not None and error.kind is ErrorKind.TYPE, ERR_NOT_A_NUMBER),
        (error is not None, ERR_PYTHON),
        (printed == ALWAYS_ONE, ERR_ALWAYS_ONE),
        (printed == ALWAYS_ZERO, ERR_ALWAYS_ZERO),
        (printed == ONE_TOO_MANY, ERR_ONE_TOO_MANY),
    )
    return first_match(checks, ERR_OTHER_COUNTS)
