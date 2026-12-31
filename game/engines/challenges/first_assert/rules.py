"""Vocabulary of the first-assert challenge: the test line, blocks, functions under test and diagnosis."""

import re
from dataclasses import replace

from engines.challenges.shared.named_function import FUNCTION_LINES, NAME_MARK, card_lines
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_ASSERT = "line_assert"
RESULT_LINE = f"result = {NAME_MARK}(witnesses)"
PRINT_LINE = 'print("1 passed")'
PASSED = "1 passed"
CAUGHT = "AssertionError"

# The five cards of the scene: three of them played, one with a single match.
WITNESSES: tuple[tuple[str, int], ...] = (
    ("ZecaPudim", 38),
    ("Lia", 1),
    ("no_name", 5),
    ("StarLuna_01", 0),
    ("me", 0),
)

# Two per line: with one, the line the player writes would start below the visible part of the editor.
WITNESSES_PER_LINE = 2

CASE_RIGHT = "right"
CASE_COUNTS_EVERYONE = "counts_everyone"
CASE_SKIPS_ONE_MATCH = "skips_one_match"

RIGHT_CONDITION = "> 0"
# What each function asks about the matches. The first is the one from 1.8; the other two are broken on purpose.
CONDITIONS: dict[str, str] = {
    CASE_RIGHT: RIGHT_CONDITION,
    CASE_COUNTS_EVERYONE: ">= 0",
    CASE_SKIPS_ONE_MATCH: "> 1",
}


def _file_lines(condition: str) -> tuple[str, ...]:
    function = tuple(line.replace(RIGHT_CONDITION, condition) for line in FUNCTION_LINES)
    return (*function, *card_lines("witnesses", WITNESSES, WITNESSES_PER_LINE), RESULT_LINE)


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, _file_lines(condition), PASSED if case_id == CASE_RIGHT else CAUGHT)
    for case_id, condition in CONDITIONS.items()
)

BLOCK_PRINT = "print"
BLOCK_NO_ASSERT = "no_assert"
BLOCK_ALL_FIVE = "all_five"
BLOCK_ANYONE = "anyone"
BLOCK_THREE = "three"
BLOCK_SINGLE_EQUALS = "single_equals"

BLOCK_CODE: dict[str, str] = {
    BLOCK_PRINT: "print(result)",
    BLOCK_NO_ASSERT: "result == 3",
    BLOCK_ALL_FIVE: "assert result == 5",
    BLOCK_ANYONE: "assert result > 0",
    BLOCK_THREE: "assert result == 3",
    BLOCK_SINGLE_EQUALS: "assert result = 3",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(LINE_ASSERT, "", "", BLOCK_CODE[BLOCK_PRINT], BLOCK_PRINT, tuple(BLOCK_CODE)),
)

ERR_NO_ASSERT = "NO_ASSERT"
ERR_SINGLE_EQUALS = "SINGLE_EQUALS"
ERR_WRONG_ANSWER = "WRONG_ANSWER"
ERR_TEXT_ANSWER = "TEXT_ANSWER"
ERR_TOO_LOOSE = "TOO_LOOSE"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_ASSERT: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_SINGLE_EQUALS: (MENTOR_YARA, EXPR_SMUG),
    ERR_WRONG_ANSWER: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_TEXT_ANSWER: (MENTOR_YARA, EXPR_SMUG),
    ERR_TOO_LOOSE: (MENTOR_YARA, EXPR_SMUG),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
}

_ASSERT_WORD = re.compile(r"^\s*assert\b")
_SINGLE_EQUALS = re.compile(r"(?<![=<>!])=(?![=>])")
_TEXT_NUMBER = re.compile(r"""["']\s*\d+\s*["']""")


def reward_caught_bug(row: OutputRow) -> OutputRow:
    """A broken function stopped by the `assert` is a test that did its job."""
    was_caught = row.error is not None and row.error.kind is ErrorKind.ASSERTION
    if row.case_id == CASE_RIGHT or not was_caught:
        return row
    return replace(row, status=STATUS_PASS, actual=CAUGHT, error=None)


def diagnose(rows: list[OutputRow], piece: str) -> str | None:
    """Why the test proves nothing, or None when it approves only the right function."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    error = python_error(rows)
    code = code_only(piece)
    checks = (
        (error is None and _ASSERT_WORD.match(code) is None, ERR_NO_ASSERT),
        (_SINGLE_EQUALS.search(code) is not None, ERR_SINGLE_EQUALS),
        (error is not None and _TEXT_NUMBER.search(piece) is not None, ERR_TEXT_ANSWER),
        (error is not None and error.kind is ErrorKind.ASSERTION, ERR_WRONG_ANSWER),
        (error is not None, ERR_PYTHON),
    )
    return first_match(checks, ERR_TOO_LOOSE)
