"""Vocabulary of the read-the-error challenge: a file with two wrong names, found one at a time.

Python stops at the first error, so the second name only shows up after the first is fixed.
"""

from engines.challenges.shared.crooked_names import VARIABLE_NAME
from engines.core.contracts import MentorPose
from engines.core.mentors import EXPR_EXCITED, EXPR_EXPLAINING, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import OutputRow, PieceSlot
from engines.python_runner.errors import ErrorKind

LINE_STRIP = "line_strip"
LINE_LOWER = "line_lower"
LINE_MESSAGE = "line_message"
LINE_PRINT = "line_print"

# The two names Python does not know: a Portuguese word and a capital letter.
FIRST_WRONG_NAME = "player_nome"
SECOND_WRONG_NAME = "Message"

BLOCK_STRIP = "strip"
BLOCK_LOWER = "lower"
BLOCK_UNTOUCHED = "untouched"
BLOCK_WRONG_MESSAGE = "wrong_message"
BLOCK_CAPITAL_NAME = "capital_name"
BLOCK_WITHOUT_F = "without_f"
BLOCK_RIGHT_MESSAGE = "right_message"
BLOCK_PRINT_CAPITAL = "print_capital"
BLOCK_PRINT_QUOTED = "print_quoted"
BLOCK_PRINT_MESSAGE = "print_message"

BLOCK_CODE: dict[str, str] = {
    BLOCK_STRIP: "player_name.strip()",
    BLOCK_LOWER: "player_name.lower()",
    BLOCK_UNTOUCHED: "player_name",
    BLOCK_WRONG_MESSAGE: 'f"Welcome, {player_nome}!"',
    BLOCK_CAPITAL_NAME: 'f"Welcome, {Player_name}!"',
    BLOCK_WITHOUT_F: '"Welcome, {player_name}!"',
    BLOCK_RIGHT_MESSAGE: 'f"Welcome, {player_name}!"',
    BLOCK_PRINT_CAPITAL: "Message",
    BLOCK_PRINT_QUOTED: '"message"',
    BLOCK_PRINT_MESSAGE: "message",
}


def _slot(line_id: str, prefix: str, suffix: str, blocks: tuple[str, ...]) -> PieceSlot:
    """A line that starts with its first block."""
    return PieceSlot(line_id, prefix, suffix, BLOCK_CODE[blocks[0]], blocks[0], blocks)


# Every line is editable, also the two right ones: finding the line is the lesson.
SLOTS: tuple[PieceSlot, ...] = (
    _slot(LINE_STRIP, f"{VARIABLE_NAME} = ", "", (BLOCK_STRIP, BLOCK_LOWER, BLOCK_UNTOUCHED)),
    _slot(LINE_LOWER, f"{VARIABLE_NAME} = ", "", (BLOCK_LOWER, BLOCK_STRIP, BLOCK_UNTOUCHED)),
    _slot(
        LINE_MESSAGE,
        "message = ",
        "",
        (BLOCK_WRONG_MESSAGE, BLOCK_CAPITAL_NAME, BLOCK_RIGHT_MESSAGE, BLOCK_WITHOUT_F),
    ),
    _slot(LINE_PRINT, "print(", ")", (BLOCK_PRINT_CAPITAL, BLOCK_PRINT_QUOTED, BLOCK_PRINT_MESSAGE)),
)

ERR_FIRST_NAME = "FIRST_NAME"
ERR_SECOND_NAME = "SECOND_NAME"
ERR_NEW_NAME = "NEW_NAME"
ERR_TEXT_DIFFERS = "TEXT_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_FIRST_NAME: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_SECOND_NAME: (MENTOR_LIA, EXPR_EXCITED),
    ERR_NEW_NAME: (MENTOR_LIA, EXPR_PANIC),
    ERR_TEXT_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}
ERROR_BY_UNKNOWN_NAME: dict[str, str] = {FIRST_WRONG_NAME: ERR_FIRST_NAME, SECOND_WRONG_NAME: ERR_SECOND_NAME}


def diagnose(rows: list[OutputRow]) -> str:
    """Which of the two planted names is still there, or what the player broke on the way."""
    error = next((row.error for row in rows if row.error), None)
    if error is None:
        return ERR_TEXT_DIFFERS
    if error.kind is not ErrorKind.NAME:
        return ERR_PYTHON
    return ERROR_BY_UNKNOWN_NAME.get(error.detail, ERR_NEW_NAME)
