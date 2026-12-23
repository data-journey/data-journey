"""`FixFunctionsEngine`: runs both functions over every test case."""

from typing import Any

from engines.challenges.fix_functions.content import FIX_FUNCTIONS_DEFINITION
from engines.challenges.fix_functions.rules import (
    CORRECT_CHOICES,
    ERR_INVALID_CHOICES,
    ERROR_MENTOR_DISPATCH,
    FUNCTION_RUNNERS,
    LINE_ORDER,
    ROW_ACTUAL,
    ROW_CASE,
    ROW_EXPECTED,
    ROW_FUNCTION,
    ROW_INPUT_IDS,
    ROW_STATUS,
    STARTER_CHOICES,
    TEST_CASES,
    WRONG_OPTION_ERRORS,
    is_valid_choices,
)
from engines.challenges.shared.item_code import (
    items_by_ids,
)
from engines.core.base import BaseChallengeEngine
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    STATUS_FAIL,
    STATUS_PASS,
    ChallengeDefinition,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.core.mentors import (
    FEEDBACK_PASS_B,
    FEEDBACK_PASS_HIGH,
)
from engines.data.datasets import CH00_BACKPACK_ITEMS
from engines.progression.services.mastery import RANK_A, RANK_S, compute_mastery_rank
from engines.screenplay.chapter_00 import FIX_FUNCTIONS


class FixFunctionsEngine(BaseChallengeEngine):
    """Pure-Python validator for the Chapter 0 fix-the-functions challenge."""

    def __init__(self, items: list[dict[str, Any]] | None = None) -> None:
        self._items: list[dict[str, Any]] = list(items) if items is not None else list(CH00_BACKPACK_ITEMS)

    @property
    def definition(self) -> ChallengeDefinition:
        return FIX_FUNCTIONS_DEFINITION

    @property
    def items(self) -> list[dict[str, Any]]:
        return list(self._items)

    def default_submission(self) -> dict[str, int]:
        """Lia's original code: option 0 on every editable line (2 bugs, 2 correct lines)."""
        return dict(STARTER_CHOICES)

    def expected_value(self, function_id: str, item_ids: tuple[int, ...]) -> int | None:
        """Value the correct function returns for a case."""
        return FUNCTION_RUNNERS[function_id](CORRECT_CHOICES, items_by_ids(self._items, item_ids))

    def first_error(self, choices: dict[str, int]) -> str | None:
        """Error of the first wrong line in reading order, or None when every line is right."""
        for line_id in LINE_ORDER:
            error_code = WRONG_OPTION_ERRORS.get((line_id, choices[line_id]))
            if error_code is not None:
                return error_code
        return None

    def run_cases(self, choices: dict[str, int]) -> list[dict[str, Any]]:
        """Run the 6 test cases; one row per case with expected vs actual and status."""
        rows: list[dict[str, Any]] = []
        for function_id, case_id, item_ids in TEST_CASES:
            case_items = items_by_ids(self._items, item_ids)
            runner = FUNCTION_RUNNERS[function_id]
            expected = self.expected_value(function_id, item_ids)
            actual = runner(choices, case_items)
            rows.append(
                {
                    ROW_FUNCTION: function_id,
                    ROW_CASE: case_id,
                    ROW_INPUT_IDS: list(item_ids),
                    ROW_EXPECTED: expected,
                    ROW_ACTUAL: actual,
                    ROW_STATUS: STATUS_PASS if actual == expected else STATUS_FAIL,
                }
            )
        return rows

    def _result(self, rows: list[dict[str, Any]], code: str, language: str) -> ChallengeResult:
        passed = code in (FEEDBACK_PASS_HIGH, FEEDBACK_PASS_B)
        mentor_id, expression = ERROR_MENTOR_DISPATCH[code]
        return ChallengeResult(
            passed=passed,
            rows_preview=rows,
            error_code=None if passed else code,
            mentor_id=mentor_id,
            mentor_expression=expression,
            feedback_message=resolve_localized(FIX_FUNCTIONS.feedback[code], language),
            mastery_rank=None,
        )

    def evaluate(
        self,
        submission: Any,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = 0,
    ) -> ChallengeResult:
        """Run every case and diagnose the first wrong line from the top."""
        active_language = normalize_language(language)
        if not is_valid_choices(submission):
            return self._result([], ERR_INVALID_CHOICES, active_language)
        rows = self.run_cases(submission)
        error_code = self.first_error(submission)
        if error_code is not None:
            return self._result(rows, error_code, active_language)
        mastery_rank = compute_mastery_rank(max_hint_tier)
        feedback_key = FEEDBACK_PASS_HIGH if mastery_rank in (RANK_S, RANK_A) else FEEDBACK_PASS_B
        result = self._result(rows, feedback_key, active_language)
        result.mastery_rank = mastery_rank
        return result
