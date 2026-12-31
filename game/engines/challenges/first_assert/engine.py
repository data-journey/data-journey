"""`FirstAssertEngine`: runs the test of the player on one right function and two broken ones."""

from engines.challenges.first_assert.content import FIRST_ASSERT_DEFINITION
from engines.challenges.first_assert.rules import (
    BLOCK_CODE,
    CASES,
    ERROR_MENTOR_DISPATCH,
    PRINT_LINE,
    SLOTS,
    diagnose,
    reward_caught_bug,
)
from engines.challenges.shared.named_function_engine import NamedFunctionEngine
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep9 import FIRST_ASSERT
from engines.screenplay.ui_labels import FIRST_ASSERT_EXPECTED


class FirstAssertEngine(NamedFunctionEngine):
    """Challenge 1.9 A: the test must stay quiet for the right function and stop the broken ones."""

    definition = FIRST_ASSERT_DEFINITION
    feedback_messages = FIRST_ASSERT.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slot_templates = SLOTS
    case_templates = CASES
    closing_templates = (PRINT_LINE,)
    block_templates = BLOCK_CODE
    expected_text = FIRST_ASSERT_EXPECTED

    def _run_cases(self, lines_below: list[str]) -> list[OutputRow]:
        """In a broken function, the `AssertionError` is what the test should give."""
        return [reward_caught_bug(row) for row in super()._run_cases(lines_below)]

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
