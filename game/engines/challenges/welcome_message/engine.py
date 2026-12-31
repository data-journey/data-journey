"""`WelcomeMessageEngine`: sends the player's message to three test accounts and explains the first mistake."""

from engines.challenges.welcome_message.content import WELCOME_MESSAGE_DEFINITION
from engines.challenges.welcome_message.rules import (
    ACCOUNTS,
    BLOCK_CODE,
    ERR_GLUED_TEXT,
    ERR_PYTHON,
    ERROR_MENTOR_DISPATCH,
    LINE_MESSAGE,
    SLOTS,
    STORE_LINE,
    diagnose_output,
    has_value_in_f_string,
    welcome_for,
)
from engines.core.contracts import STATUS_PASS, ChallengeResult
from engines.core.fixed_cases import FileCase, FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep1 import WELCOME_MESSAGE
from engines.screenplay.ui_labels import WELCOME_EXPECTED

ACCOUNT_CASES: tuple[FileCase, ...] = tuple(
    FileCase(name, (STORE_LINE.format(name=name),), welcome_for(name)) for name in ACCOUNTS
)


class WelcomeMessageEngine(FixedCasesEngine):
    """Challenge 1.1 B: one f-string that welcomes every account by its own name."""

    definition = WELCOME_MESSAGE_DEFINITION
    feedback_messages = WELCOME_MESSAGE.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = ACCOUNT_CASES
    given_lines = ACCOUNT_CASES[0].given_lines
    block_codes = BLOCK_CODE
    expected_text = WELCOME_EXPECTED

    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        """There is only one line to blame."""
        return LINE_MESSAGE if result.error_code else None

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        if any(row.error for row in rows):
            return ERR_PYTHON
        if any(row.status != STATUS_PASS for row in rows):
            return diagnose_output(rows, pieces[0])
        return None if has_value_in_f_string(self.slots[0].code(pieces[0])) else ERR_GLUED_TEXT
