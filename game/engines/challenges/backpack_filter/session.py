"""`BackpackFilterSession`: ViewModel of the `laptop_challenge` screen."""

from engines.challenges.backpack_filter.engine import DEFAULT_ENGINE, BackpackFilterEngine, Rule
from engines.challenges.backpack_filter.rules import (
    COND_ELSE,
    DEFAULT_FILTER_FILE_LABEL,
    ELSE_CODE,
    ERR_ELSE_BEFORE_IF,
    ERR_SSR_SOLD,
    KEYWORD_ELIF,
    KEYWORD_ELSE,
    KEYWORD_IF,
    RULE_ACTION,
    RULE_CONDITION,
    VALID_ACTIONS,
    VALID_CONDITIONS,
)
from engines.core.session_base import ChallengeSessionBase

FIRST_RULE_INDEX = 0


class BackpackFilterSession(ChallengeSessionBase):
    """Testable UI ViewModel/Controller for the Chapter 0 `laptop_challenge` screen."""

    shake_error_codes = (ERR_SSR_SOLD,)
    # Class default, so sessions restored from older saves still name their file.
    file_label: str = DEFAULT_FILTER_FILE_LABEL

    def __init__(
        self,
        engine: BackpackFilterEngine | None = None,
        is_replay: bool = False,
    ) -> None:
        super().__init__(engine or DEFAULT_ENGINE, is_replay=is_replay)
        self.rules: list[Rule] = self.engine.default_submission()
        self.file_label = self.engine.variant.file_label

    def current_submission(self) -> list[Rule]:
        return self.rules

    def _restore_starter_draft(self) -> None:
        self.rules = self.engine.default_submission()

    def _is_valid_index(self, index: int) -> bool:
        return FIRST_RULE_INDEX <= index < len(self.rules)

    def rule_keyword(self, index: int) -> str:
        """Return display keyword (`IF`, `ELIF`, or `ELSE`) for a rule slot."""
        if not self._is_valid_index(index):
            return KEYWORD_IF
        if self.rules[index][RULE_CONDITION] == COND_ELSE:
            return KEYWORD_ELSE
        return KEYWORD_IF if index == FIRST_RULE_INDEX else KEYWORD_ELIF

    def is_else_rule(self, index: int) -> bool:
        return self.rule_keyword(index) == KEYWORD_ELSE

    def condition_code(self, index: int) -> str:
        """The rule's condition as Python code (`else` takes the place of the whole test)."""
        return ELSE_CODE if self.is_else_rule(index) else self.rules[index][RULE_CONDITION]

    def action_code(self, index: int) -> str:
        """The rule's action as the string literal the function returns."""
        return f'"{self.rules[index][RULE_ACTION]}"'

    def _cycle(self, index: int, field: str, options: tuple[str, ...], step: int) -> None:
        """Advance `field` of a rule slot to the next/previous allowed option (wraps around)."""
        if not self._is_valid_index(index):
            return
        current = self.rules[index][field]
        position = options.index(current) if current in options else 0
        self.rules[index][field] = options[(position + step) % len(options)]
        self._mark_dirty()

    def cycle_condition(self, index: int, step: int = 1) -> None:
        self._cycle(index, RULE_CONDITION, VALID_CONDITIONS, step)

    def cycle_action(self, index: int, step: int = 1) -> None:
        self._cycle(index, RULE_ACTION, VALID_ACTIONS, step)

    def _swap(self, upper: int, lower: int) -> None:
        """Swap two adjacent rule slots (ignored when either is out of bounds)."""
        if not (self._is_valid_index(upper) and self._is_valid_index(lower)):
            return
        self.rules[upper], self.rules[lower] = self.rules[lower], self.rules[upper]
        self._mark_dirty()

    def move_up(self, index: int) -> None:
        self._swap(index - 1, index)

    def move_down(self, index: int) -> None:
        self._swap(index, index + 1)

    @property
    def has_structural_order_error(self) -> bool:
        """True while the latest test failed because ELSE sits above lower rules."""
        return self.failed_error_code == ERR_ELSE_BEFORE_IF

    def is_misplaced_else_slot(self, index: int) -> bool:
        """True when a rule slot is an ELSE placed before the final rule on a failed order test."""
        if not self.has_structural_order_error or not self._is_valid_index(index):
            return False
        return self.rules[index][RULE_CONDITION] == COND_ELSE and index < len(self.rules) - 1
