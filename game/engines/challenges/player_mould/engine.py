"""`PlayerMouldEngine`: makes three cards and reads what each one kept."""

from engines.challenges.player_mould.content import PLAYER_MOULD_DEFINITION
from engines.challenges.player_mould.rules import (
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
from engines.screenplay.chapter_02.ep7 import PLAYER_MOULD
from engines.screenplay.ui_labels import PLAYER_MOULD_EXPECTED


class PlayerMouldEngine(FixedCasesEngine):
    """Challenge 2.7 A: a class keeps together what the four lists mixed up."""

    definition = PLAYER_MOULD_DEFINITION
    feedback_messages = PLAYER_MOULD.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = PLAYER_MOULD_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces)
