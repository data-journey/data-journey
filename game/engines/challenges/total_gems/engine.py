"""`TotalGemsEngine`: adds the sales of two stores for three days, with the player's line."""

from engines.challenges.total_gems.content import TOTAL_GEMS_DEFINITION
from engines.challenges.total_gems.rules import BLOCK_CODE, CASES, ERROR_MENTOR_DISPATCH, PRINT_LINE, SLOTS, diagnose
from engines.core.contracts import STATUS_PASS
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep3 import TOTAL_GEMS
from engines.screenplay.ui_labels import TOTAL_GEMS_EXPECTED


class TotalGemsEngine(FixedCasesEngine):
    """Challenge 1.3 A: each text becomes a number before the `+`."""

    definition = TOTAL_GEMS_DEFINITION
    feedback_messages = TOTAL_GEMS.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = TOTAL_GEMS_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return None if all(row.status == STATUS_PASS for row in rows) else diagnose(rows, pieces[0])
