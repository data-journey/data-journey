"""`TypedPieceEngine`: contract of the challenges where the player writes one piece of each line.

The rest of the line is ready, so a beginner types little and the code still runs for real in
`engines.python_runner`. The same pieces can be built with blocks (`PieceSlot.blocks`).
"""

from abc import abstractmethod
from dataclasses import dataclass

from engines.core.base import BaseChallengeEngine
from engines.core.contracts import ChallengeResult, ResultRow
from engines.python_runner.errors import RunError

MAX_PIECE_CHARS = 32
SPACE_MARK = "·"


@dataclass(frozen=True)
class PieceSlot:
    """One line of the file: fixed code around the piece the player writes.

    `blocks` are the tokens offered by "build with blocks"; `starter_block` writes the same as `starter`.
    """

    line_id: str
    prefix: str
    suffix: str
    starter: str
    starter_block: str
    blocks: tuple[str, ...]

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
    """What `TypedEditorSession` needs from an engine, besides the common interface."""

    slots: tuple[PieceSlot, ...]

    @abstractmethod
    def block_code(self, token: str, player_name: str) -> str:
        """The code a block writes."""

    @abstractmethod
    def expected_rows(self, player_name: str) -> list[OutputRow]:
        """The tests before running: expected values for this player and no result."""

    @abstractmethod
    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        """Line to blame for a failed result, or None."""


def show_spaces(text: str) -> str:
    """Make every space visible, so "one space too many" can be seen in the result."""
    return text.replace(" ", SPACE_MARK)
