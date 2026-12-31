"""Vocabulary of the podium challenge: its line, blocks, test lists and diagnosis."""

import re

from engines.challenges.shared.rankings import ranking_line
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_PODIUM = "line_podium"
VARIABLE_PODIUM = "podium"
PRINT_LINE = "print(podium)"
PODIUM_SIZE = 3

CASE_FIVE = "five_players"
CASE_FOUR = "four_players"
CASE_THREE = "three_players"

# Lists of other days, in ranking order: today's third name only shows up on the big screen.
RANKINGS: dict[str, tuple[str, ...]] = {
    CASE_FIVE: ("Mochi", "Rex", "Nina", "Tofu", "Boss"),
    CASE_FOUR: ("Kiki", "Momo", "Duke", "Yuki"),
    CASE_THREE: ("Foxy", "Nori", "Bolt"),
}
CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (ranking_line(names),), str(list(names[:PODIUM_SIZE]))) for case_id, names in RANKINGS.items()
)

BLOCK_TWO = "two"
BLOCK_THREE = "three"
BLOCK_FROM_ONE = "from_one"
BLOCK_FOUR = "four"
BLOCK_COMMA = "comma"
BLOCK_ONE_PERSON = "one_person"

BLOCK_CODE: dict[str, str] = {
    BLOCK_TWO: "podium = top_players[0:2]",
    BLOCK_COMMA: "podium = top_players[0, 3]",
    BLOCK_FROM_ONE: "podium = top_players[1:3]",
    BLOCK_FOUR: "podium = top_players[0:4]",
    BLOCK_ONE_PERSON: "podium = top_players[3]",
    BLOCK_THREE: "podium = top_players[0:3]",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_PODIUM, "", "", BLOCK_CODE[BLOCK_TWO], BLOCK_TWO, tuple(BLOCK_CODE)),
)

ERR_STILL_TWO = "STILL_TWO"
ERR_ONE_TOO_MANY = "ONE_TOO_MANY"
ERR_CHAMPION_LEFT_OUT = "CHAMPION_LEFT_OUT"
ERR_WHOLE_LIST = "WHOLE_LIST"
ERR_ONE_PERSON = "ONE_PERSON"
ERR_LIST_DIFFERS = "LIST_DIFFERS"
ERR_COMMA = "COMMA"
ERR_DASH = "DASH"
ERR_PARENTHESES = "PARENTHESES"
ERR_NO_PODIUM = "NO_PODIUM"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_STILL_TWO: (MENTOR_LIA, EXPR_PANIC),
    ERR_ONE_TOO_MANY: (MENTOR_LIA, EXPR_GRIN),
    ERR_CHAMPION_LEFT_OUT: (MENTOR_LIA, EXPR_PANIC),
    ERR_WHOLE_LIST: (MENTOR_LIA, EXPR_GRIN),
    ERR_ONE_PERSON: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_LIST_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_COMMA: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_DASH: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PARENTHESES: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_PODIUM: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

_CALLED_LIST = re.compile(r"\btop_players\s*\(")
_COMMA_INSIDE = re.compile(r"\[\s*\d+\s*,\s*\d+\s*\]")
_DASH_INSIDE = re.compile(r"\[\s*\d+\s*-\s*\d+\s*\]")
LIST_START = "["


def _printed(start: int, stop: int | None) -> tuple[str, ...]:
    return tuple(str(list(names[start:stop])) for names in RANKINGS.values())


# The lists a wrong slice prints, in the order of `RANKINGS` -> the mistake.
ERROR_BY_LISTS: dict[tuple[str, ...], str] = {
    _printed(0, None): ERR_WHOLE_LIST,
    _printed(0, PODIUM_SIZE - 1): ERR_STILL_TWO,
    _printed(0, PODIUM_SIZE + 1): ERR_ONE_TOO_MANY,
    _printed(1, PODIUM_SIZE): ERR_CHAMPION_LEFT_OUT,
    _printed(1, PODIUM_SIZE + 1): ERR_CHAMPION_LEFT_OUT,
}


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Where the slice was cut wrong, or None when the three podiums are complete."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    lists = tuple(row.actual or "" for row in rows)
    checks = (
        (_CALLED_LIST.search(piece) is not None, ERR_PARENTHESES),
        (_COMMA_INSIDE.search(piece) is not None, ERR_COMMA),
        (_DASH_INSIDE.search(piece) is not None, ERR_DASH),
        (error is not None and error.kind is ErrorKind.NAME and error.detail == VARIABLE_PODIUM, ERR_NO_PODIUM),
        (error is not None and error.kind is ErrorKind.INDEX, ERR_ONE_PERSON),
        (error is not None, ERR_PYTHON),
        (not lists[0].startswith(LIST_START), ERR_ONE_PERSON),
    )
    return first_match(checks, ERROR_BY_LISTS.get(lists, ERR_LIST_DIFFERS))
