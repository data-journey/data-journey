"""Vocabulary of the read-hour challenge: ask a date for its hour, blocks, cards and diagnosis."""

import re
from datetime import datetime

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_HOUR = "line_hour"
PREFIX = "hour = "
IMPORT_LINE = "from datetime import datetime"
LINES_ABOVE: tuple[str, ...] = ("moment = datetime.fromisoformat(text)",)
CLOSING_LINES: tuple[str, ...] = ('print(f"created at {hour}h")',)

CASE_TUVALU = "tuvalu"
CASE_PERU = "peru"
CASE_ZECA = "zeca"

# When each account was created, in the studio's time. Zeca's is the honest one.
CREATED_AT: dict[str, str] = {
    CASE_TUVALU: "2026-03-10T03:12:00",
    CASE_PERU: "2026-03-10T03:47:00",
    CASE_ZECA: "2025-05-06T21:05:00",
}


def _printed(part: str | int) -> str:
    return f"created at {part}h"


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (IMPORT_LINE, f'text = "{text}"'), _printed(datetime.fromisoformat(text).hour))
    for case_id, text in CREATED_AT.items()
)
_FIRST_TEXT = CREATED_AT[CASE_TUVALU]
_FIRST_MOMENT = datetime.fromisoformat(_FIRST_TEXT)
WHOLE_DATE = (_printed(_FIRST_TEXT), _printed(str(_FIRST_MOMENT)))
MINUTES = _printed(_FIRST_MOMENT.minute)
PIECE_OF_TEXT = _printed(f"{_FIRST_MOMENT:%H}")

BLOCK_MOMENT = "moment"
BLOCK_TEXT_HOUR = "text_hour"
BLOCK_CALLED = "called"
BLOCK_MINUTE = "minute"
BLOCK_HOUR = "hour"
BLOCK_TEXT = "text"

BLOCK_CODE: dict[str, str] = {
    BLOCK_MOMENT: "moment",
    BLOCK_TEXT_HOUR: "text.hour",
    BLOCK_CALLED: "moment.hour()",
    BLOCK_MINUTE: "moment.minute",
    BLOCK_HOUR: "moment.hour",
    BLOCK_TEXT: "text",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_HOUR, PREFIX, "", BLOCK_CODE[BLOCK_TEXT], BLOCK_TEXT, tuple(BLOCK_CODE), lines_above=LINES_ABOVE),
)

ERR_BLANK = "BLANK"
ERR_ASKED_THE_TEXT = "ASKED_THE_TEXT"
ERR_CALLED = "CALLED"
ERR_PYTHON = "PYTHON"
ERR_WHOLE_DATE = "WHOLE_DATE"
ERR_MINUTES = "MINUTES"
ERR_PIECE_OF_TEXT = "PIECE_OF_TEXT"
ERR_OTHER_HOUR = "OTHER_HOUR"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BLANK: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ASKED_THE_TEXT: (MENTOR_YARA, EXPR_SMUG),
    ERR_CALLED: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_WHOLE_DATE: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_MINUTES: (MENTOR_YARA, EXPR_SMUG),
    ERR_PIECE_OF_TEXT: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_OTHER_HOUR: (MENTOR_YARA, EXPR_SHOCK),
}

_CALLS_THE_HOUR = re.compile(r"\.\s*hour\s*\(")


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """What was asked instead of the hour, or None when each card tells its own."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    printed = next(row.actual for row in rows if row.case_id == CASE_TUVALU)
    checks = (
        (not code_only(piece).strip(), ERR_BLANK),
        (_CALLS_THE_HOUR.search(piece) is not None, ERR_CALLED),
        (error is not None and error.kind is ErrorKind.ATTRIBUTE, ERR_ASKED_THE_TEXT),
        (error is not None, ERR_PYTHON),
        (printed in WHOLE_DATE, ERR_WHOLE_DATE),
        (printed == MINUTES, ERR_MINUTES),
        (printed == PIECE_OF_TEXT, ERR_PIECE_OF_TEXT),
    )
    return first_match(checks, ERR_OTHER_HOUR)
