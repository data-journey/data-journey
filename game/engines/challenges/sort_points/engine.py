"""`SortPointsEngine`: puts three lists of points in order, the biggest first."""

from engines.challenges.sort_points.content import SORT_POINTS_DEFINITION
from engines.challenges.sort_points.rules import (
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
from engines.screenplay.chapter_02.ep2 import SORT_POINTS
from engines.screenplay.ui_labels import SORT_POINTS_EXPECTED


class SortPointsEngine(FixedCasesEngine):
    """Challenge 2.2 A: `sorted` with `reverse=True`."""

    definition = SORT_POINTS_DEFINITION
    feedback_messages = SORT_POINTS.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_YARA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = SORT_POINTS_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
