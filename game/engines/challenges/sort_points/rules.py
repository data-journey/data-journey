"""Vocabulary of the sort-points challenge: the line that puts the points in order, blocks, lists and diagnosis."""

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error

LINE_ORDER = "line_order"
PREFIX = "ranking = "
CLOSING_LINES: tuple[str, ...] = ("print(ranking)",)

CASE_MIXED = "mixed"
CASE_TIE = "tie"
CASE_READY = "ready"

# The points as they arrived. None of them comes from smallest to biggest: `sorted` alone never passes.
POINTS: dict[str, tuple[int, ...]] = {
    CASE_MIXED: (40, 9120, 3, 8450),
    CASE_TIE: (700, 15, 700, 82),
    CASE_READY: (610, 90, 8),
}


def _descending(points: tuple[int, ...]) -> str:
    return str(sorted(points, reverse=True))


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (f"points = {list(points)}",), _descending(points)) for case_id, points in POINTS.items()
)
ARRIVAL = str(list(POINTS[CASE_MIXED]))
ASCENDING = str(sorted(POINTS[CASE_MIXED]))

BLOCK_SORTED = "sorted"
BLOCK_ARRIVAL = "arrival"
BLOCK_NOT_REVERSED = "not_reversed"
BLOCK_REVERSED = "reversed"
BLOCK_BIGGEST = "biggest"

BLOCK_CODE: dict[str, str] = {
    BLOCK_SORTED: "sorted(points)",
    BLOCK_ARRIVAL: "points",
    BLOCK_NOT_REVERSED: "sorted(points, reverse=False)",
    BLOCK_BIGGEST: "max(points)",
    BLOCK_REVERSED: "sorted(points, reverse=True)",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_ORDER, PREFIX, "", BLOCK_CODE[BLOCK_SORTED], BLOCK_SORTED, tuple(BLOCK_CODE)),
)

ERR_NO_ORDER = "NO_ORDER"
ERR_PYTHON = "PYTHON"
ERR_ASCENDING = "ASCENDING"
ERR_ARRIVAL = "ARRIVAL"
ERR_OTHER_LIST = "OTHER_LIST"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_ORDER: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ASCENDING: (MENTOR_YARA, EXPR_SMUG),
    ERR_ARRIVAL: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_OTHER_LIST: (MENTOR_YARA, EXPR_SHOCK),
}


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """What is wrong with the order, or None when every list goes from the biggest to the smallest."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    printed = next(row.actual for row in rows if row.case_id == CASE_MIXED)
    checks = (
        (not code_only(piece).strip(), ERR_NO_ORDER),
        (python_error(rows) is not None, ERR_PYTHON),
        (printed == ASCENDING, ERR_ASCENDING),
        (printed == ARRIVAL, ERR_ARRIVAL),
    )
    return first_match(checks, ERR_OTHER_LIST)
