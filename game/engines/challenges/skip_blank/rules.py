"""Vocabulary of the skip-blank challenge: the `except` line, the counting line, blocks, cards and diagnosis."""

from engines.challenges.shared.named_function import card_lines
from engines.core.contracts import STATUS_PASS, MentorPose
from engines.core.fixed_cases import FileCase, reward_expected_error
from engines.core.mentors import EXPR_EXPLAINING, EXPR_SHOCK, EXPR_SMUG, MENTOR_YARA
from engines.core.typed_engine import OutputRow, PieceSlot, code_only, first_match, python_error
from engines.python_runner.errors import ErrorKind

LINE_EXCEPT = "line_except"
LINE_SKIP = "line_skip"
EXCEPT_INDENT = " " * 4
SKIP_INDENT = " " * 8
LINES_ABOVE: tuple[str, ...] = (
    "total = 0",
    "skipped = 0",
    "for player in players:",
    "    try:",
    '        if int(player["matches"]) > 0:',
    "            total = total + 1",
)
PRINT_LINE = 'print(total, "skipped:", skipped)'
PRINTED_REPORT = "{total} skipped: {skipped}"
SURPRISE = "KeyError"
BLANK = ""

CASE_ONE_BLANK = "one_blank"
CASE_COMPLETE = "complete"
CASE_TWO_BLANKS = "two_blanks"
CASE_SURPRISE = "surprise"

# (name, matches as they came from the server). Three cards each: an error points at the same line in all of them.
CARDS: dict[str, tuple[tuple[str, int | str], ...]] = {
    CASE_ONE_BLANK: (("Lia", 1), ("Kiko", BLANK), ("Zeca", 41)),
    CASE_COMPLETE: (("Mochi", 5), ("Luna_01", 0), ("Nina", 3)),
    CASE_TWO_BLANKS: (("Rex", BLANK), ("Bia", 7), ("Tom", BLANK)),
}
CARDS_PER_LINE = 2
# No `matches` at all: a mistake nobody planned for, which must still show up.
SURPRISE_LINES: tuple[str, ...] = (
    "players = [",
    '    {"name": "Lia", "matches": "1"}, {"name": "Pipo"},',
    '    {"name": "Zeca", "matches": "41"},',
    "]",
)


def _printed(cards: tuple[tuple[str, int | str], ...]) -> str:
    filled = [int(matches) for _name, matches in cards if matches != BLANK]
    total = sum(1 for matches in filled if matches > 0)
    return PRINTED_REPORT.format(total=total, skipped=len(cards) - len(filled))


CASES: tuple[FileCase, ...] = (
    *(
        FileCase(case_id, card_lines("players", cards, CARDS_PER_LINE), _printed(cards))
        for case_id, cards in CARDS.items()
    ),
    FileCase(CASE_SURPRISE, SURPRISE_LINES, SURPRISE),
)

# How the report of `CASE_TWO_BLANKS` starts when the blanks count as players, and ends when nobody counts them.
EVERYONE_COUNTED = f"{len(CARDS[CASE_TWO_BLANKS])} "
NOTHING_SKIPPED = "skipped: 0"

BLOCK_KEY_ERROR = "key_error"
BLOCK_ANY_ERROR = "any_error"
BLOCK_TYPE_ERROR = "type_error"
BLOCK_VALUE_ERROR = "value_error"
BLOCK_PASS = "pass"
BLOCK_COUNT_PLAYER = "count_player"
BLOCK_COUNT_SKIPPED = "count_skipped"
BLOCK_ONLY_ONE = "only_one"

EXCEPT_BLOCKS: tuple[str, ...] = (BLOCK_KEY_ERROR, BLOCK_ANY_ERROR, BLOCK_TYPE_ERROR, BLOCK_VALUE_ERROR)
SKIP_BLOCKS: tuple[str, ...] = (BLOCK_PASS, BLOCK_COUNT_PLAYER, BLOCK_COUNT_SKIPPED, BLOCK_ONLY_ONE)
BLOCK_CODE: dict[str, str] = {
    BLOCK_KEY_ERROR: "except KeyError:",
    BLOCK_ANY_ERROR: "except:",
    BLOCK_TYPE_ERROR: "except TypeError:",
    BLOCK_VALUE_ERROR: "except ValueError:",
    BLOCK_PASS: "pass",
    BLOCK_COUNT_PLAYER: "total = total + 1",
    BLOCK_COUNT_SKIPPED: "skipped = skipped + 1",
    BLOCK_ONLY_ONE: "skipped = 1",
}

SLOTS: tuple[PieceSlot, ...] = (
    PieceSlot(
        LINE_EXCEPT,
        EXCEPT_INDENT,
        "",
        BLOCK_CODE[BLOCK_KEY_ERROR],
        BLOCK_KEY_ERROR,
        EXCEPT_BLOCKS,
        lines_above=LINES_ABOVE,
    ),
    PieceSlot(LINE_SKIP, SKIP_INDENT, "", BLOCK_CODE[BLOCK_PASS], BLOCK_PASS, SKIP_BLOCKS),
)

ERR_NO_EXCEPT = "NO_EXCEPT"
ERR_NO_ACTION = "NO_ACTION"
ERR_OTHER_ERROR = "OTHER_ERROR"
ERR_PYTHON = "PYTHON"
ERR_CATCHES_ALL = "CATCHES_ALL"
ERR_NOT_COUNTED = "NOT_COUNTED"
ERR_COUNTED_AS_PLAYER = "COUNTED_AS_PLAYER"
ERR_WRONG_COUNT = "WRONG_COUNT"

ERROR_MENTOR_DISPATCH: dict[str, MentorPose] = {
    ERR_NO_EXCEPT: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_NO_ACTION: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_OTHER_ERROR: (MENTOR_YARA, EXPR_SMUG),
    ERR_PYTHON: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_CATCHES_ALL: (MENTOR_YARA, EXPR_SHOCK),
    ERR_NOT_COUNTED: (MENTOR_YARA, EXPR_SMUG),
    ERR_COUNTED_AS_PLAYER: (MENTOR_YARA, EXPR_SHOCK),
    ERR_WRONG_COUNT: (MENTOR_YARA, EXPR_EXPLAINING),
}


def reward_surprise(row: OutputRow) -> OutputRow:
    """The mistake nobody planned for must stop the file, never be skipped."""
    return reward_expected_error(row, ErrorKind.KEY, SURPRISE) if row.case_id == CASE_SURPRISE else row


def _diagnose_report(rows: list[OutputRow]) -> str:
    """The file ran to the end with the right `except`: what is wrong with its two numbers?"""
    printed = next(row.actual or "" for row in rows if row.case_id == CASE_TWO_BLANKS)
    checks = (
        (printed.startswith(EVERYONE_COUNTED), ERR_COUNTED_AS_PLAYER),
        (printed.endswith(NOTHING_SKIPPED), ERR_NOT_COUNTED),
    )
    return first_match(checks, ERR_WRONG_COUNT)


def diagnose(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
    """Why the report cannot be trusted, or None when it skips, counts and hides nothing else."""
    if all(row.status == STATUS_PASS for row in rows):
        return None
    except_line, skip_line = (code_only(piece).strip() for piece in pieces)
    error = python_error(rows)
    surprise = next(row for row in rows if row.case_id == CASE_SURPRISE)
    checks = (
        (not except_line, ERR_NO_EXCEPT),
        (not skip_line, ERR_NO_ACTION),
        (error is not None and error.kind is ErrorKind.VALUE, ERR_OTHER_ERROR),
        (error is not None, ERR_PYTHON),
        (surprise.status != STATUS_PASS, ERR_CATCHES_ALL),
    )
    return first_match(checks, "") or _diagnose_report(rows)
