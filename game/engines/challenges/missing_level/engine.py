"""`MissingLevelEngine`: asks three groups of cards for a level that some of them never had."""

from engines.challenges.missing_level.content import MISSING_LEVEL_DEFINITION
from engines.challenges.missing_level.rules import (
    BLOCK_CODE,
    CASES,
    CLOSING_LINES,
    ERROR_MENTOR_DISPATCH,
    SLOTS,
    diagnose,
)
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_02.ep1 import MISSING_LEVEL
from engines.screenplay.ui_labels import MISSING_LEVEL_EXPECTED


class MissingLevelEngine(FixedCasesEngine):
    """Challenge 2.1 B: `.get` with a reserve value, so a missing field becomes visible."""

    definition = MISSING_LEVEL_DEFINITION
    feedback_messages = MISSING_LEVEL.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = MISSING_LEVEL_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
