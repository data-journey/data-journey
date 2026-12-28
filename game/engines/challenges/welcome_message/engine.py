"""`WelcomeMessageEngine`: sends the player's message to three test accounts and explains the first mistake."""

from engines.challenges.welcome_message.content import WELCOME_MESSAGE_DEFINITION
from engines.challenges.welcome_message.rules import (
    ACCOUNTS,
    BLOCK_CODE,
    ERR_GLUED_TEXT,
    ERR_PYTHON,
    ERROR_MENTOR_DISPATCH,
    FIRST_ACCOUNT,
    LINE_MESSAGE,
    SLOTS,
    STORE_LINE,
    diagnose_output,
    has_value_in_f_string,
    welcome_for,
)
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    NO_HINT,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow, TypedPieceEngine, TypedSubmission, tested_row
from engines.progression.player_name import DEFAULT_PLAYER_NAME
from engines.python_runner.runner import run_code
from engines.screenplay.chapter_01 import WELCOME_MESSAGE
from engines.screenplay.ui_labels import WELCOME_EXPECTED


class WelcomeMessageEngine(TypedPieceEngine):
    """Challenge 1.1 B: one f-string that welcomes every account by its own name."""

    def __init__(self) -> None:
        self.definition = WELCOME_MESSAGE_DEFINITION
        self.feedback_messages = WELCOME_MESSAGE.feedback
        self.error_mentors = ERROR_MENTOR_DISPATCH
        self.pass_mentors = PASS_MENTORS_YARA
        self.slots = SLOTS
        self.given_lines = (STORE_LINE.format(name=FIRST_ACCOUNT),)
        # The accounts are part of the scene: this challenge reads no game table.
        self.items: tuple[object, ...] = ()

    # Contract of the editor --------------------------------------------------------------
    def default_submission(self) -> TypedSubmission:
        return TypedSubmission(tuple(slot.starter for slot in self.slots), DEFAULT_PLAYER_NAME)

    def block_code(self, token: str, player_name: str) -> str:
        return BLOCK_CODE[token]

    def expected_rows(self, player_name: str) -> list[OutputRow]:
        """The accounts are always the same: here the player writes for other people."""
        return [OutputRow(status=STATUS_PENDING, case_id=name, expected=welcome_for(name)) for name in ACCOUNTS]

    def pending_rows(self) -> list[OutputRow]:
        return self.expected_rows(DEFAULT_PLAYER_NAME)

    def expected_lines(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        return (resolve_localized(WELCOME_EXPECTED, language),)

    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        return LINE_MESSAGE if result.error_code else None

    # Evaluation -----------------------------------------------------------------------------
    @staticmethod
    def _find_error(rows: list[OutputRow], message_line: str) -> str | None:
        if any(row.error for row in rows):
            return ERR_PYTHON
        if any(row.status != STATUS_PASS for row in rows):
            return diagnose_output(rows)
        return None if has_value_in_f_string(message_line) else ERR_GLUED_TEXT

    def evaluate(
        self,
        submission: TypedSubmission,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Run the same line once per account, as the welcome service does."""
        active_language = normalize_language(language)
        message_line = self.slots[0].code(submission.pieces[0])
        rows = [
            tested_row(row, run_code(f"{STORE_LINE.format(name=row.case_id)}\n{message_line}"))
            for row in self.pending_rows()
        ]
        error_code = self._find_error(rows, message_line)
        if error_code is not None:
            return self._failure(error_code, rows, active_language)
        return self._success(rows, max_hint_tier, active_language)
