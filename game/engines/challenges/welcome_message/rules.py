"""Vocabulary of the welcome challenge: its line, blocks, test accounts and diagnosis."""

import ast

from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, first_match

VARIABLE_NAME = "player_name"
WELCOME = "Welcome, {name}!"
SAME_FOR_ALL = '"Welcome, player!"'

# The accounts of the scene. The service stores one of them in `player_name` before each send.
ACCOUNTS = ("Test_01", "Test_02", "Capivara")
FIRST_ACCOUNT = ACCOUNTS[0]
STORE_LINE = VARIABLE_NAME + ' = "{name}"'

LINE_MESSAGE = "line_message"

BLOCK_SAME_FOR_ALL = "same_for_all"
BLOCK_WITHOUT_F = "without_f"
BLOCK_WITHOUT_BRACES = "without_braces"
BLOCK_ONE_ACCOUNT = "one_account"
BLOCK_PARENTHESES = "parentheses"
BLOCK_F_STRING = "f_string"

BLOCK_CODE: dict[str, str] = {
    BLOCK_SAME_FOR_ALL: SAME_FOR_ALL,
    BLOCK_ONE_ACCOUNT: f'"Welcome, {FIRST_ACCOUNT}!"',
    BLOCK_WITHOUT_BRACES: 'f"Welcome, player_name!"',
    BLOCK_WITHOUT_F: '"Welcome, {player_name}!"',
    BLOCK_F_STRING: 'f"Welcome, {player_name}!"',
    BLOCK_PARENTHESES: 'f"Welcome, (player_name)!"',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        line_id=LINE_MESSAGE,
        prefix="print(",
        suffix=")",
        starter=SAME_FOR_ALL,
        starter_block=BLOCK_SAME_FOR_ALL,
        blocks=tuple(BLOCK_CODE),
    ),
)

ERR_SAME_FOR_ALL = "SAME_FOR_ALL"
ERR_ONE_ACCOUNT = "ONE_ACCOUNT"
ERR_MISSING_F = "MISSING_F"
ERR_DOUBLE_BRACES = "DOUBLE_BRACES"
ERR_MISSING_BRACES = "MISSING_BRACES"
ERR_GLUED_TEXT = "GLUED_TEXT"
ERR_TEXT_DIFFERS = "TEXT_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_SAME_FOR_ALL: (MENTOR_YARA, EXPR_SMUG),
    ERR_ONE_ACCOUNT: (MENTOR_YARA, EXPR_SMUG),
    ERR_MISSING_F: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_DOUBLE_BRACES: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_MISSING_BRACES: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_GLUED_TEXT: (MENTOR_YARA, EXPR_SMUG),
    ERR_TEXT_DIFFERS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
}


def welcome_for(name: str) -> str:
    return WELCOME.format(name=name)


def has_value_in_f_string(code: str) -> bool:
    """True when `code` puts a value inside an f-string, the concept of this challenge."""
    return any(isinstance(node, ast.FormattedValue) for node in ast.walk(ast.parse(code)))


def diagnose_output(rows: list[OutputRow], piece: str) -> str:
    """Why code that ran did not welcome each account by its own name."""
    first_output = rows[0].actual or ""
    is_same_for_all = len({row.actual for row in rows}) == 1
    checks = (
        # An f-string prints `{{` as a single brace: two typed and one printed means the `f` is there.
        ("{{" in piece and "{" in first_output and "{{" not in first_output, ERR_DOUBLE_BRACES),
        ("{" in first_output, ERR_MISSING_F),
        (VARIABLE_NAME in first_output, ERR_MISSING_BRACES),
        (is_same_for_all and any(row.status == STATUS_PASS for row in rows), ERR_ONE_ACCOUNT),
        (is_same_for_all, ERR_SAME_FOR_ALL),
    )
    return first_match(checks, ERR_TEXT_DIFFERS)
