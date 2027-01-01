"""`WhoCameBackEngine`: opens the text of the game server and keeps who played a second day."""

from engines.challenges.who_came_back.content import WHO_CAME_BACK_DEFINITION
from engines.challenges.who_came_back.rules import (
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
from engines.screenplay.chapter_02.ep6 import WHO_CAME_BACK
from engines.screenplay.ui_labels import WHO_CAME_BACK_EXPECTED


class WhoCameBackEngine(FixedCasesEngine):
    """Challenge 2.6 B: the text becomes lists and dictionaries."""

    definition = WHO_CAME_BACK_DEFINITION
    feedback_messages = WHO_CAME_BACK.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = WHO_CAME_BACK_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces)
