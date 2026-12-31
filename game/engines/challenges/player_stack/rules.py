"""Vocabulary of the player-stack challenge: the line inside the loop, blocks, test stacks and diagnosis."""

import re

from engines.challenges.shared.chapter_01 import BARE_MATCHES_KEY
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_BODY = "line_body"
LINES_ABOVE: tuple[str, ...] = ("total = 0", "for player in players:")
PRINT_LINE = 'print(f"{len(players)} players | matches: {total}")'
PRINTED_STACK = "{count} players | matches: {total}"
# The player indents this line; one level is the body of the `for`.
BODY_MAX_INDENT = 1

CASE_TERRACE = "terrace"
CASE_TWINS = "twins"
CASE_RANKING = "ranking"

# (name, matches) of each card. Every stack has 3 cards, so a Python error points at the same line in all of them.
# The twins are the zero matches of the end of the episode.
STACKS: dict[str, tuple[tuple[str, int], ...]] = {
    CASE_TERRACE: (("Kiko", 3), ("Zeca", 41), ("StarLuna_01", 0)),
    CASE_TWINS: (("StarLuna_02", 0), ("StarLuna_03", 0), ("StarLuna_04", 0)),
    CASE_RANKING: (("PandaZen", 12), ("Luna99", 5), ("MrBolt", 9)),
}


def stack_lines(cards: tuple[tuple[str, int], ...]) -> tuple[str, ...]:
    """The list of cards, one card per line, the way the player reads a stack."""
    card_lines = tuple(f'    {{"name": "{name}", "matches": {matches}}},' for name, matches in cards)
    return ("players = [", *card_lines, "]")


CASES: tuple[FileCase, ...] = tuple(
    FileCase(
        case_id,
        stack_lines(cards),
        PRINTED_STACK.format(count=len(cards), total=sum(matches for _, matches in cards)),
    )
    for case_id, cards in STACKS.items()
)

BLOCK_BLANK = "blank"
BLOCK_WHOLE_STACK = "whole_stack"
BLOCK_LAST_ONLY = "last_only"
BLOCK_NO_QUOTES = "no_quotes"
BLOCK_ADD_FIELD = "add_field"

BLOCK_CODE: dict[str, str] = {
    BLOCK_BLANK: "",
    BLOCK_WHOLE_STACK: 'total = total + players["matches"]',
    BLOCK_LAST_ONLY: 'total = player["matches"]',
    BLOCK_NO_QUOTES: "total = total + player[matches]",
    BLOCK_ADD_FIELD: 'total = total + player["matches"]',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        LINE_BODY, "", "", "", BLOCK_BLANK, tuple(BLOCK_CODE), lines_above=LINES_ABOVE, max_indent=BODY_MAX_INDENT
    ),
)

ERR_EMPTY_BODY = "EMPTY_BODY"
ERR_NO_INDENT = "NO_INDENT"
ERR_WHOLE_STACK = "WHOLE_STACK"
ERR_LAST_ONLY = "LAST_ONLY"
ERR_KEY_WITHOUT_QUOTES = "KEY_WITHOUT_QUOTES"
ERR_NO_SUCH_KEY = "NO_SUCH_KEY"
ERR_OTHER_FIELD = "OTHER_FIELD"
ERR_TOTAL_DIFFERS = "TOTAL_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_EMPTY_BODY: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_INDENT: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_WHOLE_STACK: (MENTOR_LIA, EXPR_PANIC),
    ERR_LAST_ONLY: (MENTOR_LIA, EXPR_GRIN),
    ERR_KEY_WITHOUT_QUOTES: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_SUCH_KEY: (MENTOR_LIA, EXPR_PANIC),
    ERR_OTHER_FIELD: (MENTOR_LIA, EXPR_GRIN),
    ERR_TOTAL_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

_READS_NAME = re.compile(r"""\bplayer\s*\[\s*["']name["']\s*\]""")
_READS_WHOLE_STACK = re.compile(r"\bplayers\s*\[")


def _printed_last_card() -> tuple[str, ...]:
    """What the stacks print when the total keeps only the last card."""
    return tuple(PRINTED_STACK.format(count=len(cards), total=cards[-1][1]) for cards in STACKS.values())


LAST_CARD_ONLY = _printed_last_card()


def _diagnose_python(rows: list[OutputRow], piece: str) -> str:
    """What stopped Python: a loop with no body, the whole stack opened, a key without quotes."""
    error = python_error(rows)
    code = code_only(piece)
    checks = (
        (error.kind is ErrorKind.SYNTAX_INDENT and not code.strip(), ERR_EMPTY_BODY),
        (error.kind is ErrorKind.SYNTAX_INDENT and not piece[:1].isspace(), ERR_NO_INDENT),
        (_READS_WHOLE_STACK.search(code) is not None, ERR_WHOLE_STACK),
        (error.kind is ErrorKind.NAME and BARE_MATCHES_KEY.search(code) is not None, ERR_KEY_WITHOUT_QUOTES),
        (error.kind is ErrorKind.KEY, ERR_NO_SUCH_KEY),
        (error.kind is ErrorKind.TYPE and _READS_NAME.search(piece) is not None, ERR_OTHER_FIELD),
    )
    return first_match(checks, ERR_PYTHON)


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Why the total lost a card, or None when the three stacks add up."""
    if python_error(rows) is not None:
        return _diagnose_python(rows, piece)
    if all(row.status == STATUS_PASS for row in rows):
        return None
    printed = tuple(row.actual or "" for row in rows)
    checks = (
        (printed == LAST_CARD_ONLY, ERR_LAST_ONLY),
        (_READS_NAME.search(piece) is not None, ERR_OTHER_FIELD),
    )
    return first_match(checks, ERR_TOTAL_DIFFERS)
