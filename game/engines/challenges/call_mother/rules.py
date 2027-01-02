"""Vocabulary of the call-mother challenge: `super().__init__` fills the first class's part, blocks and diagnosis."""

import re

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
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, is_blank, python_error
from engines.python_runner.errors import ErrorKind

LINE_SUPER = "line_super"
NEXT_ATTRIBUTE = "reason"
INDENT = "        "
NOTE_LINE = "# player.py: in Player, __init__(self, name, days) cleans the name"
LINES_ABOVE: tuple[str, ...] = ("class SuspectAccount(Player):", "    def __init__(self, name, days, reason):")
CLOSING_LINES: tuple[str, ...] = (
    "        self.reason = reason",
    f'account = SuspectAccount(row[0], row[1], "{SUSPECT_REASON}")',
    'print(f"{account.name}: {account.came_back()}, {account.reason}")',
)

CASE_NIGHT = "night"
CASE_SPACES = "spaces"
CASE_INNOCENT = "innocent"


# The mother keeps the days in another drawer: who calls her follows the change, who copied her lines breaks.
CHANGED_SOURCE = PLAYER_SOURCE.replace("self.days", "self.days_played")


def _case(case_id: str, name: str, days: int, source: str = PLAYER_SOURCE) -> FileCase:
    return FileCase(
        case_id,
        (NOTE_LINE, PLAYER_IMPORT, f'row = ["{name}", {days}]'),
        suspect_line(name, days),
        files=((PLAYER_FILE, source),),
    )


# The name with spaces tells a copy of the two lines from a real call: only `Player` cleans it.
CASES: tuple[FileCase, ...] = (
    _case(CASE_NIGHT, "x7", 0),
    _case(CASE_SPACES, "  q2 ", 0),
    _case(CASE_INNOCENT, "Ana", 3, CHANGED_SOURCE),
)

BLOCK_EMPTY_CALL = "empty_call"
BLOCK_ANOTHER_CARD = "another_card"
BLOCK_CALL = "call"
BLOCK_COPY = "copy"
BLOCK_ONLY_SUPER = "only_super"
BLOCK_BLANK = "blank"

BLOCK_CODE: dict[str, str] = {
    BLOCK_EMPTY_CALL: "super().__init__()",
    BLOCK_ANOTHER_CARD: "Player(name, days)",
    BLOCK_COPY: "self.name = name",
    BLOCK_ONLY_SUPER: "super()",
    BLOCK_CALL: "super().__init__(name, days)",
    BLOCK_BLANK: "",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_SUPER, INDENT, "", "", BLOCK_BLANK, tuple(BLOCK_CODE), lines_above=LINES_ABOVE),
)

ERR_NOT_CALLED = "NOT_CALLED"
ERR_COPIED = "COPIED"
ERR_ANOTHER_CARD = "ANOTHER_CARD"
ERR_ONLY_SUPER = "ONLY_SUPER"
ERR_WRONG_DATA = "WRONG_DATA"
ERR_PYTHON = "PYTHON"
ERR_OTHER_CARD = "OTHER_CARD"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NOT_CALLED: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_COPIED: (MENTOR_LIA, EXPR_PANIC),
    ERR_ANOTHER_CARD: (MENTOR_LIA, EXPR_GRIN),
    ERR_ONLY_SUPER: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_WRONG_DATA: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_OTHER_CARD: (MENTOR_LIA, EXPR_PANIC),
}

_KEEPS_IT_HERE = re.compile(r"\bself\.\w+\s*=")
_MAKES_A_PLAYER = re.compile(r"\bPlayer\b")
_CALLS_BIRTH = re.compile(r"super\(\)\s*\.\s*__init__\s*\(")
_ONLY_SUPER = re.compile(r"^\s*super\b(?!.*__init__\s*\()")


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Why the mother's part is missing, or None when the card has name, days and reason."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    code = code_only(piece)
    error = python_error(rows)
    kinds = (ErrorKind.ARGUMENTS, ErrorKind.TYPE, ErrorKind.ATTRIBUTE)
    # Without `reason` the call was right: something after it, such as a `return`, skipped the next line.
    is_wrong_data = error is not None and error.kind in kinds and error.detail != NEXT_ATTRIBUTE
    checks = (
        (is_blank(piece), ERR_NOT_CALLED),
        (_KEEPS_IT_HERE.search(code) is not None and not _CALLS_BIRTH.search(code), ERR_COPIED),
        (_MAKES_A_PLAYER.search(piece) is not None, ERR_ANOTHER_CARD),
        (_ONLY_SUPER.search(piece) is not None, ERR_ONLY_SUPER),
        (_CALLS_BIRTH.search(code) is not None and is_wrong_data, ERR_WRONG_DATA),
        (error is not None, ERR_PYTHON),
    )
    return first_match(checks, ERR_OTHER_CARD)
