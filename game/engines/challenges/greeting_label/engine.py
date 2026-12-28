"""`GreetingLabelEngine`: runs the player's two lines for two names and explains the first mistake."""

import json

from engines.challenges.greeting_label.content import GREETING_LABEL_DEFINITION
from engines.challenges.greeting_label.rules import (
    BLOCK_BARE_NAME,
    BLOCK_LABEL,
    BLOCK_QUOTED_LABEL,
    BLOCK_QUOTED_NAME,
    BLOCK_VISITOR,
    CASE_OTHER,
    CASE_PLAYER,
    ERR_NAME_WITHOUT_QUOTES,
    ERR_PYTHON,
    ERR_TEXT_DIFFERS,
    ERROR_MENTOR_DISPATCH,
    LINE_BY_ERROR,
    LINE_NAME,
    LINE_PRINT,
    SLOTS,
    VARIABLE_NAME,
    VISITOR,
    diagnose_output,
    greeting_for,
    other_name,
)
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    NO_HINT,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow, TypedPieceEngine, TypedSubmission
from engines.progression.player_name import DEFAULT_PLAYER_NAME
from engines.python_runner.runner import RunOutcome, run_code
from engines.screenplay.chapter_01 import GREETING_LABEL
from engines.screenplay.ui_labels import GREETING_EXPECTED, YOUR_NAME


def quoted(text: str) -> str:
    """`text` as a Python string in double quotes, whatever is written on the badge."""
    return json.dumps(text, ensure_ascii=False)


class GreetingLabelEngine(TypedPieceEngine):
    """Challenge 1.1 A: store the name in `player_name` and print the variable."""

    def __init__(self) -> None:
        self.definition = GREETING_LABEL_DEFINITION
        self.feedback_messages = GREETING_LABEL.feedback
        self.error_mentors = ERROR_MENTOR_DISPATCH
        self.pass_mentors = PASS_MENTORS_LIA
        self.slots = SLOTS
        # The scene is about the player's name: this challenge reads no game table.
        self.items: tuple[object, ...] = ()

    # Contract of the editor --------------------------------------------------------------
    def default_submission(self) -> TypedSubmission:
        return TypedSubmission(tuple(slot.starter for slot in self.slots), DEFAULT_PLAYER_NAME)

    def block_code(self, token: str, player_name: str) -> str:
        return {
            BLOCK_QUOTED_NAME: quoted(player_name),
            BLOCK_BARE_NAME: player_name,
            BLOCK_LABEL: VARIABLE_NAME,
            BLOCK_QUOTED_LABEL: quoted(VARIABLE_NAME),
            BLOCK_VISITOR: quoted(VISITOR),
        }[token]

    def expected_rows(self, player_name: str) -> list[OutputRow]:
        names = ((CASE_PLAYER, player_name), (CASE_OTHER, other_name(player_name)))
        return [
            OutputRow(status=STATUS_PENDING, case_id=case_id, expected=greeting_for(name)) for case_id, name in names
        ]

    def pending_rows(self) -> list[OutputRow]:
        return self.expected_rows(DEFAULT_PLAYER_NAME)

    def expected_lines(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        greeting = greeting_for(resolve_localized(YOUR_NAME, language))
        return (resolve_localized(GREETING_EXPECTED, language).format(greeting=greeting),)

    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        rows = result.rows_preview
        if result.error_code == ERR_PYTHON:
            line_no = next((row.error.line_no for row in rows if row.error), None)
            return self.slots[line_no - 1].line_id if line_no else None
        if result.error_code == ERR_TEXT_DIFFERS:
            return LINE_NAME if rows[-1].status == STATUS_PASS else LINE_PRINT
        return LINE_BY_ERROR.get(result.error_code)

    # Evaluation -----------------------------------------------------------------------------
    def _run(self, name_piece: str, print_piece: str) -> RunOutcome:
        name_slot, print_slot = self.slots
        return run_code(f"{name_slot.code(name_piece)}\n{print_slot.code(print_piece)}")

    @staticmethod
    def _tested_row(row: OutputRow, outcome: RunOutcome) -> OutputRow:
        actual = "\n".join(outcome.output)
        passed = outcome.error is None and actual == row.expected
        return OutputRow(
            status=STATUS_PASS if passed else STATUS_FAIL,
            case_id=row.case_id,
            expected=row.expected,
            actual=actual,
            error=outcome.error,
        )

    @staticmethod
    def _find_error(rows: list[OutputRow], stored: object, name_piece: str, player_name: str) -> str | None:
        """First mistake, from the most basic to the most subtle; None when both people were greeted."""
        # `7` or `True` are valid Python, but not a text: the lesson is about the quotes.
        is_other_type = stored is not None and not isinstance(stored, str)
        if name_piece.strip() == player_name or is_other_type:
            return ERR_NAME_WITHOUT_QUOTES
        if any(row.error for row in rows):
            return ERR_PYTHON
        if all(row.status == STATUS_PASS for row in rows):
            return None
        return diagnose_output(rows, stored, player_name)

    def evaluate(
        self,
        submission: TypedSubmission,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Run the code as written, then the same `print` with another name stored."""
        active_language = normalize_language(language)
        name_piece, print_piece = submission.pieces
        player_name = submission.player_name
        own_run = self._run(name_piece, print_piece)
        other_run = self._run(quoted(other_name(player_name)), print_piece)
        rows = [
            self._tested_row(row, outcome)
            for row, outcome in zip(self.expected_rows(player_name), (own_run, other_run), strict=True)
        ]
        error_code = self._find_error(rows, own_run.variables.get(VARIABLE_NAME), name_piece, player_name)
        if error_code is not None:
            return self._failure(error_code, rows, active_language)
        return self._success(rows, max_hint_tier, active_language)
