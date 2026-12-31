"""`PlayerStackEngine`: runs the line inside the loop on three stacks of cards."""

from engines.challenges.player_stack.content import PLAYER_STACK_DEFINITION
from engines.challenges.player_stack.rules import BLOCK_CODE, CASES, ERROR_MENTOR_DISPATCH, PRINT_LINE, SLOTS, diagnose
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep7 import PLAYER_STACK
from engines.screenplay.ui_labels import PLAYER_STACK_EXPECTED


class PlayerStackEngine(FixedCasesEngine):
    """Challenge 1.7 B: the `for` goes card by card and opens the same key on each."""

    definition = PLAYER_STACK_DEFINITION
    feedback_messages = PLAYER_STACK.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = PLAYER_STACK_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
