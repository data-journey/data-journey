"""`PlayerCardEngine`: runs the player's line on three cards."""

from engines.challenges.player_card.content import PLAYER_CARD_DEFINITION
from engines.challenges.player_card.rules import BLOCK_CODE, CASES, ERROR_MENTOR_DISPATCH, PRINT_LINE, SLOTS, diagnose
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep7 import PLAYER_CARD
from engines.screenplay.ui_labels import PLAYER_CARD_EXPECTED


class PlayerCardEngine(FixedCasesEngine):
    """Challenge 1.7 A: a field is read by the name of its key, not by its position."""

    definition = PLAYER_CARD_DEFINITION
    feedback_messages = PLAYER_CARD.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = PLAYER_CARD_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
