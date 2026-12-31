"""`WeeklyReportEngine`: cleans, checks, keeps and reports the players of three servers."""

from engines.challenges.weekly_report.content import WEEKLY_REPORT_DEFINITION
from engines.challenges.weekly_report.rules import (
    BLOCK_CODE,
    CASES,
    ERROR_MENTOR_DISPATCH,
    PRINT_LINE,
    SLOTS,
    diagnose,
)
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep9 import WEEKLY_REPORT
from engines.screenplay.ui_labels import WEEKLY_REPORT_EXPECTED


class WeeklyReportEngine(FixedCasesEngine):
    """Challenge 1.9 B: one line for each day of the week, all in the same file."""

    definition = WEEKLY_REPORT_DEFINITION
    feedback_messages = WEEKLY_REPORT.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = WEEKLY_REPORT_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces)
