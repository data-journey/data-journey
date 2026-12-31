"""`PartyListEngine`: runs the player's two lines on three small lists."""

from engines.challenges.party_list.content import PARTY_LIST_DEFINITION
from engines.challenges.party_list.rules import BLOCK_CODE, CASES, ERROR_MENTOR_DISPATCH, PRINT_LINE, SLOTS, diagnose
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep6 import PARTY_LIST
from engines.screenplay.ui_labels import PARTY_LIST_EXPECTED


class PartyListEngine(FixedCasesEngine):
    """Challenge 1.6 B: an empty list outside the loop and `append` behind the filter."""

    definition = PARTY_LIST_DEFINITION
    feedback_messages = PARTY_LIST.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = PARTY_LIST_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces)
