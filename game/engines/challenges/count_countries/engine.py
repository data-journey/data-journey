"""`CountCountriesEngine`: counts three lists of countries."""

from engines.challenges.count_countries.content import COUNT_COUNTRIES_DEFINITION
from engines.challenges.count_countries.rules import (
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
from engines.screenplay.chapter_02.ep4 import COUNT_COUNTRIES
from engines.screenplay.ui_labels import COUNT_COUNTRIES_EXPECTED


class CountCountriesEngine(FixedCasesEngine):
    """Challenge 2.4 A: each country gets its own counter."""

    definition = COUNT_COUNTRIES_DEFINITION
    feedback_messages = COUNT_COUNTRIES.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = CLOSING_LINES
    block_codes = BLOCK_CODE
    expected_text = COUNT_COUNTRIES_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces)
