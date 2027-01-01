"""Vocabulary of the collect-ids challenge: the comprehension that keeps one field, blocks, cards and diagnosis."""

import re

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error

LINE_IDS = "line_ids"
PREFIX = "ids = "
CLOSING_LINES: tuple[str, ...] = ("print(ids)",)
FOR_WORD = re.compile(r"\bfor\b")
LIST_START = "["

CASE_TODAY = "today"
CASE_YESTERDAY = "yesterday"
CASE_FRIDAY = "friday"

Card = tuple[str, int]
# (id, points), one card for each match: in the first case the same player appears twice, as challenge B will show.
CARDS: dict[str, tuple[Card, ...]] = {
    CASE_TODAY: (("P12", 8450), ("P31", 9120), ("P12", 300), ("P04", 40)),
    CASE_YESTERDAY: (("P25", 8790), ("P08", 15), ("P40", 8450), ("P19", 3)),
    CASE_FRIDAY: (("P02", 700), ("P27", 260), ("P11", 82), ("P30", 50)),
}
CARDS_PER_LINE = 2


def _file_lines(cards: tuple[Card, ...]) -> tuple[str, ...]:
    items = [f'{{"id": "{player_id}", "points": {points}}},' for player_id, points in cards]
    starts = range(0, len(items), CARDS_PER_LINE)
    return ("players = [", *("    " + " ".join(items[start : start + CARDS_PER_LINE]) for start in starts), "]")


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, _file_lines(cards), str([player_id for player_id, _points in cards]))
    for case_id, cards in CARDS.items()
)
WHOLE_CARDS = str([{"id": player_id, "points": points} for player_id, points in CARDS[CASE_TODAY]])

BLOCK_ONE_FIELD = "one_field"
BLOCK_WHOLE_CARD = "whole_card"
BLOCK_POINTS = "points"
BLOCK_IDS = "ids"
BLOCK_PLAYERS = "players"

BLOCK_CODE: dict[str, str] = {
    BLOCK_ONE_FIELD: 'player["id"]',
    BLOCK_WHOLE_CARD: "[player for player in players]",
    BLOCK_POINTS: '[player["points"] for player in players]',
    BLOCK_IDS: '[player["id"] for player in players]',
    BLOCK_PLAYERS: "players",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_IDS, PREFIX, "", BLOCK_CODE[BLOCK_PLAYERS], BLOCK_PLAYERS, tuple(BLOCK_CODE)),
)

ERR_NO_LIST = "NO_LIST"
ERR_WHOLE_CARDS = "WHOLE_CARDS"
ERR_NO_FOR = "NO_FOR"
ERR_NO_BRACKETS = "NO_BRACKETS"
ERR_PYTHON = "PYTHON"
ERR_OTHER_LIST = "OTHER_LIST"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_LIST: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_WHOLE_CARDS: (MENTOR_LIA, EXPR_PANIC),
    ERR_NO_FOR: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_BRACKETS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_OTHER_LIST: (MENTOR_LIA, EXPR_GRIN),
}


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Why Íris would refuse the list, or None when it has the id of every card, in the same order."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    code = code_only(piece).strip()
    has_for = FOR_WORD.search(code) is not None
    printed = next(row.actual for row in rows if row.case_id == CASE_TODAY)
    checks = (
        (not code, ERR_NO_LIST),
        (printed == WHOLE_CARDS, ERR_WHOLE_CARDS),
        (not has_for, ERR_NO_FOR),
        (not code.startswith(LIST_START), ERR_NO_BRACKETS),
        (python_error(rows) is not None, ERR_PYTHON),
    )
    return first_match(checks, ERR_OTHER_LIST)
