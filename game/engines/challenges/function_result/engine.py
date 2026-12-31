"""`FunctionResultEngine`: keeps outside what the function returns, on three servers."""

from engines.challenges.function_result.content import FUNCTION_RESULT_DEFINITION
from engines.challenges.function_result.rules import (
    BLOCK_CODE,
    CASES,
    ERROR_MENTOR_DISPATCH,
    PRINT_LINE,
    SLOTS,
    diagnose,
)
from engines.challenges.shared.named_function_engine import NamedFunctionEngine
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep8 import FUNCTION_RESULT
from engines.screenplay.ui_labels import FUNCTION_RESULT_EXPECTED


class FunctionResultEngine(NamedFunctionEngine):
    """Challenge 1.8 B: `total` lives inside the function; the result needs a variable outside."""

    definition = FUNCTION_RESULT_DEFINITION
    feedback_messages = FUNCTION_RESULT.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slot_templates = SLOTS
    case_templates = CASES
    closing_templates = (PRINT_LINE,)
    block_templates = BLOCK_CODE
    expected_text = FUNCTION_RESULT_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0], self.function_name)
