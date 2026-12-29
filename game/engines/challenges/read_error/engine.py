"""`ReadErrorEngine`: runs the player's file and says how far the hunt for wrong names has gone."""

from engines.challenges.read_error.content import READ_ERROR_DEFINITION
from engines.challenges.read_error.rules import BLOCK_CODE, ERROR_MENTOR_DISPATCH, SLOTS, diagnose
from engines.challenges.shared.crooked_names import CROOKED_NAME_CASES
from engines.core.contracts import STATUS_PASS, ChallengeResult
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep2 import READ_ERROR
from engines.screenplay.ui_labels import READ_ERROR_EXPECTED


class ReadErrorEngine(FixedCasesEngine):
    """Challenge 1.2 B: the last line of the error says what, the line number says where."""

    definition = READ_ERROR_DEFINITION
    feedback_messages = READ_ERROR.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CROOKED_NAME_CASES
    given_lines = CROOKED_NAME_CASES[0].given_lines
    block_codes = BLOCK_CODE
    expected_text = READ_ERROR_EXPECTED

    def flagged_line_id(self, result: ChallengeResult) -> str | None:
        """Never marks a line: the error in the terminal already says which one, and reading it is the lesson."""
        return None

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return None if all(row.status == STATUS_PASS for row in rows) else diagnose(rows)
