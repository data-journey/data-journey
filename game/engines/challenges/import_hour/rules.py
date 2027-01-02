"""Vocabulary of the import-hour challenge: bring a function from another file, blocks, tests and diagnosis.

`local_time.py` changes from test to test while the player's line stays the same: a copy would be left behind.
"""

import re

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_IMPORT = "line_import"
SOURCE_FILE = "local_time"
FUNCTION_NAME = "local_hour"
HOURS_IN_A_DAY = 24
NIGHT_HOUR = 3
CLOSING_LINES: tuple[str, ...] = (f'print(f"{{{FUNCTION_NAME}({NIGHT_HOUR})}}h over there")',)

CASE_TODAY = "today"
CASE_SUMMER = "summer"
CASE_JAPAN = "japan"

# Hours ahead of the studio. In the second test our own clocks moved, and the function was fixed in its file.
HOURS_AHEAD: dict[str, int] = {CASE_TODAY: 15, CASE_SUMMER: 14, CASE_JAPAN: 12}


def _function_line(hours_ahead: int) -> str:
    return f"def {FUNCTION_NAME}(hour): return (hour + {hours_ahead}) % {HOURS_IN_A_DAY}"


def _case(case_id: str, hours_ahead: int) -> FileCase:
    function = _function_line(hours_ahead)
    return FileCase(
        case_id,
        (f"# {SOURCE_FILE}.py: {function}",),
        f"{(NIGHT_HOUR + hours_ahead) % HOURS_IN_A_DAY}h over there",
        files=((SOURCE_FILE, function),),
    )


CASES: tuple[FileCase, ...] = tuple(_case(case_id, hours) for case_id, hours in HOURS_AHEAD.items())

BLOCK_IMPORT_FUNCTION = "import_function"
BLOCK_BACKWARDS = "backwards"
BLOCK_IMPORT_FILE = "import_file"
BLOCK_IMPORT = "import"
BLOCK_COPY = "copy"
BLOCK_BLANK = "blank"

BLOCK_CODE: dict[str, str] = {
    BLOCK_IMPORT_FUNCTION: f"import {FUNCTION_NAME}",
    BLOCK_BACKWARDS: f"from {FUNCTION_NAME} import {SOURCE_FILE}",
    BLOCK_COPY: _function_line(HOURS_AHEAD[CASE_TODAY]),
    BLOCK_IMPORT: f"from {SOURCE_FILE} import {FUNCTION_NAME}",
    BLOCK_IMPORT_FILE: f"import {SOURCE_FILE}",
    BLOCK_BLANK: "",
}

SLOTS: tuple[PieceSlot, ...] = (PieceSlot(LINE_IMPORT, "", "", "", BLOCK_BLANK, tuple(BLOCK_CODE)),)

ERR_NO_IMPORT = "NO_IMPORT"
ERR_COPIED = "COPIED"
ERR_BACKWARDS = "BACKWARDS"
ERR_NOT_FOUND = "NOT_FOUND"
ERR_ONLY_THE_FILE = "ONLY_THE_FILE"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_IMPORT: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_COPIED: (MENTOR_YARA, EXPR_SHOCK),
    ERR_BACKWARDS: (MENTOR_YARA, EXPR_SMUG),
    ERR_NOT_FOUND: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ONLY_THE_FILE: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
}

_DEFINES_IT_HERE = re.compile(rf"\bdef\s+{FUNCTION_NAME}\b|\b{FUNCTION_NAME}\s*=(?!\s*{SOURCE_FILE}\.)")
_FUNCTION_AS_FILE = re.compile(rf"^\s*(from|import)\s+{FUNCTION_NAME}\b")
_WHOLE_FILE = re.compile(rf"^\s*import\s+{SOURCE_FILE}\b")


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Why the function did not arrive, or None when all tests read it from its own file."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    checks = (
        (not code_only(piece).strip(), ERR_NO_IMPORT),
        (_DEFINES_IT_HERE.search(piece) is not None, ERR_COPIED),
        (_FUNCTION_AS_FILE.search(piece) is not None, ERR_BACKWARDS),
        (_WHOLE_FILE.search(piece) is not None, ERR_ONLY_THE_FILE),
        (error is not None and error.kind is ErrorKind.IMPORT_NAME, ERR_NOT_FOUND),
    )
    return first_match(checks, ERR_PYTHON)
