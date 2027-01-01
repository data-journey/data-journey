"""Vocabulary of the stop-report challenge: refuse to publish a total that does not match, blocks and diagnosis."""

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase, reward_expected_error
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, is_blank, python_error
from engines.python_runner.errors import ErrorKind

LINE_STOP = "line_stop"
PREFIX = "    "
LINES_ABOVE: tuple[str, ...] = ("if total != expected:",)
CLOSING_LINES: tuple[str, ...] = ('print(f"published: {total}")',)
STOPPED = "stops with a message"
MESSAGE_SEPARATOR = ": "

CASE_TOO_MANY = "too_many"
CASE_MATCH = "match"
CASE_MISSING = "missing"


EXPECTED_TOTAL = "4812"
TOTAL_BY_CASE: dict[str, str] = {CASE_TOO_MANY: "5152", CASE_MATCH: "4812", CASE_MISSING: "4800"}


def _case(case_id: str, total: str) -> FileCase:
    answer = f"published: {total}" if total == EXPECTED_TOTAL else STOPPED
    return FileCase(case_id, (f"total = {total}", f"expected = {EXPECTED_TOTAL}"), answer)


CASES: tuple[FileCase, ...] = (
    _case(CASE_TOO_MANY, TOTAL_BY_CASE[CASE_TOO_MANY]),
    _case(CASE_MATCH, TOTAL_BY_CASE[CASE_MATCH]),
    _case(CASE_MISSING, TOTAL_BY_CASE[CASE_MISSING]),
)

BLOCK_LOOSE_ERROR = "loose_error"
BLOCK_RAISE_TEXT = "raise_text"
BLOCK_NO_MESSAGE = "no_message"
BLOCK_RAISE = "raise"
BLOCK_RETURN = "return"
BLOCK_PRINT = "print"

BLOCK_CODE: dict[str, str] = {
    BLOCK_LOOSE_ERROR: 'ValueError("totals differ")',
    BLOCK_RAISE_TEXT: 'raise "totals differ"',
    BLOCK_NO_MESSAGE: "raise ValueError",
    BLOCK_RAISE: 'raise ValueError("totals differ")',
    BLOCK_RETURN: 'return "totals differ"',
    BLOCK_PRINT: 'print("totals differ")',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_STOP, PREFIX, "", BLOCK_CODE[BLOCK_PRINT], BLOCK_PRINT, tuple(BLOCK_CODE), lines_above=LINES_ABOVE),
)

ERR_BLANK = "BLANK"
ERR_RAISED_TEXT = "RAISED_TEXT"
ERR_NO_MESSAGE = "NO_MESSAGE"
ERR_PYTHON = "PYTHON"
ERR_LOOSE_ERROR = "LOOSE_ERROR"
ERR_STILL_PUBLISHED = "STILL_PUBLISHED"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BLANK: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_RAISED_TEXT: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_MESSAGE: (MENTOR_YARA, EXPR_SMUG),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_LOOSE_ERROR: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_STILL_PUBLISHED: (MENTOR_YARA, EXPR_SHOCK),
}


def has_published(row: OutputRow) -> bool:
    """The total of this test went out, even if the program stopped afterwards."""
    return TOTAL_BY_CASE[row.case_id] in row.actual


def reward_stop(row: OutputRow) -> OutputRow:
    """A wrong total is right when the program stops by itself and says why."""
    has_message = row.error is not None and MESSAGE_SEPARATOR in row.error.detail
    is_right_stop = has_message and row.expected == STOPPED and not has_published(row)
    return reward_expected_error(row, ErrorKind.RAISED, STOPPED) if is_right_stop else row


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Why the wrong total still went out, or None when only the right one is published."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    published_first = any(row.error is not None and has_published(row) for row in rows)
    code = code_only(piece).strip()
    raises_text = code.startswith("raise") and "ValueError" not in code
    checks = (
        (is_blank(piece), ERR_BLANK),
        (published_first, ERR_STILL_PUBLISHED),
        (error is not None and error.kind is ErrorKind.RAISED, ERR_NO_MESSAGE),
        (error is not None and error.kind is ErrorKind.TYPE and raises_text, ERR_RAISED_TEXT),
        (error is not None, ERR_PYTHON),
        (code.startswith("ValueError"), ERR_LOOSE_ERROR),
    )
    return first_match(checks, ERR_STILL_PUBLISHED)
