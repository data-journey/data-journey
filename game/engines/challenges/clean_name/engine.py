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
from engines.challenges.shared.crooked_names import CROOKED_NAME_CASES
from engines.core.contracts import STATUS_PASS
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep2 import CLEAN_NAME
from engines.screenplay.ui_labels import CLEAN_NAME_EXPECTED


class CleanNameEngine(FixedCasesEngine):
    """Challenge 1.2 A: `strip` and `lower`, in any order, each result stored back in the variable."""

    definition = CLEAN_NAME_DEFINITION
    feedback_messages = CLEAN_NAME.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CROOKED_NAME_CASES
    given_lines = CROOKED_NAME_CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = CLEAN_NAME_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        if any(row.error for row in rows):
            return diagnose_python(rows, pieces)
        if all(row.status == STATUS_PASS for row in rows):
            return None
        return diagnose_names(rows)
