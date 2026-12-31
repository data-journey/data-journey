"""`FirstFunctionEngine`: runs one function on the players of three servers."""

from engines.challenges.first_function.content import FIRST_FUNCTION_DEFINITION
from engines.challenges.first_function.rules import (
    BLOCK_CODE,
    CASES,
    ERROR_MENTOR_DISPATCH,
    PRINT_LINE,
    SLOTS,
    diagnose,
)
from engines.challenges.shared.named_function_engine import NamedFunctionEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep8 import FIRST_FUNCTION
from engines.screenplay.ui_labels import FIRST_FUNCTION_EXPECTED


class FirstFunctionEngine(NamedFunctionEngine):
    """Challenge 1.8 A: nine copies of the same block become one function."""

    definition = FIRST_FUNCTION_DEFINITION
    feedback_messages = FIRST_FUNCTION.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slot_templates = SLOTS
    case_templates = CASES
    closing_templates = (PRINT_LINE,)
    block_templates = BLOCK_CODE
    expected_text = FIRST_FUNCTION_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces, self.function_name)
