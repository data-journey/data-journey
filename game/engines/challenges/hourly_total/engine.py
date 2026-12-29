"""`HourlyTotalEngine`: runs the player's two lines on three small lists."""

from engines.challenges.hourly_total.content import HOURLY_TOTAL_DEFINITION
from engines.challenges.hourly_total.rules import (
    BLOCK_CODE,
    CASES,
    CLOSING_LINES,
    ERROR_MENTOR_DISPATCH,
    SLOTS,
    diagnose,
)
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep6 import HOURLY_TOTAL
from engines.screenplay.ui_labels import HOURLY_TOTAL_EXPECTED


class HourlyTotalEngine(FixedCasesEngine):
    """Challenge 1.6 A: the total starts once, before the loop, and remembers every hour."""

    definition = HOURLY_TOTAL_DEFINITION
    feedback_messages = HOURLY_TOTAL.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = HOURLY_TOTAL_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces)
