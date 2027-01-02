"""Vocabulary of the player-mould challenge: keep each piece of data inside the card, blocks and diagnosis."""

import re

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match, is_blank, python_error
from engines.python_runner.errors import ErrorKind

LINE_LEVEL = "line_level"
LINE_COUNTRY = "line_country"
INDENT = "        "
LINES_ABOVE: tuple[str, ...] = (
    "class Player:",
    "    def __init__(self, name, level, country, created_at):",
    "        self.name = name",
)
CLOSING_LINES: tuple[str, ...] = (
    "        self.created_at = created_at",
    "player = Player(row[0], row[1], row[2], row[3])",
    'print(f"{player.name}, {player.level}, {player.country}")',
)

CASE_ANA = "ana"
CASE_ZECA = "zeca"
CASE_KING = "king"


def _case(case_id: str, name: str, level: int, country: str, created_at: str) -> FileCase:
    return FileCase(
        case_id, (f'row = ["{name}", {level}, "{country}", "{created_at}"]',), f"{name}, {level}, {country}"
    )


CASES: tuple[FileCase, ...] = (
    _case(CASE_ANA, "Ana", 12, "Peru", "2026-03-10"),
    _case(CASE_ZECA, "ZecaPudim", 42, "Brazil", "2025-05-06"),
    _case(CASE_KING, "Rei, o Breve", 7, "Portugal", "2026-03-11"),
)
SWAPPED = "Ana, Peru, 12"

BLOCK_SELF_LEVEL = "self_level"
BLOCK_KEEP_LEVEL = "keep_level"
BLOCK_LEVEL_BACKWARDS = "level_backwards"
BLOCK_LEVEL = "level"
BLOCK_COUNTRY_BACKWARDS = "country_backwards"
BLOCK_COUNTRY_IN_LEVEL = "country_in_level"
BLOCK_ALWAYS_PERU = "always_peru"
BLOCK_KEEP_COUNTRY = "keep_country"
BLOCK_COUNTRY = "country"

BLOCK_CODE: dict[str, str] = {
    BLOCK_SELF_LEVEL: "self = level",
    BLOCK_KEEP_LEVEL: "self.level = level",
    BLOCK_LEVEL_BACKWARDS: "level = self.level",
    BLOCK_LEVEL: "level = level",
    BLOCK_COUNTRY_BACKWARDS: "country = self.country",
    BLOCK_COUNTRY_IN_LEVEL: "self.level = country",
    BLOCK_ALWAYS_PERU: 'self.country = "Peru"',
    BLOCK_KEEP_COUNTRY: "self.country = country",
    BLOCK_COUNTRY: "country = country",
}
# The right block of each line sits at a different position: picking the same position blindly never passes.
LEVEL_BLOCKS: tuple[str, ...] = (BLOCK_SELF_LEVEL, BLOCK_KEEP_LEVEL, BLOCK_LEVEL_BACKWARDS, BLOCK_LEVEL)
COUNTRY_BLOCKS: tuple[str, ...] = (
    *(BLOCK_COUNTRY_BACKWARDS, BLOCK_COUNTRY_IN_LEVEL, BLOCK_ALWAYS_PERU),
    *(BLOCK_KEEP_COUNTRY, BLOCK_COUNTRY),
)

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_LEVEL, INDENT, "", BLOCK_CODE[BLOCK_LEVEL], BLOCK_LEVEL, LEVEL_BLOCKS, lines_above=LINES_ABOVE),
    PieceSlot(LINE_COUNTRY, INDENT, "", BLOCK_CODE[BLOCK_COUNTRY], BLOCK_COUNTRY, COUNTRY_BLOCKS),
)

ERR_BLANK = "BLANK"
ERR_SELF_LOST = "SELF_LOST"
ERR_BACKWARDS = "BACKWARDS"
ERR_NOT_KEPT = "NOT_KEPT"
ERR_OTHER_DRAWER = "OTHER_DRAWER"
ERR_PYTHON = "PYTHON"
ERR_SWAPPED = "SWAPPED"
ERR_SAME_FOR_ALL = "SAME_FOR_ALL"
ERR_OTHER_CARD = "OTHER_CARD"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BLANK: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_SELF_LOST: (MENTOR_LIA, EXPR_PANIC),
    ERR_BACKWARDS: (MENTOR_LIA, EXPR_GRIN),
    ERR_NOT_KEPT: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_OTHER_DRAWER: (MENTOR_LIA, EXPR_PANIC),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_SWAPPED: (MENTOR_LIA, EXPR_PANIC),
    ERR_SAME_FOR_ALL: (MENTOR_LIA, EXPR_GRIN),
    ERR_OTHER_CARD: (MENTOR_LIA, EXPR_PANIC),
}

_REPLACES_SELF = re.compile(r"^\s*self\s*=(?!=)")
_KEEPS_IN_SELF = re.compile(r"^\s*self\.\w+\s*=(?!=)")
_READS_FROM_SELF = re.compile(r"=\s*self\.")


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
    """What the card failed to keep, or None when each player carries their own data."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    first = next(row for row in rows if row.case_id == CASE_ANA)
    is_missing = error is not None and error.kind is ErrorKind.ATTRIBUTE
    checks = (
        (any(is_blank(piece) for piece in pieces), ERR_BLANK),
        (any(_REPLACES_SELF.search(piece) for piece in pieces), ERR_SELF_LOST),
        (any(_READS_FROM_SELF.search(piece) for piece in pieces), ERR_BACKWARDS),
        (is_missing and all(_KEEPS_IN_SELF.search(piece) for piece in pieces), ERR_OTHER_DRAWER),
        (is_missing, ERR_NOT_KEPT),
        (error is not None, ERR_PYTHON),
        (first.actual == SWAPPED, ERR_SWAPPED),
        (first.status == STATUS_PASS, ERR_SAME_FOR_ALL),
    )
    return first_match(checks, ERR_OTHER_CARD)
