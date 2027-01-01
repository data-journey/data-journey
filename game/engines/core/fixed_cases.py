"""`FixedCasesEngine`: the typed challenges that run the same file once per fixed test case.

A case changes only the read-only lines at the top (which name, which numbers); the player's lines
must work for all of them. Each challenge adds its tables and `find_error`.
"""

from abc import abstractmethod
from dataclasses import dataclass, replace

from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    NO_HINT,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeResult,
    LocalizedText,
    normalize_language,
    resolve_localized,
)
from engines.core.typed_engine import OutputRow, TypedPieceEngine, TypedSubmission, tested_row
from engines.progression.player_name import DEFAULT_PLAYER_NAME
from engines.python_runner.errors import ErrorKind
from engines.python_runner.runner import RunOutcome, run_code


@dataclass(frozen=True)
class FileCase:
    """One test: the lines that open the file and the exact text it must print."""

    case_id: str
    given_lines: tuple[str, ...]
    expected: str
    # The other files of the project in this test, as (name, content): what `import` and `open` find.
    files: tuple[tuple[str, str], ...] = ()


def reward_expected_error(row: OutputRow, kind: ErrorKind, shown: str) -> OutputRow:
    """A test whose right ending is Python stopping with an error of this `kind`, before printing anything."""
    if row.error is None or row.error.kind is not kind or row.actual:
        return row
    return replace(row, status=STATUS_PASS, actual=shown, error=None)


class FixedCasesEngine(TypedPieceEngine):
    """Everything but the diagnosis. The first case is the one shown in the editor."""

    cases: tuple[FileCase, ...]
    block_codes: dict[str, str]
    expected_text: LocalizedText
    # The cases belong to the scene: these challenges read no game table.
    items: tuple[object, ...] = ()

    @abstractmethod
    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        """Error code of the first mistake, or None when the challenge is solved."""

    def default_submission(self) -> TypedSubmission:
        return TypedSubmission(tuple(slot.starter for slot in self.slots), DEFAULT_PLAYER_NAME)

    def block_code(self, token: str, player_name: str) -> str:
        return self.block_codes[token]

    def expected_rows(self, player_name: str) -> list[OutputRow]:
        """The same cases for every player."""
        return self.pending_rows()

    def pending_rows(self) -> list[OutputRow]:
        return [OutputRow(status=STATUS_PENDING, case_id=case.case_id, expected=case.expected) for case in self.cases]

    def expected_lines(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        return (resolve_localized(self.expected_text, language),)

    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        """The line where Python stopped; a wrong text has no line of its own."""
        return self.line_id_of_error(result.rows_preview)

    def _run_cases(self, lines_below: list[str]) -> list[OutputRow]:
        """Test every case. Code too slow for one is not run again: the game would freeze once per case."""
        rows: list[OutputRow] = []
        slow_run: RunOutcome | None = None
        for row, case in zip(self.pending_rows(), self.cases, strict=True):
            outcome = slow_run or run_code("\n".join((*case.given_lines, *lines_below)), dict(case.files))
            if outcome.error is not None and outcome.error.kind is ErrorKind.SLOW:
                slow_run = outcome
            rows.append(tested_row(row, outcome))
        return rows

    def evaluate(
        self,
        submission: TypedSubmission,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Run the same file once per case and explain the first mistake."""
        active_language = normalize_language(language)
        rows = self._run_cases(self.lines_below(submission.pieces))
        error_code = self.find_error(rows, submission.pieces)
        if error_code is not None:
            return self._failure(error_code, rows, active_language)
        return self._success(rows, max_hint_tier, active_language)
