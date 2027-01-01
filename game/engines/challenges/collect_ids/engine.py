"""`CollectIdsEngine`: keeps one field of every card, in the same order."""

from engines.challenges.collect_ids.content import COLLECT_IDS_DEFINITION
from engines.challenges.collect_ids.rules import (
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
from engines.screenplay.chapter_02.ep3 import COLLECT_IDS
from engines.screenplay.ui_labels import COLLECT_IDS_EXPECTED


class CollectIdsEngine(FixedCasesEngine):
    """Challenge 2.3 A: a comprehension makes the list of ids out of the list of cards."""

    definition = COLLECT_IDS_DEFINITION
    feedback_messages = COLLECT_IDS.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = COLLECT_IDS_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
