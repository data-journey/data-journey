"""`ReadCsvEngine`: reads three players from a file with commas inside the names."""

from engines.challenges.read_csv.content import READ_CSV_DEFINITION
from engines.challenges.read_csv.rules import (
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
from engines.screenplay.chapter_02.ep6 import READ_CSV
from engines.screenplay.ui_labels import READ_CSV_EXPECTED


class ReadCsvEngine(FixedCasesEngine):
    """Challenge 2.6 A: the reader respects the quotes, the plain cut does not."""

    definition = READ_CSV_DEFINITION
    feedback_messages = READ_CSV.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = READ_CSV_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
