"""`ImportHourEngine`: runs the report against three versions of the file it imports."""

from engines.challenges.import_hour.content import IMPORT_HOUR_DEFINITION
from engines.challenges.import_hour.rules import (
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
from engines.screenplay.chapter_02.ep5 import IMPORT_HOUR
from engines.screenplay.ui_labels import IMPORT_HOUR_EXPECTED


class ImportHourEngine(FixedCasesEngine):
    """Challenge 2.5 A: the function comes from its own file, never from a copy."""

    definition = IMPORT_HOUR_DEFINITION
    feedback_messages = IMPORT_HOUR.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = IMPORT_HOUR_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
