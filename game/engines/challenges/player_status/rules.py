"""Vocabulary of the player-status challenge: its two whole lines, blocks, test accounts and diagnosis."""

import re

from engines.core.contracts import MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import SWAPPED_SYMBOL, OutputRow, PieceSlot, code_only, first_match
from engines.python_runner.errors import ErrorKind

LINE_CONDITION = "line_condition"
LINE_STATUS = "line_status"
INDENT = " " * 4

ACTIVE, RESTING, LOST = "ACTIVE", "RESTING", "LOST"
STATUSES: tuple[str, ...] = (ACTIVE, RESTING, LOST)
PRINTED_STATUS = "status = {status}"
FIRST_BRANCH: tuple[str, ...] = ("if days_away <= 1:", f'{INDENT}status = "{ACTIVE}"')
LAST_BRANCH: tuple[str, ...] = ("else:", f'{INDENT}status = "{LOST}"', 'print(f"status = {status}")')

CASE_TWO_DAYS = "two_days"
CASE_TODAY = "today"
CASE_ONE_WEEK = "one_week"
CASE_EIGHT_DAYS = "eight_days"
CASE_THIRTY_DAYS = "thirty_days"

# Days away and the right answer. The first account is his own: two nights without opening the game.
ACCOUNTS: dict[str, tuple[int, str]] = {
    CASE_TWO_DAYS: (2, RESTING),
    CASE_TODAY: (0, ACTIVE),
    CASE_ONE_WEEK: (7, RESTING),
    CASE_EIGHT_DAYS: (8, LOST),
    CASE_THIRTY_DAYS: (30, LOST),
}
CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (f"days_away = {days}", *FIRST_BRANCH), PRINTED_STATUS.format(status=status))
    for case_id, (days, status) in ACCOUNTS.items()
)

BLOCK_BLANK = "blank"
BLOCK_SECOND_IF = "second_if"
BLOCK_BEFORE_SEVEN = "before_seven"
BLOCK_UP_TO_SEVEN = "up_to_seven"
BLOCK_FROM_SEVEN = "from_seven"
BLOCK_STATUS_LOST = "status_lost"
BLOCK_STATUS_COMPARED = "status_compared"
BLOCK_STATUS_RESTING = "status_resting"

CONDITION_BLOCKS: tuple[str, ...] = (
    BLOCK_BLANK,
    BLOCK_SECOND_IF,
    BLOCK_BEFORE_SEVEN,
    BLOCK_UP_TO_SEVEN,
    BLOCK_FROM_SEVEN,
)
STATUS_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_STATUS_LOST, BLOCK_STATUS_COMPARED, BLOCK_STATUS_RESTING)
BLOCK_CODE: dict[str, str] = {
    BLOCK_BLANK: "",
    BLOCK_SECOND_IF: "if days_away <= 7:",
    BLOCK_BEFORE_SEVEN: "elif days_away < 7:",
    BLOCK_UP_TO_SEVEN: "elif days_away <= 7:",
    BLOCK_FROM_SEVEN: "elif days_away >= 7:",
    BLOCK_STATUS_LOST: f'status = "{LOST}"',
    BLOCK_STATUS_COMPARED: f'status == "{RESTING}"',
    BLOCK_STATUS_RESTING: f'status = "{RESTING}"',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_CONDITION, "", "", "", BLOCK_BLANK, CONDITION_BLOCKS),
    PieceSlot(LINE_STATUS, INDENT, "", "", BLOCK_BLANK, STATUS_BLOCKS),
)

ERR_TWO_ANSWERS = "TWO_ANSWERS"
ERR_NO_CONDITION = "NO_CONDITION"
ERR_NO_STATUS = "NO_STATUS"
ERR_ELSE_WITH_QUESTION = "ELSE_WITH_QUESTION"
ERR_NO_COLON = "NO_COLON"
ERR_SWAPPED_SYMBOL = "SWAPPED_SYMBOL"
ERR_COMPARED = "COMPARED"
ERR_NO_QUOTES = "NO_QUOTES"
ERR_PYTHON = "PYTHON"
ERR_SECOND_IF = "SECOND_IF"
ERR_SEVEN_MISSED = "SEVEN_MISSED"
ERR_REVERSED = "REVERSED"
ERR_OTHER_WORD = "OTHER_WORD"
ERR_WRONG_RANGE = "WRONG_RANGE"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_TWO_ANSWERS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_CONDITION: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_STATUS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ELSE_WITH_QUESTION: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_COLON: (MENTOR_YARA, EXPR_SMUG),
    ERR_SWAPPED_SYMBOL: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_COMPARED: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_QUOTES: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_SECOND_IF: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_SEVEN_MISSED: (MENTOR_YARA, EXPR_SMUG),
    ERR_REVERSED: (MENTOR_YARA, EXPR_SMUG),
    ERR_OTHER_WORD: (MENTOR_YARA, EXPR_SMUG),
    ERR_WRONG_RANGE: (MENTOR_YARA, EXPR_EXPLAINING),
}

# Answers in the order of `ACCOUNTS` (2, 0, 7, 8 and 30 days) -> the mistake in the condition.
ERROR_BY_STATUSES: dict[tuple[str, ...], str] = {
    (RESTING, ACTIVE, LOST, LOST, LOST): ERR_SEVEN_MISSED,
    (LOST, ACTIVE, RESTING, RESTING, RESTING): ERR_REVERSED,
    (LOST, ACTIVE, LOST, RESTING, RESTING): ERR_REVERSED,
}


_COMPARES_STATUS = re.compile(r"status\s*==")


def diagnose_python(rows: list[OutputRow], pieces: tuple[str, ...]) -> str:
    """What stopped Python: a blank line, a forgotten colon, a missing quote or something else."""
    condition, status = (piece.strip() for piece in pieces)
    error = next(row.error for row in rows if row.error)
    is_bare_word = error.kind is ErrorKind.NAME and error.detail.upper() in STATUSES
    checks = (
        (not status, ERR_NO_STATUS),
        (not condition, ERR_NO_CONDITION),
        (condition.startswith("else"), ERR_ELSE_WITH_QUESTION),
        (SWAPPED_SYMBOL.search(code_only(condition)) is not None, ERR_SWAPPED_SYMBOL),
        (not code_only(condition).rstrip().endswith(":"), ERR_NO_COLON),
        (_COMPARES_STATUS.match(status) is not None, ERR_COMPARED),
        (is_bare_word, ERR_NO_QUOTES),
    )
    return first_match(checks, ERR_PYTHON)


def diagnose_statuses(rows: list[OutputRow], pieces: tuple[str, ...]) -> str:
    """Why an account got the wrong status."""
    condition, status = (piece.strip() for piece in pieces)
    statuses = tuple((row.actual or "").removeprefix(PRINTED_STATUS.format(status="")) for row in rows)
    checks = (
        (not condition and not status, ERR_TWO_ANSWERS),
        (not condition, ERR_NO_CONDITION),
        (condition.startswith("if"), ERR_SECOND_IF),
        (not set(statuses) <= set(STATUSES) or RESTING not in status, ERR_OTHER_WORD),
    )
    return first_match(checks, ERROR_BY_STATUSES.get(statuses, ERR_WRONG_RANGE))
