"""`PlayerStatusEngine`: asks the player's `elif` about four accounts, from today to eight days away."""

from engines.challenges.player_status.content import PLAYER_STATUS_DEFINITION
from engines.challenges.player_status.rules import (
    BLOCK_CODE,
    CASES,
    ERROR_MENTOR_DISPATCH,
    LAST_BRANCH,
    SLOTS,
    diagnose_python,
    diagnose_statuses,
)
from engines.core.contracts import STATUS_PASS
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep4 import PLAYER_STATUS
from engines.screenplay.ui_labels import PLAYER_STATUS_EXPECTED


class PlayerStatusEngine(FixedCasesEngine):
    """Challenge 1.4 A: two whole lines, one question and what happens when it fits."""

    definition = PLAYER_STATUS_DEFINITION
    feedback_messages = PLAYER_STATUS.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = LAST_BRANCH
    block_codes = BLOCK_CODE
    expected_text = PLAYER_STATUS_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        if any(row.error for row in rows):
            return diagnose_python(rows, pieces)
        if all(row.status == STATUS_PASS for row in rows):
            return None
        return diagnose_statuses(rows, pieces)
