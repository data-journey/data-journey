"""`UniqueIdsEngine`: drops the repeated ids of three lists."""

from engines.challenges.unique_ids.content import UNIQUE_IDS_DEFINITION
from engines.challenges.unique_ids.rules import (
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
from engines.screenplay.chapter_02.ep3 import UNIQUE_IDS
from engines.screenplay.ui_labels import UNIQUE_IDS_EXPECTED


class UniqueIdsEngine(FixedCasesEngine):
    """Challenge 2.3 B: `set` keeps each id only once."""

    definition = UNIQUE_IDS_DEFINITION
    feedback_messages = UNIQUE_IDS.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = UNIQUE_IDS_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
