"""`MatchIdsEngine`: crosses the players of three countries with the event."""

from engines.challenges.match_ids.content import MATCH_IDS_DEFINITION
from engines.challenges.match_ids.rules import (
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
from engines.screenplay.chapter_02.ep4 import MATCH_IDS
from engines.screenplay.ui_labels import MATCH_IDS_EXPECTED


class MatchIdsEngine(FixedCasesEngine):
    """Challenge 2.4 B: keep only the ids found in both lists."""

    definition = MATCH_IDS_DEFINITION
    feedback_messages = MATCH_IDS.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = MATCH_IDS_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
