"""`ReadHourEngine`: reads the hour of three dates."""

from engines.challenges.read_hour.content import READ_HOUR_DEFINITION
from engines.challenges.read_hour.rules import (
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
from engines.screenplay.chapter_02.ep5 import READ_HOUR
from engines.screenplay.ui_labels import READ_HOUR_EXPECTED


class ReadHourEngine(FixedCasesEngine):
    """Challenge 2.5 B: the text becomes a date, and the date tells its hour."""

    definition = READ_HOUR_DEFINITION
    feedback_messages = READ_HOUR.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = READ_HOUR_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
