"""`LoopSumEngine`: simulates the chosen draft over the items and diagnoses the first error."""

from typing import Any

from engines.challenges.loop_sum.content import LOOP_SUM_VARIANT
from engines.challenges.loop_sum.rules import (
    ENTERED_LABELS,
    ERR_INVALID_DRAFT,
    ROW_ACTUAL_TOTAL,
    ROW_ENTERED,
    ROW_EXPECTED_MATCHED,
    ROW_EXPECTED_TOTAL,
    ROW_ITEM_NAME,
    ROW_MATCHED,
    ROW_RARITY,
    ROW_STATUS,
    SLOT_IDS,
    entered_key,
    is_valid_draft,
    row_status,
    simulate_sell_total,
)
from engines.challenges.loop_sum.variant import LoopVariant
from engines.challenges.shared.item_code import KEY_ITEM_NAME, KEY_RARITY
from engines.core.base import BaseChallengeEngine
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    ChallengeDefinition,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.core.mentors import EXPR_BLUSH, FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_YARA
from engines.progression.services.mastery import RANK_A, RANK_S, compute_mastery_rank


class LoopSumEngine(BaseChallengeEngine):
    """Pure-Python validator for the Chapter 0 `for`-loop accumulator challenge."""

    def __init__(self, items: list[dict[str, Any]] | None = None, variant: LoopVariant = LOOP_SUM_VARIANT) -> None:
        self.variant = variant
        self._items: list[dict[str, Any]] = list(items) if items is not None else list(variant.items)
        self._expected_trace, self._expected_total = simulate_sell_total(variant.correct_draft, self._items)

    @property
    def definition(self) -> ChallengeDefinition:
        return self.variant.definition

    @property
    def items(self) -> list[dict[str, Any]]:
        return list(self._items)

    @property
    def expected_total(self) -> int:
        return self._expected_total

    @property
    def expected_row_totals(self) -> list[int]:
        """Correct running total after each item (shown before the first test, too)."""
        return [row[ROW_ACTUAL_TOTAL] for row in self._expected_trace]

    def default_submission(self) -> dict[str, str]:
        """Starter draft: condition sums kept items and `total = 0` sits inside the loop."""
        return dict(self.variant.starter_draft)

    def first_error(self, draft: dict[str, str]) -> str | None:
        """Highest-priority diagnostic code among the wrong slots, or None when all are right."""
        detected = {self.variant.wrong_value_errors.get((slot, draft[slot])) for slot in SLOT_IDS}
        return next((code for code in self.variant.error_priority if code in detected), None)

    def build_rows(self, trace: list[dict[str, Any]], language: str) -> list[dict[str, Any]]:
        """Merge the actual trace with the expected one into display rows (status per item)."""
        rows: list[dict[str, Any]] = []
        for item, actual, expected in zip(self._items, trace, self._expected_trace, strict=True):
            row_passed = actual[ROW_MATCHED] == expected[ROW_MATCHED] and (
                actual[ROW_ACTUAL_TOTAL] == expected[ROW_ACTUAL_TOTAL]
            )
            status = row_status(actual[ROW_MATCHED], row_passed)
            rows.append(
                {
                    ROW_ITEM_NAME: item[KEY_ITEM_NAME],
                    ROW_RARITY: item[KEY_RARITY],
                    ROW_MATCHED: actual[ROW_MATCHED],
                    ROW_ENTERED: resolve_localized(ENTERED_LABELS[entered_key(actual[ROW_MATCHED])], language),
                    ROW_ACTUAL_TOTAL: actual[ROW_ACTUAL_TOTAL],
                    ROW_EXPECTED_MATCHED: expected[ROW_MATCHED],
                    ROW_EXPECTED_TOTAL: expected[ROW_ACTUAL_TOTAL],
                    ROW_STATUS: status,
                }
            )
        return rows

    def _result(self, passed: bool, rows: list[dict[str, Any]], code: str, language: str) -> ChallengeResult:
        mentor_id, expression = self.variant.error_mentors.get(code, (MENTOR_YARA, EXPR_BLUSH))
        return ChallengeResult(
            passed=passed,
            rows_preview=rows,
            error_code=None if passed else code,
            mentor_id=mentor_id,
            mentor_expression=expression,
            feedback_message=resolve_localized(self.variant.feedback_messages[code], language),
            mastery_rank=None,
        )

    def evaluate(
        self,
        submission: Any,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = 0,
    ) -> ChallengeResult:
        """Simulate the drafted function and diagnose the first wrong slot by priority."""
        active_language = normalize_language(language)
        if not is_valid_draft(submission, self.variant.slot_options):
            return self._result(False, [], ERR_INVALID_DRAFT, active_language)
        trace, _returned = simulate_sell_total(submission, self._items)
        rows = self.build_rows(trace, active_language)
        error_code = self.first_error(submission)
        if error_code is not None:
            return self._result(False, rows, error_code, active_language)
        mastery_rank = compute_mastery_rank(max_hint_tier)
        is_high_rank = mastery_rank in (RANK_S, RANK_A)
        result = self._result(True, rows, FEEDBACK_PASS_HIGH if is_high_rank else FEEDBACK_PASS_B, active_language)
        pass_mentor = self.variant.pass_mentor_high if is_high_rank else self.variant.pass_mentor_b
        result.mentor_id, result.mentor_expression = pass_mentor
        result.mastery_rank = mastery_rank
        return result
