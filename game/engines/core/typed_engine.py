"""`TypedPieceEngine`: contract of the challenges where the player writes one piece of each line.

The rest of the line is ready, so a beginner types little and the code still runs for real in
`engines.python_runner`. The same pieces can be built with blocks (`PieceSlot.blocks`).
"""

import re
from abc import abstractmethod
from dataclasses import dataclass

from engines.core.base import BaseChallengeEngine
from engines.core.contracts import STATUS_FAIL, STATUS_PASS, ChallengeResult, ResultRow
from engines.python_runner.errors import RunError
from engines.python_runner.runner import RunOutcome

# Fits the longest line of the chapter with its indentation typed as spaces: the clean name of 1.9 (41).
MAX_PIECE_CHARS = 48
SPACE_MARK = "·"
# One level of indentation, the way Python and the Notebook write it.
INDENT = " " * 4
_TEXT_OR_COMMENT = re.compile(r"""\"[^\"]*\"|'[^']*'|#.*""")


@dataclass(frozen=True)
class PieceSlot:
    """One line of the file: fixed code around the piece the player writes.

    `blocks` are the tokens offered by "build with blocks"; `starter_block` writes the same as `starter`.
    `lines_above` are read-only lines between this one and the previous slot, such as the `for` of a loop.
    `max_indent` above 0 lets the player indent the line (from 1.7 on); it starts with no indentation.
    """

    line_id: str
    prefix: str
    suffix: str
    starter: str
    starter_block: str
    blocks: tuple[str, ...]
    lines_above: tuple[str, ...] = ()
    max_indent: int = 0

    def code(self, piece: str) -> str:
        return f"{self.prefix}{piece}{self.suffix}"


@dataclass(frozen=True)
class TypedSubmission:
    """The piece written in each line, in file order, and the name on the player's badge."""

    pieces: tuple[str, ...]
    player_name: str


@dataclass(frozen=True, kw_only=True)
class OutputRow(ResultRow):
    """One test: what the code should print and what came out (`error` when Python stopped)."""

    case_id: str
    expected: str
    actual: str | None = None
    error: RunError | None = None


class TypedPieceEngine(BaseChallengeEngine):
    """What `TypedEditorSession` needs from an engine, besides the common interface.

    `given_lines` open the file and `closing_lines` end it. Both are read-only: the code around the lesson.
    """

    slots: tuple[PieceSlot, ...]
    given_lines: tuple[str, ...] = ()
    closing_lines: tuple[str, ...] = ()

    @abstractmethod
    def block_code(self, token: str, player_name: str) -> str:
        """The code a block writes."""

    @abstractmethod
    def expected_rows(self, player_name: str) -> list[OutputRow]:
        """The tests before running: expected values for this player and no result."""

    @abstractmethod
    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        """Line to blame for a failed result, or None."""

    def lines_below(self, pieces: tuple[str, ...]) -> list[str]:
        """The file after the given lines, with the player's pieces in place."""
        written = []
        for slot, piece in zip(self.slots, pieces, strict=True):
            written += [*slot.lines_above, slot.code(piece)]
        return [*written, *self.closing_lines]

    def line_id_of_error(self, rows: list[OutputRow]) -> str | None:
        """The editable line where Python stopped; None without an error or on a read-only line."""
        error = python_error(rows)
        line_no = error.line_no if error else None
        last_line_no = len(self.given_lines)
        for slot in self.slots:
            last_line_no += len(slot.lines_above) + 1
            if last_line_no == line_no:
                return slot.line_id
        return None


def tested_row(row: OutputRow, outcome: RunOutcome) -> OutputRow:
    """`row` with what the code printed; it passes only with the exact text and no Python error."""
    actual = "\n".join(outcome.output)
    passed = outcome.error is None and actual == row.expected
    return OutputRow(
        status=STATUS_PASS if passed else STATUS_FAIL,
        case_id=row.case_id,
        expected=row.expected,
        actual=actual,
        error=outcome.error,
    )


def first_match(checks: tuple[tuple[bool, str], ...], default: str) -> str:
    """Error code of the first check that applies: the order of the checks is the priority."""
    return next((error_code for applies, error_code in checks if applies), default)


def python_error(rows: list[OutputRow]) -> RunError | None:
    """The first error Python gave in the tests, or None when every one ran to the end."""
    return next((row.error for row in rows if row.error), None)


# `=>` and `=<`: the symbol typed back to front.
SWAPPED_SYMBOL = re.compile(r"=[<>]")


def code_only(piece: str) -> str:
    """`piece` without its texts and comments, for the checks that look for a symbol or a word."""
    return _TEXT_OR_COMMENT.sub("", piece)


def is_blank(piece: str) -> bool:
    """Nothing written, or only a comment. A text between quotes is not blank."""
    return not _TEXT_OR_COMMENT.sub(lambda found: "" if found[0].startswith("#") else found[0], piece).strip()


def show_spaces(text: str) -> str:
    """Make every space visible, so "one space too many" can be seen in the result."""
    return text.replace(" ", SPACE_MARK)
