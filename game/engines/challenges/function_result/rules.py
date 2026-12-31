"""Vocabulary of the function-result challenge: the line outside the function, blocks and diagnosis."""

import re

from engines.challenges.first_function.rules import SERVERS, count_active
from engines.challenges.shared.named_function import FUNCTION_LINES, NAME_MARK, card_lines
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_RESULT = "line_result"
VARIABLE_OUTSIDE = "active"
VARIABLE_INSIDE = "total"
PARAMETER = "players"
PRINT_LINE = 'print(f"active = {active}")'
PRINTED_ACTIVE = "active = {count}"

CASES: tuple[FileCase, ...] = tuple(
    FileCase(
        case_id,
        (*FUNCTION_LINES, *card_lines("server", cards)),
        PRINTED_ACTIVE.format(count=count_active(cards)),
    )
    for case_id, cards in SERVERS.items()
)

BLOCK_TOTAL = "total"
BLOCK_CALL_ONLY = "call_only"
BLOCK_TOTAL_OUTSIDE = "total_outside"
BLOCK_PLAYERS = "players"
BLOCK_RESULT = "result"
BLOCK_NOT_CALLED = "not_called"

BLOCK_CODE: dict[str, str] = {
    BLOCK_TOTAL: "active = total",
    BLOCK_CALL_ONLY: f"{NAME_MARK}(server)",
    BLOCK_TOTAL_OUTSIDE: f"total = {NAME_MARK}(server)",
    BLOCK_PLAYERS: f"active = {NAME_MARK}(players)",
    BLOCK_RESULT: f"active = {NAME_MARK}(server)",
    BLOCK_NOT_CALLED: f"active = {NAME_MARK}",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_RESULT, "", "", BLOCK_CODE[BLOCK_TOTAL], BLOCK_TOTAL, tuple(BLOCK_CODE)),
)

ERR_STILL_TOTAL = "STILL_TOTAL"
ERR_PLAYERS_OUTSIDE = "PLAYERS_OUTSIDE"
ERR_RESULT_DROPPED = "RESULT_DROPPED"
ERR_NO_ACTIVE = "NO_ACTIVE"
ERR_NO_ARGUMENT = "NO_ARGUMENT"
ERR_NOT_CALLED = "NOT_CALLED"
ERR_FIXED_NUMBER = "FIXED_NUMBER"
ERR_ACTIVE_DIFFERS = "ACTIVE_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_STILL_TOTAL: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PLAYERS_OUTSIDE: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_RESULT_DROPPED: (MENTOR_YARA, EXPR_SMUG),
    ERR_NO_ACTIVE: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_ARGUMENT: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NOT_CALLED: (MENTOR_YARA, EXPR_SMUG),
    ERR_FIXED_NUMBER: (MENTOR_YARA, EXPR_SMUG),
    ERR_ACTIVE_DIFFERS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
}

# How Python shows a function that was named but not called.
SHOWN_FUNCTION = "<function"
_EMPTY_PARENTHESES = re.compile(r"\(\s*\)")
_STORES = re.compile(r"^\s*\w+\s*=(?!=)")

# A name Python does not know outside the function -> the mistake.
ERROR_BY_UNKNOWN_NAME: dict[str, str] = {
    VARIABLE_INSIDE: ERR_STILL_TOTAL,
    PARAMETER: ERR_PLAYERS_OUTSIDE,
    VARIABLE_OUTSIDE: ERR_NO_ACTIVE,
}


def _diagnose_python(rows: list[OutputRow], piece: str, function_name: str) -> str:
    """What stopped Python: a name that only lives inside, a result nobody kept, empty parentheses."""
    error = python_error(rows)
    calls = f"{function_name}(" in piece
    unknown_name = error.detail if error.kind is ErrorKind.NAME else ""
    checks = (
        (unknown_name == VARIABLE_OUTSIDE and calls and _STORES.match(piece) is None, ERR_RESULT_DROPPED),
        (error.kind is ErrorKind.TYPE and _EMPTY_PARENTHESES.search(piece) is not None, ERR_NO_ARGUMENT),
    )
    return first_match(checks, ERROR_BY_UNKNOWN_NAME.get(unknown_name, ERR_PYTHON))


def diagnose(rows: list[OutputRow], piece: str, function_name: str) -> str | None:
    """Why the result did not get out of the function, or None when the three servers are right."""
    code = code_only(piece)
    if python_error(rows) is not None:
        return _diagnose_python(rows, code, function_name)
    if all(row.status == STATUS_PASS for row in rows):
        return None
    checks = (
        (SHOWN_FUNCTION in (rows[0].actual or ""), ERR_NOT_CALLED),
        (any(row.status == STATUS_PASS for row in rows), ERR_FIXED_NUMBER),
    )
    return first_match(checks, ERR_ACTIVE_DIFFERS)
