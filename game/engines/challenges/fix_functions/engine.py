"""`FixFunctionsEngine`: runs both functions over every test case."""

from typing import Any

from engines.challenges.fix_functions.content import FIX_FUNCTIONS_DEFINITION, FIX_FUNCTIONS_FEEDBACK
from engines.challenges.fix_functions.rules import (
    CORRECT_CHOICES,
    ERR_INVALID_CHOICES,
    ERROR_MENTOR_DISPATCH,
    FUNCTION_ORDER,
    FUNCTION_RUNNERS,
    FUNCTION_SIGNATURES,
    STARTER_CHOICES,
    TEST_CASES,
    WRONG_OPTION_ERRORS,
    CaseRow,
    is_valid_choices,
)
from engines.challenges.shared.item_code import items_by_ids
from engines.core.base import BaseChallengeEngine
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    NO_HINT,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeDefinition,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.core.mentors import PASS_MENTORS_LIA
from engines.data.datasets import CH00_BACKPACK_ITEMS
from engines.screenplay.ui_labels import CASE_LABELS, EXPECTED_CASE_SEPARATOR, FIX_EXPECTED_CASE, FIX_EXPECTED_FUNCTION


class FixFunctionsEngine(BaseChallengeEngine):
    """Pure-Python validator for the Chapter 0 fix-the-functions challenge."""

    definition: ChallengeDefinition = FIX_FUNCTIONS_DEFINITION
    feedback_messages = FIX_FUNCTIONS_FEEDBACK
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA

    def __init__(self, items: list[dict[str, Any]] | None = None) -> None:
        self.items: tuple[dict[str, Any], ...] = tuple(items) if items is not None else tuple(CH00_BACKPACK_ITEMS)

    def default_submission(self) -> dict[str, str]:
        """Lia's original code: the first option on every editable line (2 bugs, 2 correct lines)."""
        return dict(STARTER_CHOICES)

    def expected_value(self, function_id: str, item_ids: tuple[int, ...]) -> int | None:
        """Value the correct function returns for a case."""
        return FUNCTION_RUNNERS[function_id](CORRECT_CHOICES, items_by_ids(self.items, item_ids))

    def expected_lines(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        """One line per function: every backpack it is tested with and the value the right code returns."""
        return tuple(self._expected_line(function_id, language) for function_id in FUNCTION_ORDER)

    def _expected_line(self, function_id: str, language: str | None) -> str:
        cases = EXPECTED_CASE_SEPARATOR.join(
            FIX_EXPECTED_CASE.format(
                case=resolve_localized(CASE_LABELS[case_id], language),
                expected=self.expected_value(function_id, item_ids),
            )
            for case_function_id, case_id, item_ids in TEST_CASES
            if case_function_id == function_id
        )
        return FIX_EXPECTED_FUNCTION.format(function=FUNCTION_SIGNATURES[function_id], cases=cases)

    def first_error(self, choices: dict[str, str]) -> str | None:
        """Error of the first wrong line in `WRONG_OPTION_ERRORS` order, or None when every line is right."""
        wrong_options = WRONG_OPTION_ERRORS.items()
        return next((code for (line_id, wrong_token), code in wrong_options if choices[line_id] == wrong_token), None)

    def pending_rows(self) -> list[CaseRow]:
        """One row per case with the expected value and no result yet."""
        return [
            CaseRow(
                function_id=function_id,
                case_id=case_id,
                input_item_ids=item_ids,
                expected=self.expected_value(function_id, item_ids),
                actual=None,
                status=STATUS_PENDING,
            )
            for function_id, case_id, item_ids in TEST_CASES
        ]

    def run_cases(self, choices: dict[str, str]) -> list[CaseRow]:
        """Run the 6 test cases; one row per case with expected vs actual and status."""
        rows: list[CaseRow] = []
        for function_id, case_id, item_ids in TEST_CASES:
            expected = self.expected_value(function_id, item_ids)
            actual = FUNCTION_RUNNERS[function_id](choices, items_by_ids(self.items, item_ids))
            rows.append(
                CaseRow(
                    function_id=function_id,
                    case_id=case_id,
                    input_item_ids=item_ids,
                    expected=expected,
                    actual=actual,
                    status=STATUS_PASS if actual == expected else STATUS_FAIL,
                )
            )
        return rows

    def evaluate(
        self,
        submission: Any,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Run every case and diagnose the first wrong line by priority."""
        active_language = normalize_language(language)
        if not is_valid_choices(submission):
            return self._failure(ERR_INVALID_CHOICES, [], active_language)
        rows = self.run_cases(submission)
        error_code = self.first_error(submission)
        if error_code is not None:
            return self._failure(error_code, rows, active_language)
        return self._success(rows, max_hint_tier, active_language)
