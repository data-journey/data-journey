"""Vocabulary of the missing-level challenge: the line that asks for the level, blocks, cards and diagnosis."""

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_LEVEL = "line_level"
PREFIX = "    level = "
LINES_ABOVE: tuple[str, ...] = ("levels = []", "for player in players:")
CLOSING_LINES: tuple[str, ...] = ("    levels.append(level)", "print(levels)")
RESERVE = "no level"
PRINTED_NONE = "None"

CASE_MISSING = "missing"
CASE_COMPLETE = "complete"
CASE_BLANK = "blank"

# Name -> level; None is a card without the field. Three cards each, two per line.
CARDS: dict[str, tuple[tuple[str, str | None], ...]] = {
    CASE_MISSING: (("Lia", "12"), ("Kiko", None), ("Zeca", "41")),
    CASE_COMPLETE: (("Mochi", "5"), ("Nina", "3"), ("Rex", "8")),
    CASE_BLANK: (("Bia", ""), ("Tom", None), ("Pipo", "7")),
}


def _card(name: str, level: str | None) -> str:
    field = "" if level is None else f', "level": "{level}"'
    return f'{{"name": "{name}"{field}}},'


def _file_lines(cards: tuple[tuple[str, str | None], ...]) -> tuple[str, ...]:
    first, second, third = (_card(name, level) for name, level in cards)
    return ("players = [", f"    {first} {second}", f"    {third}", "]")


def _printed(cards: tuple[tuple[str, str | None], ...]) -> str:
    return str([RESERVE if level is None else level for _name, level in cards])


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, _file_lines(cards), _printed(cards)) for case_id, cards in CARDS.items()
)

BLOCK_BRACKET = "bracket"
BLOCK_ONLY_TEXT = "only_text"
BLOCK_NO_RESERVE = "no_reserve"
BLOCK_SWAPPED = "swapped"
BLOCK_RESERVE = "reserve"
BLOCK_ZERO = "zero"

BLOCK_CODE: dict[str, str] = {
    BLOCK_BRACKET: 'player["level"]',
    BLOCK_ONLY_TEXT: f'"{RESERVE}"',
    BLOCK_NO_RESERVE: 'player.get("level")',
    BLOCK_SWAPPED: f'player.get("{RESERVE}", "level")',
    BLOCK_ZERO: 'player.get("level", "0")',
    BLOCK_RESERVE: f'player.get("level", "{RESERVE}")',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        LINE_LEVEL,
        PREFIX,
        "",
        BLOCK_CODE[BLOCK_BRACKET],
        BLOCK_BRACKET,
        tuple(BLOCK_CODE),
        lines_above=LINES_ABOVE,
    ),
)

ERR_NO_LEVEL = "NO_LEVEL"
ERR_BRACKET = "BRACKET"
ERR_PYTHON = "PYTHON"
ERR_NO_RESERVE = "NO_RESERVE"
ERR_LOST_LEVEL = "LOST_LEVEL"
ERR_BLANK_REPLACED = "BLANK_REPLACED"
ERR_OTHER_RESERVE = "OTHER_RESERVE"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_LEVEL: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_BRACKET: (MENTOR_LIA, EXPR_PANIC),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_RESERVE: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_LOST_LEVEL: (MENTOR_LIA, EXPR_PANIC),
    ERR_BLANK_REPLACED: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_OTHER_RESERVE: (MENTOR_LIA, EXPR_GRIN),
}


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """What is wrong with the way the level is asked for, or None when nobody gets lost."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    passed = {row.case_id: row.status == STATUS_PASS for row in rows}
    printed = {row.case_id: row.actual or "" for row in rows}
    checks = (
        (not piece.strip() or (error is not None and not code_only(piece).strip()), ERR_NO_LEVEL),
        (error is not None and error.kind is ErrorKind.KEY, ERR_BRACKET),
        (error is not None, ERR_PYTHON),
        (not passed[CASE_COMPLETE], ERR_LOST_LEVEL),
        (PRINTED_NONE in printed[CASE_MISSING], ERR_NO_RESERVE),
        (passed[CASE_MISSING], ERR_BLANK_REPLACED),
    )
    return first_match(checks, ERR_OTHER_RESERVE)
