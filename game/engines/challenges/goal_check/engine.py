"""`GoalCheckEngine`: asks the player's comparison about three days: below, exactly on and above the goal."""

from engines.challenges.goal_check.content import GOAL_CHECK_DEFINITION
from engines.challenges.goal_check.rules import BLOCK_CODE, CASES, ERROR_MENTOR_DISPATCH, PRINT_LINE, SLOTS, diagnose
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_YARA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep3 import GOAL_CHECK
from engines.screenplay.ui_labels import GOAL_CHECK_EXPECTED


class GoalCheckEngine(FixedCasesEngine):
    """Challenge 1.3 B: `>=` answers yes or no, and the exact goal counts as reached."""

    definition = GOAL_CHECK_DEFINITION
    feedback_messages = GOAL_CHECK.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = GOAL_CHECK_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
