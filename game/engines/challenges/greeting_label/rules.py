"""Vocabulary of the greeting challenge: its two lines, blocks, tests and diagnosis."""

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.mentors import EXPR_EXCITED, EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match

VARIABLE_NAME = "player_name"
VISITOR = "VISITOR"
GREETING = "Good morning, {name}"

LINE_NAME = "line_name"
LINE_PRINT = "line_print"

BLOCK_QUOTED_NAME = "quoted_name"
BLOCK_BARE_NAME = "bare_name"
BLOCK_LABEL = "label"
BLOCK_QUOTED_LABEL = "quoted_label"
BLOCK_VISITOR = "visitor"

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        line_id=LINE_NAME,
        prefix=f"{VARIABLE_NAME} = ",
        suffix="",
        starter=f'"{VISITOR}"',
        starter_block=BLOCK_VISITOR,
        blocks=(BLOCK_VISITOR, BLOCK_BARE_NAME, BLOCK_QUOTED_NAME),
    ),
    PieceSlot(
        line_id=LINE_PRINT,
        prefix='print("Good morning,", ',
        suffix=")",
        starter=f'"{VISITOR}"',
        starter_block=BLOCK_VISITOR,
        blocks=(BLOCK_VISITOR, BLOCK_QUOTED_LABEL, BLOCK_LABEL, BLOCK_QUOTED_NAME),
    ),
)

# The same code with another name stored: catches whoever wrote their own name in the `print`.
CASE_PLAYER = "player"
CASE_OTHER = "other"
OTHER_NAMES = ("Bia", "Leo")

ERR_STILL_VISITOR = "STILL_VISITOR"
ERR_NAME_WITHOUT_QUOTES = "NAME_WITHOUT_QUOTES"
ERR_ONLY_STORED = "ONLY_STORED"
ERR_HARDCODED_NAME = "HARDCODED_NAME"
ERR_QUOTED_LABEL = "QUOTED_LABEL"
ERR_OTHER_NAME = "OTHER_NAME"
ERR_LABEL_NOT_READ = "LABEL_NOT_READ"
ERR_EXTRA_IN_PRINT = "EXTRA_IN_PRINT"
ERR_TEXT_DIFFERS = "TEXT_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_STILL_VISITOR: (MENTOR_LIA, EXPR_GRIN),
    ERR_NAME_WITHOUT_QUOTES: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_ONLY_STORED: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_HARDCODED_NAME: (MENTOR_LIA, EXPR_GRIN),
    ERR_QUOTED_LABEL: (MENTOR_LIA, EXPR_EXCITED),
    ERR_OTHER_NAME: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_EXTRA_IN_PRINT: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_LABEL_NOT_READ: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_TEXT_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_PANIC),
}
# `ERR_PYTHON` and `ERR_TEXT_DIFFERS` can come from either line: the rows tell which.
LINE_BY_ERROR: dict[str, str] = {
    ERR_STILL_VISITOR: LINE_NAME,
    ERR_NAME_WITHOUT_QUOTES: LINE_NAME,
    ERR_OTHER_NAME: LINE_NAME,
    ERR_ONLY_STORED: LINE_PRINT,
    ERR_HARDCODED_NAME: LINE_PRINT,
    ERR_QUOTED_LABEL: LINE_PRINT,
    ERR_LABEL_NOT_READ: LINE_PRINT,
    ERR_EXTRA_IN_PRINT: LINE_PRINT,
}


def greeting_for(name: str) -> str:
    return GREETING.format(name=name)


def other_name(player_name: str) -> str:
    """A test name that is never the player's own."""
    return next(name for name in OTHER_NAMES if name != player_name)


def _loose(text: str) -> str:
    """The text without what the eye misses: spaces and upper/lower case."""
    return "".join(text.split()).casefold()


def diagnose_output(rows: list[OutputRow], stored: object, player_name: str) -> str:
    """Why code that ran did not greet both people. `stored` is what the player's line 1 kept."""
    own_row, other_row = rows
    prints_visitor = greeting_for(VISITOR)
    # Storing the very name of the second test makes both outputs equal, with the label read or not.
    ignores_label = own_row.actual == other_row.actual and stored != other_name(player_name)
    has_other_text = _loose(own_row.actual) != _loose(own_row.expected)
    checks = (
        (other_row.actual == greeting_for(VARIABLE_NAME), ERR_QUOTED_LABEL),
        (other_row.actual == prints_visitor and (stored != VISITOR or player_name == VISITOR), ERR_ONLY_STORED),
        (prints_visitor in (own_row.actual, other_row.actual), ERR_STILL_VISITOR),
        (ignores_label and own_row.status == STATUS_PASS, ERR_HARDCODED_NAME),
        (ignores_label, ERR_LABEL_NOT_READ),
        (has_other_text and stored == player_name, ERR_EXTRA_IN_PRINT),
        (has_other_text, ERR_OTHER_NAME),
    )
    return first_match(checks, ERR_TEXT_DIFFERS)
