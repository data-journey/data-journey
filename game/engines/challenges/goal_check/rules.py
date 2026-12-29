"""Vocabulary of the goal challenge: its line, blocks, test days and diagnosis."""

import re

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match

LINE_GOAL = "line_goal"
PRINT_LINE = 'print(f"goal_reached = {goal_reached}")'
PRINTED_ANSWER = "goal_reached = {answer}"

GOAL = 500
CASE_TODAY = "today"
CASE_EXACT = "exact"
CASE_ABOVE = "above"

# Totals tested against the same goal. The first one is today's, from challenge 1.3 A.
TOTALS: dict[str, int] = {CASE_TODAY: 350, CASE_EXACT: GOAL, CASE_ABOVE: 620}

CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (f"total = {total}", f"goal = {GOAL}"), PRINTED_ANSWER.format(answer=total >= GOAL))
    for case_id, total in TOTALS.items()
)

BLOCK_DEPENDS = "depends"
BLOCK_EQUAL = "equal"
BLOCK_ABOVE = "above"
BLOCK_AT_LEAST = "at_least"
BLOCK_AT_MOST = "at_most"

BLOCK_CODE: dict[str, str] = {
    BLOCK_DEPENDS: '"depends"',
    BLOCK_EQUAL: "total == goal",
    BLOCK_ABOVE: "total > goal",
    BLOCK_AT_MOST: "total <= goal",
    BLOCK_AT_LEAST: "total >= goal",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        line_id=LINE_GOAL,
        prefix="goal_reached = ",
        suffix="",
        starter=BLOCK_CODE[BLOCK_DEPENDS],
        starter_block=BLOCK_DEPENDS,
        blocks=tuple(BLOCK_CODE),
    ),
)

ERR_DEPENDS = "DEPENDS"
ERR_EXACT_MISSED = "EXACT_MISSED"
ERR_ONLY_EXACT = "ONLY_EXACT"
ERR_REVERSED = "REVERSED"
ERR_NOT_EQUAL = "NOT_EQUAL"
ERR_FIXED_ANSWER = "FIXED_ANSWER"
ERR_SINGLE_EQUAL = "SINGLE_EQUAL"
ERR_SWAPPED_SYMBOL = "SWAPPED_SYMBOL"
ERR_NOT_YES_OR_NO = "NOT_YES_OR_NO"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_DEPENDS: (MENTOR_YARA, EXPR_SMUG),
    ERR_EXACT_MISSED: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ONLY_EXACT: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_REVERSED: (MENTOR_YARA, EXPR_SMUG),
    ERR_NOT_EQUAL: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_FIXED_ANSWER: (MENTOR_YARA, EXPR_SMUG),
    ERR_SINGLE_EQUAL: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_SWAPPED_SYMBOL: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NOT_YES_OR_NO: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
}

_SWAPPED_SYMBOL = re.compile(r"=[<>]")
_SINGLE_EQUAL = re.compile(r"(?<![=<>!])=(?!=)")
YES, NO = (PRINTED_ANSWER.format(answer=answer) for answer in (True, False))
# Answers to (below, exactly, above) the goal -> the comparison the player wrote.
ERROR_BY_ANSWERS: dict[tuple[str, ...], str] = {
    (NO, NO, YES): ERR_EXACT_MISSED,
    (NO, YES, NO): ERR_ONLY_EXACT,
    (YES, YES, NO): ERR_REVERSED,
    (YES, NO, NO): ERR_REVERSED,
    (YES, NO, YES): ERR_NOT_EQUAL,
    (NO, NO, NO): ERR_FIXED_ANSWER,
    (YES, YES, YES): ERR_FIXED_ANSWER,
}


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """The mistake in the comparison, or None when the three days got the right answer."""
    answers = tuple(row.actual or "" for row in rows)
    checks = (
        (_SWAPPED_SYMBOL.search(code_only(piece)) is not None, ERR_SWAPPED_SYMBOL),
        (_SINGLE_EQUAL.search(code_only(piece)) is not None, ERR_SINGLE_EQUAL),
        (any(row.error for row in rows), ERR_PYTHON),
        (piece.strip() == BLOCK_CODE[BLOCK_DEPENDS], ERR_DEPENDS),
    )
    written_mistake = first_match(checks, "")
    if written_mistake:
        return written_mistake
    if all(row.status == STATUS_PASS for row in rows):
        return None
    return ERROR_BY_ANSWERS.get(answers, ERR_NOT_YES_OR_NO)
