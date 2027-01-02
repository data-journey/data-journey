"""`SortCardsEngine`: puts whole cards in order by one of their fields."""

from engines.challenges.sort_cards.content import SORT_CARDS_DEFINITION
from engines.challenges.sort_cards.rules import (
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
from engines.screenplay.chapter_02.ep2 import SORT_CARDS
from engines.screenplay.ui_labels import SORT_CARDS_EXPECTED


class SortCardsEngine(FixedCasesEngine):
    """Challenge 2.2 B: a `lambda` tells `sorted` which field to compare; ties keep the order of arrival."""

    definition = SORT_CARDS_DEFINITION
    feedback_messages = SORT_CARDS.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = SORT_CARDS_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
