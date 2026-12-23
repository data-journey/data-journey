"""`BackpackFilterEngine`: validates clickable IF/ELIF/ELSE rules top to bottom."""

from collections.abc import Sequence
from typing import Any

from engines.challenges.backpack_filter.content import CH00_FILTER_VARIANT
from engines.challenges.backpack_filter.rules import (
    ACTION_NONE,
    COND_ELSE,
    ERR_ELSE_BEFORE_IF,
    ERR_EMPTY_RULES,
    ERR_INVALID_RULE,
    ERR_SSR_NOT_LOCKED,
    ERR_SSR_SOLD,
    ERR_UNMATCHED_ITEM,
    ERR_WRONG_ACTION,
    ERROR_MENTOR_DISPATCH,
    RULE_PREDICATES,
    STRUCTURAL_BLOCKERS,
    VALID_ACTIONS,
    VALID_CONDITIONS,
)
from engines.challenges.backpack_filter.variant import FilterVariant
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
from engines.core.mentors import EXPR_BLUSH, EXPR_HAPPY, FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_YARA
from engines.data.datasets import ACTION_SELL, RARITY_SSR
from engines.progression.services.mastery import RANK_A, RANK_S, compute_mastery_rank


class BackpackFilterEngine(BaseChallengeEngine):
    """Pure-Python validator for Chapter 0's clickable IF/ELIF/ELSE rule builder."""

    def __init__(
        self,
        items: Sequence[dict[str, Any]] | None = None,
        variant: FilterVariant = CH00_FILTER_VARIANT,
    ) -> None:
        self.variant = variant
        self._items: list[dict[str, Any]] = list(items) if items is not None else list(variant.items)

    @property
    def definition(self) -> ChallengeDefinition:
        return self.variant.definition

    @property
    def items(self) -> list[dict[str, Any]]:
        return list(self._items)

    def default_submission(self) -> list[dict[str, str]]:
        """Return the variant's flawed starter rules (Ch. 0: triggers SSR_SOLD, needs (R, SR) grouping)."""
        return [{"condition": condition, "action": action} for condition, action in self.variant.starter_rules]

    @staticmethod
    def _normalize_condition(condition: str) -> str:
        collapsed = " ".join(str(condition or "").strip().split())
        return collapsed.replace("'", '"')

    @staticmethod
    def _find_matching_action(rules: Sequence[dict[str, str]], rarity: str) -> str | None:
        """Evaluate rules top-to-bottom and return the first matching action."""
        for rule in rules:
            predicate = RULE_PREDICATES.get(rule["condition"])
            if predicate and predicate(rarity):
                return rule["action"]
        return None

    @staticmethod
    def _classify_item_mismatch(rarity: str, actual_action: str | None, expected_action: str) -> str | None:
        """Map a single item's mismatch to a semantic diagnostic error code."""
        if actual_action is None:
            return ERR_UNMATCHED_ITEM
        if actual_action == expected_action:
            return None
        if rarity == RARITY_SSR and actual_action == ACTION_SELL:
            return ERR_SSR_SOLD
        if rarity == RARITY_SSR:
            return ERR_SSR_NOT_LOCKED
        return ERR_WRONG_ACTION

    def _validate_rule_list(self, rules: Sequence[dict[str, Any]]) -> tuple[str | None, list[dict[str, str]]]:
        """Validate rule structure and detect an ELSE placed before lower rules."""
        if not rules:
            return ERR_EMPTY_RULES, []

        normalized_rules: list[dict[str, str]] = []
        for raw_rule in rules:
            if not isinstance(raw_rule, dict):
                return ERR_INVALID_RULE, []
            condition = self._normalize_condition(raw_rule.get("condition", ""))
            action = str(raw_rule.get("action", "")).strip()
            if condition not in VALID_CONDITIONS or action not in VALID_ACTIONS:
                return ERR_INVALID_RULE, []
            normalized_rules.append({"condition": condition, "action": action})

        last_index = len(normalized_rules) - 1
        for rule_index, rule in enumerate(normalized_rules):
            if rule["condition"] == COND_ELSE and rule_index < last_index:
                return ERR_ELSE_BEFORE_IF, normalized_rules

        return None, normalized_rules

    def _build_failure_result(
        self, error_code: str, rows_preview: list[dict[str, Any]], language: str
    ) -> ChallengeResult:
        mentor_id, mentor_expression = ERROR_MENTOR_DISPATCH[error_code]
        return ChallengeResult(
            passed=False,
            rows_preview=rows_preview,
            error_code=error_code,
            mentor_id=mentor_id,
            mentor_expression=mentor_expression,
            feedback_message=resolve_localized(self.variant.feedback_messages[error_code], language),
            mastery_rank=None,
        )

    def evaluate(
        self,
        submission: Sequence[dict[str, Any]],
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = 0,
    ) -> ChallengeResult:
        """Evaluate clickable rules against Starlight Chronicles items."""
        active_language = normalize_language(language)
        structural_error, normalized_rules = self._validate_rule_list(submission)
        can_run_rules = structural_error not in STRUCTURAL_BLOCKERS

        rows_preview: list[dict[str, Any]] = []
        detected_errors = set()

        for item in self._items:
            actual_action = self._find_matching_action(normalized_rules, item["rarity"]) if can_run_rules else None
            expected_action = self.variant.expected_action(item)
            row_passed = (actual_action == expected_action) and structural_error is None

            mismatch_code = self._classify_item_mismatch(item["rarity"], actual_action, expected_action)
            if mismatch_code is not None:
                detected_errors.add(mismatch_code)

            rows_preview.append(
                {
                    "item_id": item["item_id"],
                    "item_name": item["item_name"],
                    "rarity": item["rarity"],
                    "expected_action": expected_action,
                    "actual_action": actual_action or ACTION_NONE,
                    "status": STATUS_PASS if row_passed else STATUS_FAIL,
                }
            )

        if structural_error is not None:
            return self._build_failure_result(structural_error, rows_preview, active_language)

        error_priority = (
            ERR_SSR_SOLD,
            ERR_SSR_NOT_LOCKED,
            ERR_UNMATCHED_ITEM,
            ERR_WRONG_ACTION,
        )
        for error_code in error_priority:
            if error_code in detected_errors:
                return self._build_failure_result(error_code, rows_preview, active_language)

        mastery_rank = compute_mastery_rank(max_hint_tier)
        is_high_rank = mastery_rank in (RANK_S, RANK_A)
        feedback_key = FEEDBACK_PASS_HIGH if is_high_rank else FEEDBACK_PASS_B
        expression = EXPR_BLUSH if is_high_rank else EXPR_HAPPY

        return ChallengeResult(
            passed=True,
            rows_preview=rows_preview,
            error_code=None,
            mentor_id=MENTOR_YARA,
            mentor_expression=expression,
            feedback_message=resolve_localized(self.variant.feedback_messages[feedback_key], active_language),
            mastery_rank=mastery_rank,
        )



DEFAULT_ENGINE = BackpackFilterEngine()


def get_ch00_definition() -> ChallengeDefinition:
    return DEFAULT_ENGINE.definition


def get_ch00_hint(tier: int, language: str | None = DEFAULT_LANGUAGE) -> str:
    return DEFAULT_ENGINE.get_hint(tier, language)


def default_ch00_rules() -> list[dict[str, str]]:
    return DEFAULT_ENGINE.default_submission()


def evaluate_backpack_rules(
    rules: Sequence[dict[str, Any]],
    language: str | None = DEFAULT_LANGUAGE,
    max_hint_tier: int = 0,
    items: Sequence[dict[str, Any]] | None = None,
) -> ChallengeResult:
    engine = BackpackFilterEngine(items=items) if items is not None else DEFAULT_ENGINE
    return engine.evaluate(rules, language=language, max_hint_tier=max_hint_tier)
