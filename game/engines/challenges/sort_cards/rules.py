"""Vocabulary of the sort-cards challenge: the `key` of `sorted`, blocks, cards and diagnosis.

The cards carry an id instead of a name: in the scene, a sticky note covers the names until the rule is ready.
"""

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_KEY = "line_key"
# One request per line: with the `lambda` typed, the whole call would not fit the width of the editor.
LINES_ABOVE: tuple[str, ...] = ("ranking = sorted(", "    players,")
PREFIX = "    key="
SUFFIX = ","
CLOSING_LINES: tuple[str, ...] = ("    reverse=True,", ")", "for player in ranking:", '    print(player["id"])')
LAMBDA_WORD = "lambda"

CASE_TIE = "tie"
CASE_NO_TIE = "no_tie"
CASE_ALL_EQUAL = "all_equal"

Card = tuple[str, int]
# (id, points), in order of arrival. In the tie of the third place, the smaller id arrived first.
# Five cards each: an error points at the same line in all of them.
CARDS: dict[str, tuple[Card, ...]] = {
    CASE_TIE: (("P04", 40), ("P12", 8450), ("P31", 9120), ("P25", 8790), ("P40", 8450)),
    CASE_NO_TIE: (("P08", 15), ("P02", 700), ("P19", 3), ("P11", 82), ("P27", 260)),
    CASE_ALL_EQUAL: (("P05", 50), ("P30", 50), ("P17", 50), ("P21", 50), ("P09", 50)),
}
CARDS_PER_LINE = 2


def _file_lines(cards: tuple[Card, ...]) -> tuple[str, ...]:
    items = [f'{{"id": "{player_id}", "points": {points}}},' for player_id, points in cards]
    starts = range(0, len(items), CARDS_PER_LINE)
    return ("players = [", *("    " + " ".join(items[start : start + CARDS_PER_LINE]) for start in starts), "]")


def _points(card: Card) -> int:
    return card[1]


def _printed(cards: list[Card]) -> str:
    return "\n".join(player_id for player_id, _points_won in cards)


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, _file_lines(cards), _printed(sorted(cards, key=_points, reverse=True)))
    for case_id, cards in CARDS.items()
)
NOT_ORDERED = _printed(list(CARDS[CASE_NO_TIE]))
UPSIDE_DOWN = _printed(sorted(CARDS[CASE_NO_TIE], key=_points))

BLOCK_TEXT = "text"
BLOCK_WHOLE_CARD = "whole_card"
BLOCK_ID = "id"
BLOCK_ONLY_FIELD = "only_field"
BLOCK_ONLY_WORD = "only_word"
BLOCK_POINTS = "points"

BLOCK_CODE: dict[str, str] = {
    BLOCK_TEXT: '"points"',
    BLOCK_WHOLE_CARD: "lambda player: player",
    BLOCK_ID: 'lambda player: player["id"]',
    BLOCK_ONLY_FIELD: 'player["points"]',
    BLOCK_ONLY_WORD: 'lambda player: "points"',
    BLOCK_POINTS: 'lambda player: player["points"]',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_KEY, PREFIX, SUFFIX, BLOCK_CODE[BLOCK_TEXT], BLOCK_TEXT, tuple(BLOCK_CODE), lines_above=LINES_ABOVE),
)

ERR_NO_KEY = "NO_KEY"
ERR_TEXT_KEY = "TEXT_KEY"
ERR_NO_LAMBDA = "NO_LAMBDA"
ERR_WHOLE_CARD = "WHOLE_CARD"
ERR_PYTHON = "PYTHON"
ERR_NOT_ORDERED = "NOT_ORDERED"
ERR_UPSIDE_DOWN = "UPSIDE_DOWN"
ERR_TIE_BROKEN = "TIE_BROKEN"
ERR_OTHER_FIELD = "OTHER_FIELD"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_KEY: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_TEXT_KEY: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_LAMBDA: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_WHOLE_CARD: (MENTOR_LIA, EXPR_PANIC),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NOT_ORDERED: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_UPSIDE_DOWN: (MENTOR_LIA, EXPR_GRIN),
    ERR_TIE_BROKEN: (MENTOR_LIA, EXPR_PANIC),
    ERR_OTHER_FIELD: (MENTOR_LIA, EXPR_GRIN),
}


def _diagnose_error(kind: ErrorKind, piece: str) -> str:
    """Python stopped: is the little function missing, or does it hand over something `sorted` cannot compare?"""
    code = code_only(piece).strip()
    has_lambda = LAMBDA_WORD in code
    checks = (
        (not piece.strip() or piece.strip().startswith("#"), ERR_NO_KEY),
        (not code, ERR_TEXT_KEY),
        (not has_lambda, ERR_NO_LAMBDA),
        (kind is ErrorKind.TYPE, ERR_WHOLE_CARD),
    )
    return first_match(checks, ERR_PYTHON)


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Why the cards are not in the order of the rule, or None when points and arrival decide everything."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    if error is not None:
        return _diagnose_error(error.kind, piece)
    no_tie = next(row for row in rows if row.case_id == CASE_NO_TIE)
    checks = (
        (no_tie.status == STATUS_PASS, ERR_TIE_BROKEN),
        (no_tie.actual == NOT_ORDERED, ERR_NOT_ORDERED),
        (no_tie.actual == UPSIDE_DOWN, ERR_UPSIDE_DOWN),
    )
    return first_match(checks, ERR_OTHER_FIELD)
