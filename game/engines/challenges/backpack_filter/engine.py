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
    ERR_KEPT_ITEM_SOLD,
    ERR_SSR_NOT_LOCKED,
    ERR_SSR_SOLD,
    ERR_UNMATCHED_ITEM,
    ERR_WRONG_ACTION,
    ERROR_MENTOR_DISPATCH,
    ERROR_PRIORITY,
    RULE_ACTION,
    RULE_CONDITION,
    RULE_PREDICATES,
    STRUCTURAL_BLOCKERS,
    VALID_ACTIONS,
    VALID_CONDITIONS,
    FilterRow,
)
from engines.challenges.backpack_filter.variant import FilterVariant
from engines.core.base import BaseChallengeEngine
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    NO_HINT,
    PENDING_MARK,
    ROW_ANIM_FAIL,
    ROW_ANIM_SSR_TRASH,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeDefinition,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.core.mission_briefing import BriefingColumn
from engines.data.datasets import ACTION_KEEP, ACTION_SELL, KEY_ITEM_ID, KEY_ITEM_NAME, KEY_RARITY, RARITY_SSR
from engines.screenplay.ui_labels import BRIEFING_HEADER_ACTION, FILTER_EXPECTED_SUMMARY

Rule = dict[str, str]


class BackpackFilterEngine(BaseChallengeEngine):
    """Pure-Python validator for Chapter 0's clickable IF/ELIF/ELSE rule builder."""

    error_mentors = ERROR_MENTOR_DISPATCH

    def __init__(
        self,
        items: Sequence[dict[str, Any]] | None = None,
        variant: FilterVariant = CH00_FILTER_VARIANT,
    ) -> None:
        self.variant = variant
        self.definition: ChallengeDefinition = variant.definition
        self.feedback_messages = variant.feedback_messages
        self.pass_mentors = variant.pass_mentors
        self.items: tuple[dict[str, Any], ...] = tuple(items) if items is not None else variant.items

    def default_submission(self) -> list[Rule]:
        """Return the variant's flawed starter rules (Ch. 0: ELSE in the middle, SSR sold, needs (R, SR) grouping)."""
        return [{RULE_CONDITION: condition, RULE_ACTION: action} for condition, action in self.variant.starter_rules]

    def briefing_column(self, language: str | None = DEFAULT_LANGUAGE) -> BriefingColumn:
        """The action each item must end with (action tokens stay in English)."""
        return BriefingColumn(
            header=BRIEFING_HEADER_ACTION,
            values=tuple(self.variant.expected_action(item) for item in self.items),
        )

    def expected_lines(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        return (resolve_localized(FILTER_EXPECTED_SUMMARY, language),)

    def pending_rows(self) -> list[FilterRow]:
        """One row per item with the expected action and no result yet."""
        return [self._row(item, PENDING_MARK, STATUS_PENDING) for item in self.items]

    @staticmethod
    def _normalize_condition(condition: str) -> str:
        collapsed = " ".join(str(condition or "").strip().split())
        return collapsed.replace("'", '"')

    @staticmethod
    def _find_matching_action(rules: Sequence[Rule], rarity: str) -> str | None:
        """Evaluate rules top-to-bottom and return the first matching action."""
        for rule in rules:
            predicate = RULE_PREDICATES.get(rule[RULE_CONDITION])
            if predicate and predicate(rarity):
                return rule[RULE_ACTION]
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
        if expected_action == ACTION_KEEP and actual_action == ACTION_SELL:
            return ERR_KEPT_ITEM_SOLD
        return ERR_WRONG_ACTION

    def _normalize_rule(self, raw_rule: Any) -> Rule | None:
        """The rule with a known condition and action, or None when it is malformed."""
        if not isinstance(raw_rule, dict):
            return None
        condition = self._normalize_condition(raw_rule.get(RULE_CONDITION, ""))
        action = str(raw_rule.get(RULE_ACTION, "")).strip()
        if condition not in VALID_CONDITIONS or action not in VALID_ACTIONS:
            return None
        return {RULE_CONDITION: condition, RULE_ACTION: action}

    def _validate_rule_list(self, rules: Sequence[Any]) -> tuple[str | None, list[Rule]]:
        """Validate rule structure and detect an ELSE placed before lower rules."""
        if not rules:
            return ERR_EMPTY_RULES, []
        if not isinstance(rules, (list, tuple)):
            return ERR_INVALID_RULE, []
        normalized_rules = [self._normalize_rule(raw_rule) for raw_rule in rules]
        if None in normalized_rules:
            return ERR_INVALID_RULE, []
        last_index = len(normalized_rules) - 1
        else_above_last = any(
            rule[RULE_CONDITION] == COND_ELSE and rule_index < last_index
            for rule_index, rule in enumerate(normalized_rules)
        )
        return (ERR_ELSE_BEFORE_IF if else_above_last else None), normalized_rules

    def _row(self, item: dict[str, Any], actual_action: str, status: str) -> FilterRow:
        is_sold_ssr = item[KEY_RARITY] == RARITY_SSR and actual_action == ACTION_SELL
        return FilterRow(
            item_id=item[KEY_ITEM_ID],
            item_name=item[KEY_ITEM_NAME],
            rarity=item[KEY_RARITY],
            expected_action=self.variant.expected_action(item),
            actual_action=actual_action,
            status=status,
            fail_anim=ROW_ANIM_SSR_TRASH if is_sold_ssr else ROW_ANIM_FAIL,
        )

    def _run_rules(self, rules: list[Rule], structural_error: str | None) -> tuple[list[FilterRow], set[str]]:
        """Apply the rules to every item: (result rows, mismatch codes found).

        The status only compares expected with got, even with a misplaced ELSE: a row never says
        FAIL while showing the right action.
        """
        can_run_rules = structural_error not in STRUCTURAL_BLOCKERS
        rows: list[FilterRow] = []
        mismatches: set[str] = set()
        for item in self.items:
            actual_action = self._find_matching_action(rules, item[KEY_RARITY]) if can_run_rules else None
            expected_action = self.variant.expected_action(item)
            row_passed = actual_action == expected_action
            rows.append(self._row(item, actual_action or ACTION_NONE, STATUS_PASS if row_passed else STATUS_FAIL))
            mismatch_code = self._classify_item_mismatch(item[KEY_RARITY], actual_action, expected_action)
            if mismatch_code is not None:
                mismatches.add(mismatch_code)
        return rows, mismatches

    def evaluate(
        self,
        submission: Sequence[Any],
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Evaluate clickable rules against Starlight Chronicles items."""
        active_language = normalize_language(language)
        structural_error, normalized_rules = self._validate_rule_list(submission)
        rows, mismatches = self._run_rules(normalized_rules, structural_error)
        if structural_error is not None:
            return self._failure(structural_error, rows, active_language)
        first_mismatch = next((code for code in ERROR_PRIORITY if code in mismatches), None)
        if first_mismatch is not None:
            return self._failure(first_mismatch, rows, active_language)
        return self._success(rows, max_hint_tier, active_language)


DEFAULT_ENGINE = BackpackFilterEngine()
