"""`BackpackFilterSession`: ViewModel of the `laptop_challenge` screen."""

from typing import Any

from engines.challenges.backpack_filter.engine import DEFAULT_ENGINE, BackpackFilterEngine
from engines.challenges.backpack_filter.rules import (
    ACTION_PENDING,
    COND_ELSE,
    ERR_ELSE_BEFORE_IF,
    ERR_SSR_SOLD,
    KEYWORD_ELIF,
    KEYWORD_ELSE,
    KEYWORD_IF,
    VALID_ACTIONS,
    VALID_CONDITIONS,
)
from engines.core.contracts import ROW_ANIM_FAIL, ROW_ANIM_SSR_TRASH, STATUS_PENDING
from engines.core.mentors import EXPR_EXPLAINING, HINT_MENTOR_DISPATCH, MENTOR_LIA
from engines.core.session_base import ChallengeSessionBase
from engines.data.datasets import ACTION_SELL, RARITY_SSR


class BackpackFilterSession(ChallengeSessionBase):
    """Testable UI ViewModel/Controller for the Chapter 0 `laptop_challenge` screen."""

    def __init__(
        self,
        engine: BackpackFilterEngine | None = None,
        is_replay: bool = False,
    ) -> None:
        super().__init__(engine or DEFAULT_ENGINE, is_replay=is_replay)
        self.rules: list[dict[str, str]] = [dict(rule) for rule in self.engine.default_submission()]

    def current_submission(self) -> list[dict[str, str]]:
        return self.rules

    def _restore_starter_draft(self) -> None:
        self.rules = [dict(rule) for rule in self.engine.default_submission()]

    def hint_mentor(self, tier: int) -> tuple[str, str]:
        return HINT_MENTOR_DISPATCH[tier]

    def pretest_panel(self) -> tuple[str, str, dict[str, str]]:
        return MENTOR_LIA, EXPR_EXPLAINING, self.engine.variant.pretest_message

    def _is_valid_index(self, index: int) -> bool:
        return 0 <= index < len(self.rules)

    def rule_keyword(self, index: int) -> str:
        """Return display keyword (`IF`, `ELIF`, or `ELSE`) for a rule slot."""
        if not self._is_valid_index(index):
            return KEYWORD_IF
        if self.rules[index]["condition"] == COND_ELSE:
            return KEYWORD_ELSE
        return KEYWORD_IF if index == 0 else KEYWORD_ELIF

    def cycle_condition(self, index: int, step: int = 1) -> None:
        """Advance a rule slot to the next/previous allowed condition."""
        if not self._is_valid_index(index):
            return
        current = self.rules[index]["condition"]
        position = VALID_CONDITIONS.index(current) if current in VALID_CONDITIONS else 0
        next_position = (position + step) % len(VALID_CONDITIONS)
        self.rules[index]["condition"] = VALID_CONDITIONS[next_position]
        self._mark_dirty()

    def cycle_action(self, index: int, step: int = 1) -> None:
        """Advance a rule slot to the next/previous allowed action."""
        if not self._is_valid_index(index):
            return
        current = self.rules[index]["action"]
        position = VALID_ACTIONS.index(current) if current in VALID_ACTIONS else 0
        next_position = (position + step) % len(VALID_ACTIONS)
        self.rules[index]["action"] = VALID_ACTIONS[next_position]
        self._mark_dirty()

    def move_up(self, index: int) -> bool:
        """Swap rule slot with the one above it; returns False if out of bounds."""
        if not (1 <= index < len(self.rules)):
            return False
        self.rules[index - 1], self.rules[index] = self.rules[index], self.rules[index - 1]
        self._mark_dirty()
        return True

    def move_down(self, index: int) -> bool:
        """Swap rule slot with the one below it; returns False if out of bounds."""
        if not (0 <= index < len(self.rules) - 1):
            return False
        self.rules[index + 1], self.rules[index] = self.rules[index], self.rules[index + 1]
        self._mark_dirty()
        return True

    def reset_rules(self) -> None:
        """Reset rule slots to the starter draft while preserving `max_hint_tier`."""
        self.reset_draft()

    @property
    def has_structural_order_error(self) -> bool:
        """True when the latest evaluated run failed because ELSE appears above lower rules."""
        return bool(
            not self._dirty and self.last_result is not None and self.last_result.error_code == ERR_ELSE_BEFORE_IF
        )

    def is_misplaced_else_slot(self, index: int) -> bool:
        """True when a rule slot is an ELSE placed before the final rule on a failed order test."""
        if not self.has_structural_order_error or not self._is_valid_index(index):
            return False
        return self.rules[index]["condition"] == COND_ELSE and index < len(self.rules) - 1

    def _shake_error_codes(self) -> tuple[str, ...]:
        return (ERR_SSR_SOLD,)

    def row_feedback_anim(self, row: dict[str, Any]) -> str:
        """Return the ATL feedback tag for a preview row after running tests (G1); sold SSR gets the trash anim."""
        base_anim = super().row_feedback_anim(row)
        is_sold_ssr = row.get("rarity") == RARITY_SSR and row.get("actual_action") == ACTION_SELL
        if base_anim == ROW_ANIM_FAIL and is_sold_ssr:
            return ROW_ANIM_SSR_TRASH
        return base_anim

    def preview_rows(self) -> list[dict[str, Any]]:
        """Return latest evaluated rows or neutral pending preview before first test."""
        if self.last_result is not None:
            return self.last_result.rows_preview
        return [
            {
                "item_id": item["item_id"],
                "item_name": item["item_name"],
                "rarity": item["rarity"],
                "expected_action": self.engine.variant.expected_action(item),
                "actual_action": ACTION_PENDING,
                "status": STATUS_PENDING,
            }
            for item in self.engine.items
        ]
