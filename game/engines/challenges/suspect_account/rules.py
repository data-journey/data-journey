"""Vocabulary of the suspect-account challenge: a class that starts from another one, blocks and diagnosis."""

from engines.challenges.shared.chapter_02 import (
    PLAYER_FILE,
    PLAYER_IMPORT,
    PLAYER_SOURCE,
    SUSPECT_REASON,
    suspect_line,
)
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match, is_blank, python_error
from engines.python_runner.errors import ErrorKind

LINE_CLASS = "line_class"
PREFIX = "class SuspectAccount"
SUFFIX = ":"
NOTE_LINE = "# player.py: class Player has name, days and came_back()"
CLOSING_LINES: tuple[str, ...] = (
    "    def add_reason(self, reason):",
    "        self.reason = reason",
    "account = SuspectAccount(row[0], row[1])",
    f'account.add_reason("{SUSPECT_REASON}")',
    'print(f"{account.name}: {account.came_back()}, {account.reason}")',
)

CASE_NIGHT = "night"
CASE_OTHER_NIGHT = "other_night"
CASE_INNOCENT = "innocent"


def _case(case_id: str, name: str, days: int) -> FileCase:
    return FileCase(
        case_id,
        (NOTE_LINE, PLAYER_IMPORT, f'row = ["{name}", {days}]'),
        suspect_line(name, days),
        files=((PLAYER_FILE, PLAYER_SOURCE),),
    )


CASES: tuple[FileCase, ...] = (
    _case(CASE_NIGHT, "x7", 1),
    _case(CASE_OTHER_NIGHT, "q2", 1),
    _case(CASE_INNOCENT, "Ana", 3),
)

BLOCK_LOOSE = "loose"
BLOCK_FILE = "file"
BLOCK_EMPTY = "empty"
BLOCK_ITSELF = "itself"
BLOCK_MOTHER = "mother"
BLOCK_NOTHING = "nothing"

BLOCK_CODE: dict[str, str] = {
    BLOCK_LOOSE: " Player",
    BLOCK_FILE: "(player)",
    BLOCK_EMPTY: "()",
    BLOCK_ITSELF: "(SuspectAccount)",
    BLOCK_MOTHER: "(Player)",
    BLOCK_NOTHING: "",
}

SLOTS: tuple[PieceSlot, ...] = (PieceSlot(LINE_CLASS, PREFIX, SUFFIX, "", BLOCK_NOTHING, tuple(BLOCK_CODE)),)

ERR_NO_MOTHER = "NO_MOTHER"
ERR_NO_PARENTHESES = "NO_PARENTHESES"
ERR_WRONG_NAME = "WRONG_NAME"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_MOTHER: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_PARENTHESES: (MENTOR_LIA, EXPR_GRIN),
    ERR_WRONG_NAME: (MENTOR_LIA, EXPR_PANIC),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}
PARENTHESES = "()"


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Why the new card was born without the old one's things, or None when it has them all."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    written = "".join(piece.split())
    checks = (
        (is_blank(piece) or written.partition("#")[0] == PARENTHESES, ERR_NO_MOTHER),
        (not written.startswith(PARENTHESES[0]), ERR_NO_PARENTHESES),
        (error is not None and error.kind is ErrorKind.NAME, ERR_WRONG_NAME),
    )
    return first_match(checks, ERR_PYTHON)
