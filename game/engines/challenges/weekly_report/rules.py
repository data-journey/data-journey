"""Vocabulary of the weekly-report challenge: its four lines, blocks, servers and diagnosis."""

import re

from engines.challenges.shared.named_function import card_lines
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase
from engines.core.mentors import EXPR_EXPLAINING, EXPR_GRIN, EXPR_PANIC, MENTOR_LIA
from engines.core.typed_engine import INDENT, OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_CLEAN = "line_clean"
LINE_CHECK = "line_check"
LINE_KEEP = "line_keep"
LINE_REPORT = "line_report"
LINES_ABOVE: tuple[str, ...] = ("active = []", "for player in server:")
PRINT_LINE = "print(report, active)"
PRINTED_REPORT = "Active: {count} {names}"
# Levels of the lines the player indents: the name and the question belong to the `for`, the `append` to the `if`.
RIGHT_INDENTS = (1, 1, 2)
MAX_INDENT = max(RIGHT_INDENTS)

CASE_SERVER_1 = "server_1"
CASE_SERVER_2 = "server_2"
CASE_SERVER_7 = "server_7"

# (name as it was typed, matches). Three cards each, so an error points at the same line in all of them.
SERVERS: dict[str, tuple[tuple[str, int], ...]] = {
    CASE_SERVER_1: (("  ZECA ", 41), ("Lia", 1), ("Luna_01", 0)),
    CASE_SERVER_2: (("MOCHI", 0), (" Kiko", 3), ("Rex ", 0)),
    CASE_SERVER_7: (("Luna_02", 0), ("Luna_03", 0), ("Luna_04", 0)),
}


def _printed(cards: tuple[tuple[str, int], ...], min_matches: int) -> str:
    names = [name.strip().lower() for name, matches in cards if matches >= min_matches]
    return PRINTED_REPORT.format(count=len(names), names=names)


CASES: tuple[FileCase, ...] = tuple(
    FileCase(case_id, card_lines("server", cards), _printed(cards, min_matches=1)) for case_id, cards in SERVERS.items()
)

BLOCK_BLANK = "blank"
BLOCK_RAW_NAME = "raw_name"
BLOCK_LOWER_ONLY = "lower_only"
BLOCK_STRIP_ONLY = "strip_only"
BLOCK_CLEAN_NAME = "clean_name"
BLOCK_TEXT_MATCHES = "text_matches"
BLOCK_PLAYED = "played"
BLOCK_ZERO_COUNTS = "zero_counts"
BLOCK_KEEP_NAME = "keep_name"
BLOCK_KEEP_CARD = "keep_card"
BLOCK_KEEP_LAST = "keep_last"
BLOCK_NO_F = "no_f"
BLOCK_WHOLE_LIST = "whole_list"
BLOCK_REPORT = "report"

# The right block of each line sits at a different position: picking the same position blindly never passes.
CLEAN_BLOCKS: tuple[str, ...] = (BLOCK_RAW_NAME, BLOCK_LOWER_ONLY, BLOCK_STRIP_ONLY, BLOCK_CLEAN_NAME)
CHECK_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_TEXT_MATCHES, BLOCK_PLAYED, BLOCK_ZERO_COUNTS)
KEEP_BLOCKS: tuple[str, ...] = (BLOCK_BLANK, BLOCK_KEEP_NAME, BLOCK_KEEP_CARD, BLOCK_KEEP_LAST)
REPORT_BLOCKS: tuple[str, ...] = (BLOCK_NO_F, BLOCK_WHOLE_LIST, BLOCK_REPORT)
BLOCK_CODE: dict[str, str] = {
    BLOCK_BLANK: "",
    BLOCK_RAW_NAME: 'name = player["name"]',
    BLOCK_LOWER_ONLY: 'name = player["name"].lower()',
    BLOCK_STRIP_ONLY: 'name = player["name"].strip()',
    BLOCK_CLEAN_NAME: 'name = player["name"].strip().lower()',
    BLOCK_TEXT_MATCHES: 'if player["matches"] > 0:',
    BLOCK_PLAYED: 'if int(player["matches"]) > 0:',
    BLOCK_ZERO_COUNTS: 'if int(player["matches"]) >= 0:',
    BLOCK_KEEP_NAME: "active.append(name)",
    BLOCK_KEEP_CARD: "active.append(player)",
    BLOCK_KEEP_LAST: "active = [name]",
    BLOCK_NO_F: 'report = "Active: {len(active)}"',
    BLOCK_WHOLE_LIST: 'report = f"Active: {active}"',
    BLOCK_REPORT: 'report = f"Active: {len(active)}"',
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        LINE_CLEAN,
        "",
        "",
        BLOCK_CODE[BLOCK_RAW_NAME],
        BLOCK_RAW_NAME,
        CLEAN_BLOCKS,
        lines_above=LINES_ABOVE,
        max_indent=MAX_INDENT,
    ),
    PieceSlot(LINE_CHECK, "", "", "", BLOCK_BLANK, CHECK_BLOCKS, max_indent=MAX_INDENT),
    PieceSlot(LINE_KEEP, "", "", "", BLOCK_BLANK, KEEP_BLOCKS, max_indent=MAX_INDENT),
    PieceSlot(LINE_REPORT, "", "", BLOCK_CODE[BLOCK_NO_F], BLOCK_NO_F, REPORT_BLOCKS),
)

ERR_NO_CHECK = "NO_CHECK"
ERR_NOT_KEPT = "NOT_KEPT"
ERR_WRONG_INDENT = "WRONG_INDENT"
ERR_NO_NAME = "NO_NAME"
ERR_NO_REPORT = "NO_REPORT"
ERR_TEXT_NUMBER = "TEXT_NUMBER"
ERR_WITHOUT_F = "WITHOUT_F"
ERR_KEPT_CARD = "KEPT_CARD"
ERR_ZERO_COUNTS = "ZERO_COUNTS"
ERR_NAME_NOT_CLEAN = "NAME_NOT_CLEAN"
ERR_REPORT_DIFFERS = "REPORT_DIFFERS"
ERR_PYTHON = "PYTHON"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_CHECK: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NOT_KEPT: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_WRONG_INDENT: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_NO_NAME: (MENTOR_LIA, EXPR_PANIC),
    ERR_NO_REPORT: (MENTOR_LIA, EXPR_PANIC),
    ERR_TEXT_NUMBER: (MENTOR_LIA, EXPR_PANIC),
    ERR_WITHOUT_F: (MENTOR_LIA, EXPR_GRIN),
    ERR_KEPT_CARD: (MENTOR_LIA, EXPR_GRIN),
    ERR_ZERO_COUNTS: (MENTOR_LIA, EXPR_PANIC),
    ERR_NAME_NOT_CLEAN: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_REPORT_DIFFERS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_PYTHON: (MENTOR_LIA, EXPR_EXPLAINING),
}

# A name Python does not know -> the line that should have created it.
ERROR_BY_UNKNOWN_NAME: dict[str, str] = {"name": ERR_NO_NAME, "report": ERR_NO_REPORT}
CLEANING_METHODS = (".strip()", ".lower()")
PRINTED_BRACES = "{len"
PRINTED_CARD = "{'name'"


def _loosely(texts: tuple[str, ...]) -> tuple[str, ...]:
    """The texts without spaces or capital letters: equal when only the cleaning of the names is missing."""
    return tuple(text.replace(" ", "").lower() for text in texts)


EVERYONE = _loosely(tuple(_printed(cards, min_matches=0) for cards in SERVERS.values()))
RIGHT = _loosely(tuple(case.expected for case in CASES))


def _indent_level(piece: str) -> int:
    return (len(piece) - len(piece.lstrip())) // len(INDENT)


def _diagnose_lines(rows: list[OutputRow], pieces: tuple[str, ...]) -> str:
    """What is missing in the file or stopped Python; empty when it ran to the end."""
    codes = [code_only(piece).strip() for piece in pieces]
    clean, check, keep, _report = codes
    error = python_error(rows)
    kind = error.kind if error else None
    unknown_name = error.detail if kind is ErrorKind.NAME else ""
    # `name = player[name]` does create `name`: what is missing there are the quotes.
    is_created = any(re.match(rf"{unknown_name}\s*=", code) for code in codes)
    checks = (
        (not clean, ERR_NO_NAME),
        (not check, ERR_NO_CHECK),
        (not keep, ERR_NOT_KEPT),
        (tuple(_indent_level(piece) for piece in pieces[: len(RIGHT_INDENTS)]) != RIGHT_INDENTS, ERR_WRONG_INDENT),
        (kind is ErrorKind.TYPE and "int(" not in check, ERR_TEXT_NUMBER),
        (unknown_name in ERROR_BY_UNKNOWN_NAME and not is_created, ERROR_BY_UNKNOWN_NAME.get(unknown_name, "")),
        (error is not None, ERR_PYTHON),
    )
    return first_match(checks, "")


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
    """Which day of the week went wrong, or None when the three reports are right."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    line_error = _diagnose_lines(rows, pieces)
    if line_error:
        return line_error
    printed = tuple(row.actual or "" for row in rows)
    is_name_clean = all(method in pieces[0] for method in CLEANING_METHODS)
    checks = (
        (any(PRINTED_BRACES in text for text in printed), ERR_WITHOUT_F),
        (any(PRINTED_CARD in text for text in printed), ERR_KEPT_CARD),
        (_loosely(printed) == EVERYONE, ERR_ZERO_COUNTS),
        (_loosely(printed) == RIGHT and not is_name_clean, ERR_NAME_NOT_CLEAN),
    )
    return first_match(checks, ERR_REPORT_DIFFERS)
