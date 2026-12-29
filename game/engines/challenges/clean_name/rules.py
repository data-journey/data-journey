"""Vocabulary of the clean-name challenge: its lines, blocks and diagnosis."""

import re

from engines.challenges.shared.crooked_names import CROOKED_NAMES, VARIABLE_NAME, WELCOME, clean
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match
from engines.python_runner.errors import ErrorKind

LINE_FIRST_CLEANUP = "line_first_cleanup"
LINE_SECOND_CLEANUP = "line_second_cleanup"
PRINT_LINE = 'print(f"Welcome, {player_name}!")'

BLOCK_UNTOUCHED = "untouched"
BLOCK_UPPER = "upper"
BLOCK_STRIP_WITHOUT_CALL = "strip_without_call"
BLOCK_LOWER = "lower"
BLOCK_STRIP = "strip"

BLOCK_CODE: dict[str, str] = {
    BLOCK_UNTOUCHED: "player_name",
    BLOCK_UPPER: "player_name.upper()",
    BLOCK_STRIP_WITHOUT_CALL: "player_name.strip",
    BLOCK_LOWER: "player_name.lower()",
    BLOCK_STRIP: "player_name.strip()",
}

SLOTS: tuple[PieceSlot, ...] = tuple(
    PieceSlot(
        line_id=line_id,
        prefix=f"{VARIABLE_NAME} = ",
        suffix="",
        starter=BLOCK_CODE[BLOCK_UNTOUCHED],
        starter_block=BLOCK_UNTOUCHED,
        blocks=tuple(BLOCK_CODE),
    )
    for line_id in (LINE_FIRST_CLEANUP, LINE_SECOND_CLEANUP)
)

ERR_UNTOUCHED = "UNTOUCHED"
ERR_STILL_SPACES = "STILL_SPACES"
ERR_NOT_LOWERCASE = "NOT_LOWERCASE"
ERR_MISSING_CALL = "MISSING_CALL"
ERR_LOOSE_METHOD = "LOOSE_METHOD"
ERR_QUOTED_NAME = "QUOTED_NAME"
ERR_ONE_ACCOUNT = "ONE_ACCOUNT"
ERR_TEXT_DIFFERS = "TEXT_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_UNTOUCHED: (MENTOR_LIA, EXPR_GRIN),
    ERR_STILL_SPACES: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NOT_LOWERCASE: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_MISSING_CALL: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_LOOSE_METHOD: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_QUOTED_NAME: (MENTOR_LIA, EXPR_PANIC),
    ERR_ONE_ACCOUNT: (MENTOR_LIA, EXPR_PANIC),
    ERR_TEXT_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

METHOD_NAMES: tuple[str, ...] = ("strip", "lower")
_METHOD_WITHOUT_CALL = re.compile(rf"\.(?:{'|'.join(METHOD_NAMES)})\b(?!\s*\()")
_BEFORE_NAME, _AFTER_NAME = WELCOME.split("{name}")


def diagnose_python(rows: list[OutputRow], pieces: tuple[str, ...]) -> str:
    """Which method mistake stopped Python, or the generic one."""
    error = next(row.error for row in rows if row.error)
    is_loose_method = error.kind is ErrorKind.NAME and error.detail in METHOD_NAMES
    checks = (
        (any(_METHOD_WITHOUT_CALL.search(piece) for piece in pieces), ERR_MISSING_CALL),
        (is_loose_method, ERR_LOOSE_METHOD),
    )
    return first_match(checks, ERR_PYTHON)


def diagnose_names(rows: list[OutputRow]) -> str:
    """Why the names that came out are not clean yet."""
    outputs = [row.actual or "" for row in rows]
    names = [output.removeprefix(_BEFORE_NAME).removesuffix(_AFTER_NAME) for output in outputs]
    is_same_for_all = len(set(names)) == 1
    checks = (
        (VARIABLE_NAME in names[0].lower(), ERR_QUOTED_NAME),
        (is_same_for_all and any(row.status == STATUS_PASS for row in rows), ERR_ONE_ACCOUNT),
        (is_same_for_all, ERR_TEXT_DIFFERS),
        (names == list(CROOKED_NAMES.values()), ERR_UNTOUCHED),
        (any(name != name.strip() for name in names), ERR_STILL_SPACES),
        ([name.lower() for name in names] == [clean(name) for name in CROOKED_NAMES.values()], ERR_NOT_LOWERCASE),
    )
    return first_match(checks, ERR_TEXT_DIFFERS)
