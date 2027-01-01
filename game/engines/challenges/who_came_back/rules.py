"""Vocabulary of the who-came-back challenge: open a JSON text, pick a drawer by its label, diagnosis."""

import json

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_LOAD = "line_load"
LINE_CAME_BACK = "line_came_back"
LOAD_PREFIX = "players = "
CAME_BACK_PREFIX = "    if "
CAME_BACK_SUFFIX = ":"
LINES_BETWEEN: tuple[str, ...] = ("back = []", "for player in players:")
CLOSING_LINES: tuple[str, ...] = ('        back.append(player["id"])', 'print(f"came back: {back}")')

CASE_MIXED = "mixed"
CASE_NOBODY = "nobody"
CASE_EVERYONE = "everyone"

# Player id to how many days of the week that account played.
DAYS_PLAYED: dict[str, dict[int, int]] = {
    CASE_MIXED: {7: 2, 9: 1},
    CASE_NOBODY: {4: 1, 6: 1},
    CASE_EVERYONE: {3: 5, 8: 2},
}


def _printed(ids: list[int]) -> str:
    return f"came back: {ids}"


def _case(case_id: str, days_played: dict[int, int]) -> FileCase:
    text = json.dumps([{"id": player_id, "days": days} for player_id, days in days_played.items()])
    came_back = [player_id for player_id, days in days_played.items() if days > 1]
    return FileCase(case_id, ("import json", f"text = '{text}'"), _printed(came_back))


CASES: tuple[FileCase, ...] = tuple(_case(case_id, days) for case_id, days in DAYS_PLAYED.items())
EVERYONE = _printed([7, 9])
ONE_DAY_ONLY = _printed([9])
NOBODY = _printed([])

BLOCK_QUOTED = "quoted"
BLOCK_LOADS = "loads"
BLOCK_ONLY_JSON = "only_json"
BLOCK_TEXT = "text"
BLOCK_ONE_DAY = "one_day"
BLOCK_DOT = "dot"
BLOCK_WRONG_LABEL = "wrong_label"
BLOCK_TWO_DAYS = "two_days"
BLOCK_PLAYER = "player"

BLOCK_CODE: dict[str, str] = {
    BLOCK_QUOTED: 'json.loads("text")',
    BLOCK_LOADS: "json.loads(text)",
    BLOCK_ONLY_JSON: "json(text)",
    BLOCK_TEXT: "text",
    BLOCK_ONE_DAY: 'player["days"] == 1',
    BLOCK_DOT: "player.days > 1",
    BLOCK_WRONG_LABEL: 'player["day"] > 1',
    BLOCK_TWO_DAYS: 'player["days"] > 1',
    BLOCK_PLAYER: "player",
}
# The right block of each line sits at a different position: picking the same position blindly never passes.
LOAD_BLOCKS: tuple[str, ...] = (BLOCK_QUOTED, BLOCK_LOADS, BLOCK_ONLY_JSON, BLOCK_TEXT)
CAME_BACK_BLOCKS: tuple[str, ...] = (BLOCK_ONE_DAY, BLOCK_DOT, BLOCK_WRONG_LABEL, BLOCK_TWO_DAYS, BLOCK_PLAYER)

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_LOAD, LOAD_PREFIX, "", BLOCK_CODE[BLOCK_TEXT], BLOCK_TEXT, LOAD_BLOCKS),
    PieceSlot(
        LINE_CAME_BACK,
        CAME_BACK_PREFIX,
        CAME_BACK_SUFFIX,
        BLOCK_CODE[BLOCK_PLAYER],
        BLOCK_PLAYER,
        CAME_BACK_BLOCKS,
        lines_above=LINES_BETWEEN,
    ),
)

ERR_BLANK = "BLANK"
ERR_STILL_TEXT = "STILL_TEXT"
ERR_QUOTED = "QUOTED"
ERR_WRONG_LABEL = "WRONG_LABEL"
ERR_PYTHON = "PYTHON"
ERR_EVERYONE = "EVERYONE"
ERR_ONE_DAY_ONLY = "ONE_DAY_ONLY"
ERR_NOBODY = "NOBODY"
ERR_OTHER_PLAYERS = "OTHER_PLAYERS"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_BLANK: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_STILL_TEXT: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_QUOTED: (MENTOR_YARA, EXPR_SMUG),
    ERR_WRONG_LABEL: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_EVERYONE: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ONE_DAY_ONLY: (MENTOR_YARA, EXPR_SMUG),
    ERR_NOBODY: (MENTOR_YARA, EXPR_SHOCK),
    ERR_OTHER_PLAYERS: (MENTOR_YARA, EXPR_SHOCK),
}


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
    """What kept the list wrong, or None when it has exactly the players of a second day."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    printed = next(row.actual for row in rows if row.case_id == CASE_MIXED)
    checks = (
        (any(not code_only(piece).strip() for piece in pieces), ERR_BLANK),
        (code_only(pieces[0]).strip() == BLOCK_CODE[BLOCK_TEXT], ERR_STILL_TEXT),
        (error is not None and error.kind is ErrorKind.VALUE, ERR_QUOTED),
        (error is not None and error.kind is ErrorKind.KEY, ERR_WRONG_LABEL),
        (error is not None, ERR_PYTHON),
        (printed == EVERYONE, ERR_EVERYONE),
        (printed == ONE_DAY_ONLY, ERR_ONE_DAY_ONLY),
        (printed == NOBODY, ERR_NOBODY),
    )
    return first_match(checks, ERR_OTHER_PLAYERS)
