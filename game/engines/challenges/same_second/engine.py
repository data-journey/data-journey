"""`SameSecondEngine`: counts how many suspects were born in each second."""

from engines.challenges.same_second.content import SAME_SECOND_DEFINITION
from engines.challenges.same_second.rules import (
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
from engines.screenplay.chapter_02.ep9 import SAME_SECOND
from engines.screenplay.ui_labels import SAME_SECOND_EXPECTED


class SameSecondEngine(FixedCasesEngine):
    """Challenge 2.9 B: no new concept, the whole chapter together."""

    definition = SAME_SECOND_DEFINITION
    feedback_messages = SAME_SECOND.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = SAME_SECOND_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces)
