"""`ReadErrorEngine`: runs the player's file and says how far the hunt for wrong names has gone."""

from engines.challenges.read_error.content import READ_ERROR_DEFINITION
from engines.challenges.read_error.rules import BLOCK_CODE, ERROR_MENTOR_DISPATCH, SLOTS, diagnose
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
from engines.screenplay.chapter_01 import READ_ERROR
from engines.screenplay.ui_labels import READ_ERROR_EXPECTED


class ReadErrorEngine(TypedPieceEngine):
    """Challenge 1.2 B: the last line of the error says what, the line number says where."""

    def __init__(self) -> None:
        self.definition = READ_ERROR_DEFINITION
        self.feedback_messages = READ_ERROR.feedback
        self.error_mentors = ERROR_MENTOR_DISPATCH
        self.pass_mentors = PASS_MENTORS_LIA
        self.slots = SLOTS
        self.given_lines = (FIRST_STORE_LINE,)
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
        return (resolve_localized(READ_ERROR_EXPECTED, language),)

    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        """Never marks a line: the error in the terminal already says which one, and reading it is the lesson."""
        return None

    # Evaluation -----------------------------------------------------------------------------
    def evaluate(
        self,
        submission: TypedSubmission,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Run the same file once per account."""
        active_language = normalize_language(language)
        rows = run_for_each_account(self.lines_below(submission.pieces))
        if any(row.status != STATUS_PASS for row in rows):
            return self._failure(diagnose(rows), rows, active_language)
        return self._success(rows, max_hint_tier, active_language)
