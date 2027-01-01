"""`StopReportEngine`: the report that refuses to go out with a total that does not match."""

from engines.challenges.stop_report.content import STOP_REPORT_DEFINITION
from engines.challenges.stop_report.rules import (
    BLOCK_CODE,
    CASES,
    CLOSING_LINES,
    ERROR_MENTOR_DISPATCH,
    SLOTS,
    diagnose,
    reward_stop,
)
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_02.ep9 import STOP_REPORT
from engines.screenplay.ui_labels import STOP_REPORT_EXPECTED


class StopReportEngine(FixedCasesEngine):
    """Challenge 2.9 A: stop on purpose, with a message."""

    definition = STOP_REPORT_DEFINITION
    feedback_messages = STOP_REPORT.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = STOP_REPORT_EXPECTED

    def _run_cases(self, lines_below: list[str]) -> list[OutputRow]:
        """For a total that does not match, stopping is the right ending."""
        return [reward_stop(row) for row in super()._run_cases(lines_below)]

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
