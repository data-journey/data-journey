"""`ActivePlayerEngine`: asks the player's rule about four accounts, one of them a login without a match."""

from engines.challenges.active_player.content import ACTIVE_PLAYER_DEFINITION
from engines.challenges.active_player.rules import (
    BLOCK_CODE,
    CASES,
    ERROR_MENTOR_DISPATCH,
    PRINT_LINE,
    SLOTS,
    diagnose_answers,
    diagnose_python,
)
from engines.core.contracts import STATUS_PASS
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep4 import ACTIVE_PLAYER
from engines.screenplay.ui_labels import ACTIVE_PLAYER_EXPECTED


class ActivePlayerEngine(FixedCasesEngine):
    """Challenge 1.4 B: a recent login and at least one match, both at once."""

    definition = ACTIVE_PLAYER_DEFINITION
    feedback_messages = ACTIVE_PLAYER.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = ACTIVE_PLAYER_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        if any(row.error for row in rows):
            return diagnose_python(rows, pieces)
        if all(row.status == STATUS_PASS for row in rows):
            return None
        return diagnose_answers(rows, pieces)
