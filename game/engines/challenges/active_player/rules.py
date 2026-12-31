"""Vocabulary of the active-player challenge: its two whole lines, blocks, test accounts and diagnosis."""

import re

from engines.core.contracts import MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match
from engines.python_runner.errors import ErrorKind

LINE_HAS_PLAYED = "line_has_played"
LINE_ACTIVE = "line_active"
VARIABLE_HAS_PLAYED = "has_played"
RECENT_LOGIN_LINE = "recent_login = days_away <= 1"
PRINT_LINE = 'print(f"active = {active}")'
PRINTED_ANSWER = "active = {answer}"

CASE_PHOTO = "photo"
CASE_ONE_MATCH = "one_match"
CASE_YESTERDAY = "yesterday"
CASE_VETERAN = "veteran"

# Days away, matches and the right answer. The first account is the one of the scene: a login and no match.
ACCOUNTS: dict[str, tuple[int, int, bool]] = {
    CASE_PHOTO: (0, 0, False),
    CASE_ONE_MATCH: (0, 1, True),
    CASE_YESTERDAY: (1, 25, True),
    CASE_VETERAN: (30, 300, False),
}
CASES: tuple[FileCase, ...] = tuple(
    FileCase(
        case_id,
        (f"days_away = {days}", f"matches = {matches}", RECENT_LOGIN_LINE),
        PRINTED_ANSWER.format(answer=is_active),
    )
    for case_id, (days, matches, is_active) in ACCOUNTS.items()
)

BLOCK_BLANK = "blank"
BLOCK_ZERO_COUNTS = "zero_counts"
BLOCK_PLAYED = "played"
BLOCK_LOGIN_ONLY = "login_only"
BLOCK_EITHER = "either"
BLOCK_BOTH = "both"
BLOCK_PLAYED_ONLY = "played_only"

HAS_PLAYED_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_ZERO_COUNTS, BLOCK_PLAYED)
ACTIVE_BLOCKS: tuple[str, ...] = (BLOCK_LOGIN_ONLY, BLOCK_EITHER, BLOCK_BOTH, BLOCK_PLAYED_ONLY)
BLOCK_CODE: dict[str, str] = {
    BLOCK_BLANK: "",
    BLOCK_ZERO_COUNTS: "has_played = matches >= 0",
    BLOCK_PLAYED: "has_played = matches > 0",
    BLOCK_LOGIN_ONLY: "active = recent_login",
    BLOCK_EITHER: "active = recent_login or has_played",
    BLOCK_BOTH: "active = recent_login and has_played",
    BLOCK_PLAYED_ONLY: "active = has_played",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_HAS_PLAYED, "", "", "", BLOCK_BLANK, HAS_PLAYED_BLOCKS),
    PieceSlot(LINE_ACTIVE, "", "", BLOCK_CODE[BLOCK_LOGIN_ONLY], BLOCK_LOGIN_ONLY, ACTIVE_BLOCKS),
)

ERR_LOGIN_ONLY = "LOGIN_ONLY"
ERR_ZERO_COUNTS = "ZERO_COUNTS"
ERR_EITHER = "EITHER"
ERR_PLAYED_ONLY = "PLAYED_ONLY"
ERR_ONE_MATCH_COUNTS = "ONE_MATCH_COUNTS"
ERR_NO_HAS_PLAYED = "NO_HAS_PLAYED"
ERR_SYMBOL = "SYMBOL"
ERR_NOT_YES_OR_NO = "NOT_YES_OR_NO"
ERR_ANSWERS_DIFFER = "ANSWERS_DIFFER"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_LOGIN_ONLY: (MENTOR_LIA, EXPR_PANIC),
    ERR_ZERO_COUNTS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_EITHER: (MENTOR_LIA, EXPR_GRIN),
    ERR_PLAYED_ONLY: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_ONE_MATCH_COUNTS: (MENTOR_LIA, EXPR_PANIC),
    ERR_NO_HAS_PLAYED: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_SYMBOL: (MENTOR_LIA, EXPR_GRIN),
    ERR_NOT_YES_OR_NO: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_ANSWERS_DIFFER: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

_SYMBOL_OF_OTHER_LANGUAGES = re.compile(r"[&|!](?!=)")
_COMBINES = re.compile(r"\band\b")
_CHOOSES_EITHER = re.compile(r"\bor\b")
_COUNTS_ZERO = re.compile(r">=\s*0\b")
YES, NO = (PRINTED_ANSWER.format(answer=answer) for answer in (True, False))
# Answers in the order of `ACCOUNTS` -> the mistake in the rule.
ERROR_BY_ANSWERS: dict[tuple[str, ...], str] = {
    (YES, YES, YES, NO): ERR_LOGIN_ONLY,
    (YES, YES, YES, YES): ERR_EITHER,
    (NO, YES, YES, YES): ERR_PLAYED_ONLY,
    (NO, NO, YES, NO): ERR_ONE_MATCH_COUNTS,
}


def diagnose_python(rows: list[OutputRow], pieces: tuple[str, ...]) -> str:
    """What stopped Python: a symbol from another language, a name never created or something else."""
    error = next(row.error for row in rows if row.error)
    checks = (
        (any(_SYMBOL_OF_OTHER_LANGUAGES.search(code_only(piece)) for piece in pieces), ERR_SYMBOL),
        (error.kind is ErrorKind.NAME and error.detail == VARIABLE_HAS_PLAYED, ERR_NO_HAS_PLAYED),
    )
    return first_match(checks, ERR_PYTHON)


def diagnose_answers(rows: list[OutputRow], pieces: tuple[str, ...]) -> str:
    """Which half of the rule is missing, from the answers of the four accounts."""
    answers = tuple(row.actual or "" for row in rows)
    error_code = ERROR_BY_ANSWERS.get(answers, ERR_ANSWERS_DIFFER)
    has_played, active = (code_only(piece) for piece in pieces)
    everyone_without_or = error_code == ERR_EITHER and _CHOOSES_EITHER.search(active) is None
    checks = (
        (not set(answers) <= {YES, NO}, ERR_NOT_YES_OR_NO),
        (everyone_without_or and _COUNTS_ZERO.search(has_played) is not None, ERR_ZERO_COUNTS),
        (everyone_without_or, ERR_ANSWERS_DIFFER),
        (error_code == ERR_LOGIN_ONLY and _COMBINES.search(active) is not None, ERR_ZERO_COUNTS),
    )
    return first_match(checks, error_code)
