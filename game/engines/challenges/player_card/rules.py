"""Vocabulary of the player-card challenge: its line, blocks, test cards and diagnosis."""

import re

from engines.challenges.shared.chapter_01 import BARE_MATCHES_KEY
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_MATCHES = "line_matches"
VARIABLE_MATCHES = "matches"
PRINT_LINE = "print(f\"{player['name']}: level {player['level']}, {matches} matches\")"
PRINTED_CARD = "{name}: level {level}, {matches} matches"

CASE_KIKO = "kiko"
CASE_ZECA = "zeca"
CASE_TWIN = "twin"

# (name, level, matches). Kiko is the card of the scene; the twin has the 0 matches of the end of the episode.
CARDS: dict[str, tuple[str, int, int]] = {
    CASE_KIKO: ("Kiko", 14, 3),
    CASE_ZECA: ("Zeca", 22, 41),
    CASE_TWIN: ("StarLuna_01", 1, 0),
}


def card_line(name: str, level: int, matches: int) -> str:
    """`player = {"name": "Kiko", "level": 14, "matches": 3}`: one card, the way the player writes it."""
    return f'player = {{"name": "{name}", "level": {level}, "matches": {matches}}}'


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (card_line(*card),), PRINTED_CARD.format(name=card[0], level=card[1], matches=card[2]))
    for case_id, card in CARDS.items()
)

BLOCK_POSITION = "position"
BLOCK_NO_QUOTES = "no_quotes"
BLOCK_OTHER_KEY = "other_key"
BLOCK_LEVEL = "level"
BLOCK_FIXED = "fixed"
BLOCK_KEY = "key"

BLOCK_CODE: dict[str, str] = {
    BLOCK_POSITION: "matches = player[2]",
    BLOCK_NO_QUOTES: "matches = player[matches]",
    BLOCK_OTHER_KEY: 'matches = player["match"]',
    BLOCK_LEVEL: 'matches = player["level"]',
    BLOCK_FIXED: "matches = 3",
    BLOCK_KEY: 'matches = player["matches"]',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_MATCHES, "", "", BLOCK_CODE[BLOCK_POSITION], BLOCK_POSITION, tuple(BLOCK_CODE)),
)

ERR_BY_POSITION = "BY_POSITION"
ERR_KEY_WITHOUT_QUOTES = "KEY_WITHOUT_QUOTES"
ERR_NO_SUCH_KEY = "NO_SUCH_KEY"
ERR_OTHER_FIELD = "OTHER_FIELD"
ERR_FIXED_NUMBER = "FIXED_NUMBER"
ERR_NO_MATCHES = "NO_MATCHES"
ERR_EXTRA_SPACE = "EXTRA_SPACE"
ERR_CARD_DIFFERS = "CARD_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BY_POSITION: (MENTOR_LIA, EXPR_GRIN),
    ERR_KEY_WITHOUT_QUOTES: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_SUCH_KEY: (MENTOR_LIA, EXPR_PANIC),
    ERR_OTHER_FIELD: (MENTOR_LIA, EXPR_GRIN),
    ERR_FIXED_NUMBER: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_MATCHES: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_EXTRA_SPACE: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_CARD_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

_KEY_IS_A_NUMBER = re.compile(r"^-?\d+$")


def _printed(field: int) -> tuple[str, ...]:
    """What the cards print when `matches` holds the field at `field` (0 name, 1 level, 2 matches)."""
    return tuple(PRINTED_CARD.format(name=card[0], level=card[1], matches=card[field]) for card in CARDS.values())


LEVEL_IN_PLACE = _printed(1)


def _diagnose_python(rows: list[OutputRow], piece: str) -> str:
    """What stopped Python: a number for a key, a key without quotes, a drawer that does not exist."""
    error = python_error(rows)
    is_key_error = error.kind is ErrorKind.KEY
    is_missing_matches = error.kind is ErrorKind.NAME and error.detail == VARIABLE_MATCHES
    checks = (
        (is_key_error and _KEY_IS_A_NUMBER.match(error.detail) is not None, ERR_BY_POSITION),
        (is_key_error, ERR_NO_SUCH_KEY),
        (is_missing_matches and BARE_MATCHES_KEY.search(code_only(piece)) is not None, ERR_KEY_WITHOUT_QUOTES),
        (is_missing_matches, ERR_NO_MATCHES),
        (error.kind is ErrorKind.SYNTAX_INDENT, ERR_EXTRA_SPACE),
    )
    return first_match(checks, ERR_PYTHON)


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Which drawer was opened by mistake, or None when the three cards print their own matches."""
    if python_error(rows) is not None:
        return _diagnose_python(rows, piece)
    if all(row.status == STATUS_PASS for row in rows):
        return None
    printed = tuple(row.actual or "" for row in rows)
    checks = (
        (printed == LEVEL_IN_PLACE, ERR_OTHER_FIELD),
        (any(row.status == STATUS_PASS for row in rows), ERR_FIXED_NUMBER),
    )
    return first_match(checks, ERR_CARD_DIFFERS)
