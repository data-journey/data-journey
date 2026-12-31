"""Vocabulary of the first-function challenge: the `def` and `return` lines, blocks, servers and diagnosis."""

import re

from engines.challenges.shared.named_function import FUNCTION_BODY, NAME_MARK, card_lines
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import INDENT, OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_DEF = "line_def"
LINE_RETURN = "line_return"
PARAMETER = "players"
PRINT_LINE = f'print(f"active: {{{NAME_MARK}(server)}}")'
PRINTED_ACTIVE = "active: {count}"
# One level is the body of the function; two would be inside the `for`, the classic early `return`.
RETURN_MAX_INDENT = 2

CASE_SERVER_4 = "server_4"
CASE_SERVER_1 = "server_1"
CASE_SERVER_7 = "server_7"

# (name, matches) of each card. Every server has 3 cards, so an error points at the same line in all of them.
SERVERS: dict[str, tuple[tuple[str, int], ...]] = {
    CASE_SERVER_4: (("Kiko", 3), ("Mimi", 0), ("Zeca", 41)),
    CASE_SERVER_1: (("PandaZen", 12), ("Luna99", 5), ("MrBolt", 9)),
    CASE_SERVER_7: (("StarLuna_01", 0), ("StarLuna_02", 0), ("StarLuna_03", 0)),
}


def count_active(cards: tuple[tuple[str, int], ...]) -> int:
    """The right answer: how many cards have at least one match."""
    return sum(1 for _, matches in cards if matches > 0)


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, card_lines("server", cards), PRINTED_ACTIVE.format(count=count_active(cards)))
    for case_id, cards in SERVERS.items()
)

BLOCK_BLANK = "blank"
BLOCK_NO_DEF = "no_def"
BLOCK_NO_COLON = "no_colon"
BLOCK_DEF = "def"
BLOCK_NO_PARAMETER = "no_parameter"
BLOCK_PRINT = "print"
BLOCK_RETURN = "return"
BLOCK_RETURN_PRINT = "return_print"

DEF_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_NO_DEF, BLOCK_NO_COLON, BLOCK_DEF, BLOCK_NO_PARAMETER)
# The right block of each line sits at a different position: picking the same position blindly never passes.
RETURN_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_PRINT, BLOCK_RETURN, BLOCK_RETURN_PRINT)
BLOCK_CODE: dict[str, str] = {
    BLOCK_BLANK: "",
    BLOCK_NO_DEF: f"{NAME_MARK}(players):",
    BLOCK_NO_COLON: f"def {NAME_MARK}(players)",
    BLOCK_DEF: f"def {NAME_MARK}(players):",
    BLOCK_NO_PARAMETER: f"def {NAME_MARK}():",
    BLOCK_PRINT: "print(total)",
    BLOCK_RETURN: "return total",
    BLOCK_RETURN_PRINT: "return print(total)",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_DEF, "", "", "", BLOCK_BLANK, DEF_BLOCKS),
    PieceSlot(
        LINE_RETURN,
        "",
        "",
        "",
        BLOCK_BLANK,
        RETURN_BLOCKS,
        lines_above=FUNCTION_BODY,
        max_indent=RETURN_MAX_INDENT,
    ),
)

ERR_NO_DEF = "NO_DEF"
ERR_NO_DEF_WORD = "NO_DEF_WORD"
ERR_NO_COLON = "NO_COLON"
ERR_NO_PARAMETER = "NO_PARAMETER"
ERR_OTHER_NAME = "OTHER_NAME"
ERR_OTHER_PARAMETER = "OTHER_PARAMETER"
ERR_ONLY_PRINTS = "ONLY_PRINTS"
ERR_RETURN_OUTSIDE = "RETURN_OUTSIDE"
ERR_NO_RETURN = "NO_RETURN"
ERR_RETURN_TOO_EARLY = "RETURN_TOO_EARLY"
ERR_COUNT_DIFFERS = "COUNT_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_DEF: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_DEF_WORD: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_COLON: (MENTOR_LIA, EXPR_GRIN),
    ERR_NO_PARAMETER: (MENTOR_LIA, EXPR_PANIC),
    ERR_OTHER_NAME: (MENTOR_LIA, EXPR_PANIC),
    ERR_OTHER_PARAMETER: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_ONLY_PRINTS: (MENTOR_LIA, EXPR_GRIN),
    ERR_RETURN_OUTSIDE: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_RETURN: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_RETURN_TOO_EARLY: (MENTOR_LIA, EXPR_PANIC),
    ERR_COUNT_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

_DEF_WORD = re.compile(r"^def\b")
_EMPTY_PARENTHESES = re.compile(r"\(\s*\)")
_PRINTS = re.compile(r"\bprint\s*\(")
_RETURNS = re.compile(r"^\s*return\b")
_RETURNS_NOTHING = re.compile(r"^\s*(return\s*)?$")


def _diagnose_def(rows: list[OutputRow], definition: str, function_name: str) -> str | None:
    """What is wrong with the first line, or None when it is fine."""
    error = python_error(rows)
    unknown_name = error.detail if error and error.kind is ErrorKind.NAME else None
    checks = (
        (not definition.strip(), ERR_NO_DEF),
        (_DEF_WORD.match(definition.strip()) is None, ERR_NO_DEF_WORD),
        (not definition.rstrip().endswith(":"), ERR_NO_COLON),
        (_EMPTY_PARENTHESES.search(definition) is not None, ERR_NO_PARAMETER),
        (unknown_name == function_name, ERR_OTHER_NAME),
        (unknown_name == PARAMETER, ERR_OTHER_PARAMETER),
    )
    return first_match(checks, "") or None


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...], function_name: str) -> str | None:
    """Why the function does not answer, or None when the three servers are right."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    definition, last_line = (code_only(piece) for piece in pieces)
    definition_error = _diagnose_def(rows, definition, function_name)
    if definition_error:
        return definition_error
    returns = _RETURNS.match(last_line) is not None
    checks = (
        (_PRINTS.search(last_line) is not None, ERR_ONLY_PRINTS),
        (returns and not last_line.startswith(INDENT), ERR_RETURN_OUTSIDE),
        (python_error(rows) is not None, ERR_PYTHON),
        (_RETURNS_NOTHING.match(last_line) is not None, ERR_NO_RETURN),
        (returns and last_line.startswith(INDENT * RETURN_MAX_INDENT), ERR_RETURN_TOO_EARLY),
    )
    return first_match(checks, ERR_COUNT_DIFFERS)
