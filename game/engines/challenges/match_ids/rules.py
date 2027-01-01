"""Vocabulary of the match-ids challenge: ask the other list with `in`, blocks, lists of ids and diagnosis."""

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error

LINE_MATCH = "line_match"
PREFIX = "    if "
SUFFIX = ":"
LINES_ABOVE: tuple[str, ...] = ("played = []", "for player_id in country_ids:")
CLOSING_LINES: tuple[str, ...] = (
    "        played.append(player_id)",
    'print(f"{len(played)} of {len(country_ids)}: {played}")',
)

CASE_BRAZIL = "brazil"
CASE_JAPAN = "japan"
CASE_TUVALU = "tuvalu"

EVENT_IDS: tuple[str, ...] = ("P04", "P12", "P25", "P31")
COUNTRY_IDS: dict[str, tuple[str, ...]] = {
    CASE_BRAZIL: ("P12", "P08", "P31"),
    CASE_JAPAN: ("P25", "P04"),
    CASE_TUVALU: ("P71", "P72", "P73", "P74"),
}


def _list_line(name: str, ids: tuple[str, ...]) -> str:
    return f"{name} = {list(ids)}".replace("'", '"')


def _printed(country_ids: tuple[str, ...], played: list[str]) -> str:
    return f"{len(played)} of {len(country_ids)}: {played}"


CASES: tuple[FileCase, ...] = tuple(
    FileCase(
        case_id,
        (_list_line("country_ids", ids), _list_line("event_ids", EVENT_IDS)),
        _printed(ids, [player_id for player_id in ids if player_id in EVENT_IDS]),
    )
    for case_id, ids in COUNTRY_IDS.items()
)
_BRAZIL = COUNTRY_IDS[CASE_BRAZIL]
EVERYONE = _printed(_BRAZIL, list(_BRAZIL))
NOBODY = _printed(_BRAZIL, [])
BACKWARDS = _printed(_BRAZIL, [player_id for player_id in _BRAZIL if player_id not in EVENT_IDS])

BLOCK_SAME_LIST = "same_list"
BLOCK_EQUALS = "equals"
BLOCK_NOT_IN = "not_in"
BLOCK_LIST_IN_LIST = "list_in_list"
BLOCK_IN_EVENT = "in_event"

BLOCK_CODE: dict[str, str] = {
    BLOCK_EQUALS: "player_id == event_ids",
    BLOCK_NOT_IN: "player_id not in event_ids",
    BLOCK_LIST_IN_LIST: "country_ids in event_ids",
    BLOCK_IN_EVENT: "player_id in event_ids",
    BLOCK_SAME_LIST: "player_id in country_ids",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        LINE_MATCH,
        PREFIX,
        SUFFIX,
        BLOCK_CODE[BLOCK_SAME_LIST],
        BLOCK_SAME_LIST,
        tuple(BLOCK_CODE),
        lines_above=LINES_ABOVE,
    ),
)

ERR_NO_QUESTION = "NO_QUESTION"
ERR_PYTHON = "PYTHON"
ERR_EVERYONE = "EVERYONE"
ERR_NOBODY = "NOBODY"
ERR_BACKWARDS = "BACKWARDS"
ERR_OTHER_PLAYERS = "OTHER_PLAYERS"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_QUESTION: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_EVERYONE: (MENTOR_YARA, EXPR_SMUG),
    ERR_NOBODY: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_BACKWARDS: (MENTOR_YARA, EXPR_SHOCK),
    ERR_OTHER_PLAYERS: (MENTOR_YARA, EXPR_EXPLAINING),
}


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """What is wrong with the crossing, or None when only who is in both lists gets in."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    printed = next(row.actual for row in rows if row.case_id == CASE_BRAZIL)
    checks = (
        (not code_only(piece).strip(), ERR_NO_QUESTION),
        (python_error(rows) is not None, ERR_PYTHON),
        (printed == EVERYONE, ERR_EVERYONE),
        (printed == NOBODY, ERR_NOBODY),
        (printed == BACKWARDS, ERR_BACKWARDS),
    )
    return first_match(checks, ERR_OTHER_PLAYERS)
