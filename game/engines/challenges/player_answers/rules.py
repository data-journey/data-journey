"""Vocabulary of the player-answers challenge: a method that reads the card's own data, blocks and diagnosis."""

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_RETURN = "line_return"
PREFIX = "        return "
LINES_ABOVE: tuple[str, ...] = (
    "class Player:",
    "    def __init__(self, days):",
    "        self.days = days",
    "    def came_back(self):",
)
CLOSING_LINES: tuple[str, ...] = ("print([Player(days).came_back() for days in week])",)

CASE_MIXED = "mixed"
CASE_ONE_DAY = "one_day"
CASE_FAITHFUL = "faithful"

WEEKS: dict[str, list[int]] = {CASE_MIXED: [2, 1, 5], CASE_ONE_DAY: [1, 1], CASE_FAITHFUL: [3, 7]}

CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (f"week = {week}",), str([days > 1 for days in week])) for case_id, week in WEEKS.items()
)
ONLY_NUMBERS = str(WEEKS[CASE_MIXED])
EVERYONE = str([True, True, True])
BACKWARDS = str([False, True, False])

BLOCK_NUMBER = "number"
BLOCK_MOULD = "mould"
BLOCK_CARD = "card"
BLOCK_OWN_DAYS = "own_days"
BLOCK_BACKWARDS = "backwards"
BLOCK_LOOSE = "loose"

BLOCK_CODE: dict[str, str] = {
    BLOCK_NUMBER: "self.days",
    BLOCK_MOULD: "Player.days > 1",
    BLOCK_CARD: "self > 1",
    BLOCK_OWN_DAYS: "self.days > 1",
    BLOCK_BACKWARDS: "self.days == 1",
    BLOCK_LOOSE: "days > 1",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        LINE_RETURN, PREFIX, "", BLOCK_CODE[BLOCK_LOOSE], BLOCK_LOOSE, tuple(BLOCK_CODE), lines_above=LINES_ABOVE
    ),
)

ERR_BLANK = "BLANK"
ERR_NO_SELF = "NO_SELF"
ERR_ASKED_THE_MOULD = "ASKED_THE_MOULD"
ERR_WHOLE_CARD = "WHOLE_CARD"
ERR_PYTHON = "PYTHON"
ERR_ONLY_NUMBER = "ONLY_NUMBER"
ERR_EVERYONE = "EVERYONE"
ERR_BACKWARDS = "BACKWARDS"
ERR_OTHER_ANSWER = "OTHER_ANSWER"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BLANK: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_SELF: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ASKED_THE_MOULD: (MENTOR_YARA, EXPR_SMUG),
    ERR_WHOLE_CARD: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ONLY_NUMBER: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_EVERYONE: (MENTOR_YARA, EXPR_SHOCK),
    ERR_BACKWARDS: (MENTOR_YARA, EXPR_SMUG),
    ERR_OTHER_ANSWER: (MENTOR_YARA, EXPR_SHOCK),
}

ERROR_OF_KIND: dict[ErrorKind, str] = {
    ErrorKind.NAME: ERR_NO_SELF,
    ErrorKind.ATTRIBUTE: ERR_ASKED_THE_MOULD,
    ErrorKind.TYPE: ERR_WHOLE_CARD,
}


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """What the card answered wrong, or None when each one tells if that player came back."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    printed = next(row.actual for row in rows if row.case_id == CASE_MIXED)
    checks = (
        (not code_only(piece).strip(), ERR_BLANK),
        (error is not None, ERROR_OF_KIND.get(error.kind, ERR_PYTHON) if error else ERR_PYTHON),
        (printed == ONLY_NUMBERS, ERR_ONLY_NUMBER),
        (printed == EVERYONE, ERR_EVERYONE),
        (printed == BACKWARDS, ERR_BACKWARDS),
    )
    return first_match(checks, ERR_OTHER_ANSWER)
