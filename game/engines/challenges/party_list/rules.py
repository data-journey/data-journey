"""Vocabulary of the party-list challenge: its two whole lines, blocks, test lists and diagnosis."""

import re

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match
from engines.python_runner.errors import ErrorKind

LINE_EMPTY_LIST = "line_empty_list"
LINE_APPEND = "line_append"
VARIABLE_PLAYED = "played"
METHOD_APPEND = "append"
INDENT = " " * 8
LOOP_LINES: tuple[str, ...] = ("for matches in matches_today:", "    if matches > 0:")
PRINT_LINE = 'print(f"{len(played)} played: {played}")'
PRINTED_PARTY = "{count} played: {played}"

CASE_FIVE_ACCOUNTS = "five_accounts"
CASE_EVERYONE = "everyone"
CASE_NOBODY = "nobody"

# Matches played today, one number per account.
ACCOUNTS: dict[str, tuple[int, ...]] = {
    CASE_FIVE_ACCOUNTS: (3, 0, 12, 0, 1),
    CASE_EVERYONE: (2, 5),
    CASE_NOBODY: (0, 0),
}


def _printed(played: list[int]) -> str:
    return PRINTED_PARTY.format(count=len(played), played=played)


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (f"matches_today = {list(accounts)}",), _printed([matches for matches in accounts if matches]))
    for case_id, accounts in ACCOUNTS.items()
)

BLOCK_BLANK = "blank"
BLOCK_ZERO = "zero"
BLOCK_EMPTY_LIST = "empty_list"
BLOCK_REPLACE = "replace"
BLOCK_ASSIGNED_APPEND = "assigned_append"
BLOCK_APPEND = "append"

EMPTY_LIST_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_ZERO, BLOCK_EMPTY_LIST)
APPEND_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_REPLACE, BLOCK_APPEND, BLOCK_ASSIGNED_APPEND)
BLOCK_CODE: dict[str, str] = {
    BLOCK_BLANK: "",
    BLOCK_ZERO: "played = 0",
    BLOCK_EMPTY_LIST: "played = []",
    BLOCK_REPLACE: "played = [matches]",
    BLOCK_APPEND: "played.append(matches)",
    BLOCK_ASSIGNED_APPEND: "played = played.append(matches)",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_EMPTY_LIST, "", "", "", BLOCK_BLANK, EMPTY_LIST_BLOCKS),
    PieceSlot(LINE_APPEND, INDENT, "", "", BLOCK_BLANK, APPEND_BLOCKS, lines_above=LOOP_LINES),
)

ERR_BOTH_BLANK = "BOTH_BLANK"
ERR_NO_LIST = "NO_LIST"
ERR_NO_APPEND = "NO_APPEND"
ERR_NOT_A_LIST = "NOT_A_LIST"
ERR_STARTS_FULL = "STARTS_FULL"
ERR_ASSIGNED_APPEND = "ASSIGNED_APPEND"
ERR_LOOSE_APPEND = "LOOSE_APPEND"
ERR_SQUARE_APPEND = "SQUARE_APPEND"
ERR_ADDED = "ADDED"
ERR_REPLACED = "REPLACED"
ERR_OTHER_ITEM = "OTHER_ITEM"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BOTH_BLANK: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_LIST: (MENTOR_LIA, EXPR_PANIC),
    ERR_NO_APPEND: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NOT_A_LIST: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_STARTS_FULL: (MENTOR_LIA, EXPR_PANIC),
    ERR_ASSIGNED_APPEND: (MENTOR_LIA, EXPR_PANIC),
    ERR_LOOSE_APPEND: (MENTOR_LIA, EXPR_GRIN),
    ERR_SQUARE_APPEND: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_ADDED: (MENTOR_LIA, EXPR_GRIN),
    ERR_REPLACED: (MENTOR_LIA, EXPR_PANIC),
    ERR_OTHER_ITEM: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

_ASSIGNED_APPEND = re.compile(r"=.*\.\s*append\s*\(")
_SQUARE_APPEND = re.compile(r"\.\s*append\s*\[")
_ADDS_TO_LIST = re.compile(r"\bplayed\s*\+")
_REPLACES_LIST = re.compile(r"^\s*played\s*=(?!=)")
_FULL_LIST = re.compile(r"^\s*played\s*=\s*(\[\s*[^\]\s]|matches_today)")
_CREATES_OTHER_THING = re.compile(r"^\s*played\s*=(?!=)\s*[^\s\[lm]")


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
    """What kept the party list wrong, or None when the three parties are right."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    creation, addition = (piece.strip() for piece in pieces)
    error = next((row.error for row in rows if row.error), None)
    missing_name = error.detail if error is not None and error.kind is ErrorKind.NAME else ""
    checks = (
        (not creation and not addition, ERR_BOTH_BLANK),
        (not addition, ERR_NO_APPEND),
        (_ASSIGNED_APPEND.search(addition) is not None, ERR_ASSIGNED_APPEND),
        (missing_name == METHOD_APPEND, ERR_LOOSE_APPEND),
        (_SQUARE_APPEND.search(addition) is not None, ERR_SQUARE_APPEND),
        (_REPLACES_LIST.search(addition) is not None and _ADDS_TO_LIST.search(addition) is None, ERR_REPLACED),
        (missing_name == VARIABLE_PLAYED, ERR_NO_LIST),
        (_CREATES_OTHER_THING.search(creation) is not None, ERR_NOT_A_LIST),
        (_ADDS_TO_LIST.search(addition) is not None, ERR_ADDED),
        (_FULL_LIST.search(creation) is not None, ERR_STARTS_FULL),
        (error is not None, ERR_PYTHON),
    )
    return first_match(checks, ERR_OTHER_ITEM)
