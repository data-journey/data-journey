"""Vocabulary of the same-second challenge: the whole chapter in three lines, blocks and diagnosis."""

import json
from collections import Counter

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, is_blank, python_error
from engines.python_runner.errors import ErrorKind

LINE_OPEN = "line_open"
LINE_SUSPECT = "line_suspect"
LINE_COUNT = "line_count"
CLOSING_LINES: tuple[str, ...] = ("print(counts)",)

CASE_ONE_NIGHT = "one_night"
CASE_TWO_NIGHTS = "two_nights"
CASE_PEOPLE = "people"

# Each account: the time it was born and how many days it played after that.
ACCOUNTS: dict[str, list[tuple[str, int]]] = {
    CASE_ONE_NIGHT: [("3:07:07", 0), ("3:07:07", 0), ("9:15:40", 4)],
    CASE_TWO_NIGHTS: [("3:07:07", 0), ("3:41:02", 0), ("3:41:02", 0)],
    CASE_PEOPLE: [("8:20:11", 2), ("9:15:40", 4), ("9:15:40", 1)],
}


def _count(times: list[str]) -> str:
    return str(dict(Counter(times)))


def _case(case_id: str, accounts: list[tuple[str, int]]) -> FileCase:
    suspects = [time for time, days in accounts if days == 0]
    return FileCase(case_id, ("import json", f"text = '{json.dumps(accounts)}'", "counts = {}"), _count(suspects))


CASES: tuple[FileCase, ...] = tuple(_case(case_id, accounts) for case_id, accounts in ACCOUNTS.items())
_FIRST_NIGHT = ACCOUNTS[CASE_ONE_NIGHT]
EVERYONE = _count([time for time, _days in _FIRST_NIGHT])
ONLY_PEOPLE = _count([time for time, days in _FIRST_NIGHT if days > 0])
ALWAYS_ONE = str({"3:07:07": 1})
ALWAYS_ZERO = str({"3:07:07": 0})

BLOCK_LOADS = "loads"
BLOCK_TEXT = "text"
BLOCK_PLAYED = "played"
BLOCK_TIME = "time"
BLOCK_NEVER_PLAYED = "never_played"
BLOCK_ROW = "row"
BLOCK_QUOTED = "quoted"
BLOCK_NO_RESERVE = "no_reserve"
BLOCK_ROW_PLUS_ONE = "row_plus_one"
BLOCK_ONLY_RESERVE = "only_reserve"
BLOCK_ADD_ONE = "add_one"
BLOCK_ONE = "one"

BLOCK_CODE: dict[str, str] = {
    BLOCK_QUOTED: 'json.loads("text")',
    BLOCK_LOADS: "json.loads(text)",
    BLOCK_TEXT: "text",
    BLOCK_PLAYED: "row[1] > 0",
    BLOCK_TIME: "row[0] == 0",
    BLOCK_NEVER_PLAYED: "row[1] == 0",
    BLOCK_ROW: "row",
    BLOCK_NO_RESERVE: "counts[row[0]] + 1",
    BLOCK_ROW_PLUS_ONE: "row[1] + 1",
    BLOCK_ONLY_RESERVE: "counts.get(row[0], 0)",
    BLOCK_ADD_ONE: "counts.get(row[0], 0) + 1",
    BLOCK_ONE: "1",
}
# The right block of each line sits at a different position: picking the same position blindly never passes.
OPEN_BLOCKS: tuple[str, ...] = (BLOCK_QUOTED, BLOCK_LOADS, BLOCK_TEXT)
SUSPECT_BLOCKS: tuple[str, ...] = (BLOCK_PLAYED, BLOCK_TIME, BLOCK_NEVER_PLAYED, BLOCK_ROW)
COUNT_BLOCKS: tuple[str, ...] = (BLOCK_NO_RESERVE, BLOCK_ROW_PLUS_ONE, BLOCK_ONLY_RESERVE, BLOCK_ADD_ONE, BLOCK_ONE)

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_OPEN, "for row in ", ":", BLOCK_CODE[BLOCK_TEXT], BLOCK_TEXT, OPEN_BLOCKS),
    PieceSlot(LINE_SUSPECT, "    if ", ":", BLOCK_CODE[BLOCK_ROW], BLOCK_ROW, SUSPECT_BLOCKS),
    PieceSlot(LINE_COUNT, "        counts[row[0]] = ", "", BLOCK_CODE[BLOCK_ONE], BLOCK_ONE, COUNT_BLOCKS),
)

ERR_BLANK = "BLANK"
ERR_STILL_TEXT = "STILL_TEXT"
ERR_NO_RESERVE = "NO_RESERVE"
ERR_PYTHON = "PYTHON"
ERR_EVERYONE = "EVERYONE"
ERR_ONLY_PEOPLE = "ONLY_PEOPLE"
ERR_ALWAYS_ONE = "ALWAYS_ONE"
ERR_NEVER_ADDS = "NEVER_ADDS"
ERR_OTHER_COUNTS = "OTHER_COUNTS"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BLANK: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_STILL_TEXT: (MENTOR_YARA, EXPR_SMUG),
    ERR_NO_RESERVE: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_EVERYONE: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ONLY_PEOPLE: (MENTOR_YARA, EXPR_SMUG),
    ERR_ALWAYS_ONE: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NEVER_ADDS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_OTHER_COUNTS: (MENTOR_YARA, EXPR_SHOCK),
}


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
    """Which of the three lines is still wrong, or None when each second has its number of suspects."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    printed = next(row.actual for row in rows if row.case_id == CASE_ONE_NIGHT)
    keeps_everyone = code_only(pieces[1]).strip() == BLOCK_CODE[BLOCK_ROW] or printed == EVERYONE
    checks = (
        (any(is_blank(piece) for piece in pieces), ERR_BLANK),
        (code_only(pieces[0]).strip() == BLOCK_CODE[BLOCK_TEXT], ERR_STILL_TEXT),
        (error is not None and error.kind is ErrorKind.KEY, ERR_NO_RESERVE),
        (error is not None, ERR_PYTHON),
        (keeps_everyone, ERR_EVERYONE),
        (printed == ONLY_PEOPLE, ERR_ONLY_PEOPLE),
        (printed == ALWAYS_ONE, ERR_ALWAYS_ONE),
        (printed == ALWAYS_ZERO, ERR_NEVER_ADDS),
    )
    return first_match(checks, ERR_OTHER_COUNTS)
