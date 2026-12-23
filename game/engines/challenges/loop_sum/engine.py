"""`LoopSumEngine`: simulates the chosen draft over the items and diagnoses the first error."""

from typing import Any

from engines.challenges.loop_sum.content import LOOP_SUM_VARIANT
from engines.challenges.loop_sum.rules import (
    ENTERED_NO,
    ENTERED_YES,
    ERR_INVALID_DRAFT,
    LoopRow,
    TraceStep,
    entered_key,
    is_valid_draft,
    row_status,
    simulate_sell_total,
)
from engines.challenges.loop_sum.variant import LoopVariant
from engines.core.base import BaseChallengeEngine
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    NO_HINT,
    STATUS_PENDING,
    ChallengeDefinition,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.data.datasets import KEY_ITEM_NAME, KEY_RARITY
from engines.screenplay.ui_labels import BRIEFING_HEADER_ENTERS, ENTERED_LABELS, LOOP_EXPECTED_TOTAL

NOT_RUN_YET = ""
DEF_KEYWORD = "def "
DEF_COLON = ":"


class LoopSumEngine(BaseChallengeEngine):
    """Pure-Python validator for the Chapter 0 `for`-loop accumulator challenge."""

    briefing_expected_header = BRIEFING_HEADER_ENTERS

    def __init__(self, items: list[dict[str, Any]] | None = None, variant: LoopVariant = LOOP_SUM_VARIANT) -> None:
        self.variant = variant
        self.definition: ChallengeDefinition = variant.definition
        self.feedback_messages = variant.feedback_messages
        self.error_mentors = variant.error_mentors
        self.pass_mentors = variant.pass_mentors
        self.items: tuple[dict[str, Any], ...] = tuple(items) if items is not None else variant.items
        self._expected_trace, self.expected_total = simulate_sell_total(variant.correct_draft, self.items)
        # `sell_total(items)` out of the variant's `def sell_total(items):` line.
        self.function_signature = variant.code_def.removeprefix(DEF_KEYWORD).removesuffix(DEF_COLON)

    def briefing_expectations(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        """Whether the correct loop adds each item to the total ("yes" / "no")."""
        return tuple(
            resolve_localized(ENTERED_LABELS[ENTERED_YES if step.matched else ENTERED_NO], language)
            for step in self._expected_trace
        )

    def expected_lines(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        template = resolve_localized(LOOP_EXPECTED_TOTAL, language)
        return (template.format(function=self.function_signature, total=self.expected_total),)

    def default_submission(self) -> dict[str, str]:
        """Starter draft: condition sums kept items and `total = 0` sits inside the loop."""
        return dict(self.variant.starter_draft)

    def first_error(self, draft: dict[str, str]) -> str | None:
        """Error of the first wrong slot in `wrong_value_errors` order, or None when all are right."""
        wrong_slots = self.variant.wrong_value_errors.items()
        return next((code for (slot, wrong_value), code in wrong_slots if draft[slot] == wrong_value), None)

    def pending_rows(self) -> list[LoopRow]:
        """One row per item with the correct running total and no result yet."""
        return [
            LoopRow(
                item_name=item[KEY_ITEM_NAME],
                rarity=item[KEY_RARITY],
                matched=None,
                entered_if=NOT_RUN_YET,
                actual_total=None,
                expected_total=expected.total,
                status=STATUS_PENDING,
            )
            for item, expected in zip(self.items, self._expected_trace, strict=True)
        ]

    def build_rows(self, trace: list[TraceStep], language: str) -> list[LoopRow]:
        """Merge the actual trace with the expected one into display rows (status per item)."""
        rows: list[LoopRow] = []
        for item, actual, expected in zip(self.items, trace, self._expected_trace, strict=True):
            row_passed = actual == expected
            rows.append(
                LoopRow(
                    item_name=item[KEY_ITEM_NAME],
                    rarity=item[KEY_RARITY],
                    matched=actual.matched,
                    entered_if=resolve_localized(ENTERED_LABELS[entered_key(actual.matched)], language),
                    actual_total=actual.total,
                    expected_total=expected.total,
                    status=row_status(actual.matched, row_passed),
                )
            )
        return rows

    def evaluate(
        self,
        submission: Any,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Simulate the drafted function and diagnose the first wrong slot by priority."""
        active_language = normalize_language(language)
        if not is_valid_draft(submission, self.variant.slot_options):
            return self._failure(ERR_INVALID_DRAFT, [], active_language)
        trace, _returned = simulate_sell_total(submission, self.items)
        rows = self.build_rows(trace, active_language)
        error_code = self.first_error(submission)
        if error_code is not None:
            return self._failure(error_code, rows, active_language)
        return self._success(rows, max_hint_tier, active_language)
