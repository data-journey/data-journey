"""`PlayerAnswersEngine`: asks each card of the week if that player came back."""

from engines.challenges.player_answers.content import PLAYER_ANSWERS_DEFINITION
from engines.challenges.player_answers.rules import (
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
from engines.screenplay.chapter_02.ep7 import PLAYER_ANSWERS
from engines.screenplay.ui_labels import PLAYER_ANSWERS_EXPECTED


class PlayerAnswersEngine(FixedCasesEngine):
    """Challenge 2.7 B: the rule lives in the card, as a method."""

    definition = PLAYER_ANSWERS_DEFINITION
    feedback_messages = PLAYER_ANSWERS.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = PLAYER_ANSWERS_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
