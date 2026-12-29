"""Vocabulary of the champion challenge: its line, blocks, test lists and diagnosis."""

import re

from engines.challenges.shared.rankings import ranking_line
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match
from engines.python_runner.errors import ErrorKind

LINE_CHAMPION = "line_champion"
VARIABLE_CHAMPION = "champion"
PRINT_LINE = 'print(f"1st place: {champion}")'
PRINTED_CHAMPION = "1st place: {name}"

CASE_TODAY = "today"
CASE_YESTERDAY = "yesterday"
CASE_MONDAY = "monday"

# Players in ranking order. Today's list has only the two of the scene: the third name is the end of the episode.
RANKINGS: dict[str, tuple[str, ...]] = {
    CASE_TODAY: ("CometaRuim", "Kaiten9"),
    CASE_YESTERDAY: ("PandaZen", "Luna99", "MrBolt", "Kiki"),
    CASE_MONDAY: ("Tempura", "Foxy", "Nori"),
}
CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (ranking_line(names),), PRINTED_CHAMPION.format(name=names[0]))
    for case_id, names in RANKINGS.items()
)

BLOCK_ONE = "one"
BLOCK_LAST = "last"
BLOCK_PARENTHESES = "parentheses"
BLOCK_ZERO = "zero"
BLOCK_FIXED = "fixed"

BLOCK_CODE: dict[str, str] = {
    BLOCK_ONE: "champion = top_players[1]",
    BLOCK_LAST: "champion = top_players[-1]",
    BLOCK_PARENTHESES: "champion = top_players(0)",
    BLOCK_ZERO: "champion = top_players[0]",
    BLOCK_FIXED: 'champion = "CometaRuim"',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_CHAMPION, "", "", BLOCK_CODE[BLOCK_ONE], BLOCK_ONE, tuple(BLOCK_CODE)),
)

ERR_SECOND = "SECOND"
ERR_LAST = "LAST"
ERR_FIXED_NAME = "FIXED_NAME"
ERR_WHOLE_LIST = "WHOLE_LIST"
ERR_OTHER_PLAYER = "OTHER_PLAYER"
ERR_PARENTHESES = "PARENTHESES"
ERR_NOT_A_NUMBER = "NOT_A_NUMBER"
ERR_OUT_OF_LIST = "OUT_OF_LIST"
ERR_NO_CHAMPION = "NO_CHAMPION"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_SECOND: (MENTOR_LIA, EXPR_PANIC),
    ERR_LAST: (MENTOR_LIA, EXPR_GRIN),
    ERR_FIXED_NAME: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_WHOLE_LIST: (MENTOR_LIA, EXPR_PANIC),
    ERR_OTHER_PLAYER: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PARENTHESES: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NOT_A_NUMBER: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_OUT_OF_LIST: (MENTOR_LIA, EXPR_PANIC),
    ERR_NO_CHAMPION: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

_CALLED_LIST = re.compile(r"\btop_players\s*\(")


def _printed(position: int) -> tuple[str, ...]:
    return tuple(PRINTED_CHAMPION.format(name=names[position]) for names in RANKINGS.values())


SECOND_OF_EACH, LAST_OF_EACH = _printed(1), _printed(-1)
WHOLE_LIST_START = PRINTED_CHAMPION.format(name="[")


def _diagnose_python(rows: list[OutputRow], piece: str) -> str:
    """What stopped Python: the wrong brackets, a position that is no number, a door that does not exist."""
    error = next(row.error for row in rows if row.error)
    checks = (
        (_CALLED_LIST.search(piece) is not None, ERR_PARENTHESES),
        (error.kind is ErrorKind.TYPE, ERR_NOT_A_NUMBER),
        (error.kind is ErrorKind.INDEX, ERR_OUT_OF_LIST),
        (error.kind is ErrorKind.NAME and error.detail == VARIABLE_CHAMPION, ERR_NO_CHAMPION),
    )
    return first_match(checks, ERR_PYTHON)


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Who got the crown by mistake, or None when the three lists crowned the right player."""
    if any(row.error for row in rows):
        return _diagnose_python(rows, piece)
    if all(row.status == STATUS_PASS for row in rows):
        return None
    champions = tuple(row.actual or "" for row in rows)
    checks = (
        (champions == SECOND_OF_EACH, ERR_SECOND),
        (champions == LAST_OF_EACH, ERR_LAST),
        (champions[0].startswith(WHOLE_LIST_START), ERR_WHOLE_LIST),
        (len(set(champions)) == 1, ERR_FIXED_NAME),
    )
    return first_match(checks, ERR_OTHER_PLAYER)
