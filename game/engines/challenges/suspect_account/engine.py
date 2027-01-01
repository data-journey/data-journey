"""`SuspectAccountEngine`: makes three suspect cards out of the `Player` of another file."""

from engines.challenges.suspect_account.content import SUSPECT_ACCOUNT_DEFINITION
from engines.challenges.suspect_account.rules import (
    BLOCK_CODE,
    CASES,
    CLOSING_LINES,
    ERROR_MENTOR_DISPATCH,
    SLOTS,
    diagnose,
)
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_02.ep8 import SUSPECT_ACCOUNT
from engines.screenplay.ui_labels import SUSPECT_ACCOUNT_EXPECTED


class SuspectAccountEngine(FixedCasesEngine):
    """Challenge 2.8 A: a class that starts from `Player` and adds a reason."""

    definition = SUSPECT_ACCOUNT_DEFINITION
    feedback_messages = SUSPECT_ACCOUNT.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = SUSPECT_ACCOUNT_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
