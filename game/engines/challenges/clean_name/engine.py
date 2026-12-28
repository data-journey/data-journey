"""`CleanNameEngine`: runs the player's two cleaning lines for three crooked names."""

from engines.challenges.clean_name.content import CLEAN_NAME_DEFINITION
from engines.challenges.clean_name.rules import (
    BLOCK_CODE,
    ERROR_MENTOR_DISPATCH,
    PRINT_LINE,
    SLOTS,
    diagnose_names,
    diagnose_python,
)
from engines.challenges.shared.crooked_names import FIRST_STORE_LINE, expected_welcomes, run_for_each_account
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    NO_HINT,
    STATUS_PASS,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow, TypedPieceEngine, TypedSubmission
from engines.progression.player_name import DEFAULT_PLAYER_NAME
from engines.screenplay.chapter_01 import CLEAN_NAME
from engines.screenplay.ui_labels import CLEAN_NAME_EXPECTED


class CleanNameEngine(TypedPieceEngine):
    """Challenge 1.2 A: `strip` and `lower`, each result stored back in the variable."""

    def __init__(self) -> None:
        self.definition = CLEAN_NAME_DEFINITION
        self.feedback_messages = CLEAN_NAME.feedback
        self.error_mentors = ERROR_MENTOR_DISPATCH
        self.pass_mentors = PASS_MENTORS_LIA
        self.slots = SLOTS
        self.given_lines = (FIRST_STORE_LINE,)
        self.closing_lines = (PRINT_LINE,)
        # The names come from the forum scene: this challenge reads no game table.
        self.items: tuple[object, ...] = ()

    # Contract of the editor --------------------------------------------------------------
    def default_submission(self) -> TypedSubmission:
        return TypedSubmission(tuple(slot.starter for slot in self.slots), DEFAULT_PLAYER_NAME)

    def block_code(self, token: str, player_name: str) -> str:
        return BLOCK_CODE[token]

    def expected_rows(self, player_name: str) -> list[OutputRow]:
        """The accounts are always the same three."""
        return expected_welcomes()

    def pending_rows(self) -> list[OutputRow]:
        return expected_welcomes()

    def expected_lines(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        return (resolve_localized(CLEAN_NAME_EXPECTED, language),)

    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        """Only a Python error has one line to blame: a crooked name may be fixed on either line."""
        return self.line_id_of_error(result.rows_preview)

    # Evaluation -----------------------------------------------------------------------------
    @staticmethod
    def _find_error(rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        if any(row.error for row in rows):
            return diagnose_python(rows, pieces)
        if all(row.status == STATUS_PASS for row in rows):
            return None
        return diagnose_names(rows)

    def evaluate(
        self,
        submission: TypedSubmission,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Run the same file once per account; the order of the two methods does not matter."""
        active_language = normalize_language(language)
        rows = run_for_each_account(self.lines_below(submission.pieces))
        error_code = self._find_error(rows, submission.pieces)
        if error_code is not None:
            return self._failure(error_code, rows, active_language)
        return self._success(rows, max_hint_tier, active_language)
