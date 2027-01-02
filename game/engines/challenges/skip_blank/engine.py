"""`SkipBlankEngine`: the same report over complete cards, blank ones and one nobody planned for."""

from engines.challenges.skip_blank.content import SKIP_BLANK_DEFINITION
from engines.challenges.skip_blank.rules import (
    BLOCK_CODE,
    CASES,
    ERROR_MENTOR_DISPATCH,
    PRINT_LINE,
    SLOTS,
    diagnose,
    reward_surprise,
)
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_02.ep1 import SKIP_BLANK
from engines.screenplay.ui_labels import SKIP_BLANK_EXPECTED


class SkipBlankEngine(FixedCasesEngine):
    """Challenge 2.1 A: `except ValueError` keeps the report going, and the skipped cards are counted."""

    definition = SKIP_BLANK_DEFINITION
    feedback_messages = SKIP_BLANK.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = SKIP_BLANK_EXPECTED

    def _run_cases(self, lines_below: list[str]) -> list[OutputRow]:
        return [reward_surprise(row) for row in super()._run_cases(lines_below)]

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces)
