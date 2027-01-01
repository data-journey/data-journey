"""Vocabulary of the unique-ids challenge: the `set` that drops repeated ids, blocks, lists and diagnosis.

A `set` has no order of its own, and it changes from run to run: the last line of the file sorts it to print.
"""

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error

LINE_UNIQUE = "line_unique"
PREFIX = "unique = "
CLOSING_LINES: tuple[str, ...] = ("print(sorted(unique))",)

CASE_TWICE = "twice"
CASE_MANY = "many"
CASE_NO_REPEAT = "no_repeat"

IDS: dict[str, tuple[str, ...]] = {
    CASE_TWICE: ("P12", "P31", "P12", "P04"),
    CASE_MANY: ("P08", "P08", "P25", "P08", "P25"),
    CASE_NO_REPEAT: ("P40", "P02", "P19"),
}

CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, (f"ids = {list(ids)}".replace("'", '"'),), str(sorted(set(ids)))) for case_id, ids in IDS.items()
)
REPEATED = str(sorted(IDS[CASE_TWICE]))

BLOCK_IDS = "ids"
BLOCK_LIST = "list"
BLOCK_SORTED = "sorted"
BLOCK_FIRST = "first"
BLOCK_SET = "set"
BLOCK_COUNT = "count"

BLOCK_CODE: dict[str, str] = {
    BLOCK_IDS: "ids",
    BLOCK_LIST: "list(ids)",
    BLOCK_SORTED: "sorted(ids)",
    BLOCK_FIRST: "ids[0]",
    BLOCK_SET: "set(ids)",
    BLOCK_COUNT: "len(ids)",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_UNIQUE, PREFIX, "", BLOCK_CODE[BLOCK_IDS], BLOCK_IDS, tuple(BLOCK_CODE)),
)

ERR_NO_SET = "NO_SET"
ERR_PYTHON = "PYTHON"
ERR_REPEATED = "REPEATED"
ERR_OTHER_IDS = "OTHER_IDS"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_SET: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_REPEATED: (MENTOR_YARA, EXPR_SMUG),
    ERR_OTHER_IDS: (MENTOR_YARA, EXPR_SHOCK),
}


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """What is wrong with the list of ids, or None when each player appears exactly once."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    printed = next(row.actual for row in rows if row.case_id == CASE_TWICE)
    checks = (
        (not code_only(piece).strip(), ERR_NO_SET),
        (python_error(rows) is not None, ERR_PYTHON),
        (printed == REPEATED, ERR_REPEATED),
    )
    return first_match(checks, ERR_OTHER_IDS)
