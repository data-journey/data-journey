"""`BackpackFilterSession`: ViewModel of the `laptop_challenge` screen."""

from engines.challenges.backpack_filter.engine import DEFAULT_ENGINE, BackpackFilterEngine, Rule
from engines.challenges.backpack_filter.rules import (
    COND_ELSE,
    DEFAULT_FILTER_FILE_LABEL,
    ERR_ELSE_BEFORE_IF,
    ERR_SSR_SOLD,
    FILTER_FUNCTION_SIGNATURE,
    KEYWORD_ELIF,
    KEYWORD_ELSE,
    KEYWORD_IF,
    RULE_ACTION,
    RULE_CONDITION,
    RULE_FIELD_OPTIONS,
)
from engines.challenges.shared.item_code import code_line
from engines.core.code_editor import FIRST_LINE_NO, CodeEditorSession, EditorLine, LineMove, LineOption
from engines.core.contracts import DEFAULT_LANGUAGE

FIRST_RULE_INDEX = 0


def rule_line_id(index: int, field: str) -> str:
    """Id of the editor line that shows `field` of the rule at `index`."""
    return f"{field}_{index}"


class BackpackFilterSession(CodeEditorSession):
    """Testable ViewModel of the filter file: each rule is a condition line and a return line."""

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

    def _is_draft_valid(self) -> bool:
        """Same number of rules as the starter file, each with known options."""
        return len(self.rules) == len(self.engine.default_submission()) and all(
            rule.get(field) in options for rule in self.rules for field, options in RULE_FIELD_OPTIONS.items()
        )

    def _is_valid_index(self, index: int) -> bool:
        return FIRST_RULE_INDEX <= index < len(self.rules)

    # Code view -------------------------------------------------------------------------
    def rule_keyword(self, index: int, condition: str | None = None) -> str:
        """Keyword (`IF`, `ELIF`, or `ELSE`) of a rule, with its own condition or the given one."""
        if not self._is_valid_index(index):
            return KEYWORD_IF
        if (condition or self.rules[index][RULE_CONDITION]) == COND_ELSE:
            return KEYWORD_ELSE
        return KEYWORD_IF if index == FIRST_RULE_INDEX else KEYWORD_ELIF

    def _field_code(self, index: int, field: str, value: str) -> str:
        """The Python line that `value` writes in the condition or return line of a rule."""
        if field == RULE_ACTION:
            return code_line(2, f'return "{value}"')
        keyword = self.rule_keyword(index, value)
        test = "" if keyword == KEYWORD_ELSE else f" {value}"
        return code_line(1, f"{keyword.lower()}{test}:")

    def code_lines(self) -> list[EditorLine]:
        """The signature plus 2 lines per rule: the condition (which ▲ ▼ moves) and its return."""
        starter = self.engine.default_submission()
        last_index = len(self.rules) - 1
        lines = [EditorLine(FIRST_LINE_NO, FILTER_FUNCTION_SIGNATURE)]
        for index, rule in enumerate(self.rules):
            for field in RULE_FIELD_OPTIONS:
                is_condition = field == RULE_CONDITION
                lines.append(
                    EditorLine(
                        line_no=FIRST_LINE_NO + len(lines),
                        code=self._field_code(index, field, rule[field]),
                        line_id=rule_line_id(index, field),
                        is_edited=rule[field] != starter[index][field],
                        is_flagged=is_condition and self.is_misplaced_else_slot(index),
                        move=LineMove(index, index > FIRST_RULE_INDEX, index < last_index) if is_condition else None,
                    )
                )
        return lines

    def _line_target(self, line_id: str) -> tuple[int, str] | None:
        """(rule index, field) behind an editor line; None for unknown ids."""
        targets = {
            rule_line_id(index, field): (index, field)
            for index in range(len(self.rules))
            for field in RULE_FIELD_OPTIONS
        }
        return targets.get(line_id)

    def line_options(self, line_id: str, language: str | None = DEFAULT_LANGUAGE) -> list[LineOption]:
        target = self._line_target(line_id)
        if target is None:
            return []
        index, field = target
        original = self.engine.default_submission()[index][field]
        return [
            LineOption(
                token=value,
                code=self._field_code(index, field, value),
                label=None,
                is_current=self.rules[index][field] == value,
                is_original=original == value,
            )
            for value in RULE_FIELD_OPTIONS[field]
        ]

    def _apply_option(self, line_id: str, token: str) -> None:
        index, field = self._line_target(line_id)
        self.rules[index][field] = token

    # Rule order ------------------------------------------------------------------------
    def _swap(self, upper: int, lower: int) -> None:
        """Swap two adjacent rules (ignored when either is out of bounds)."""
        if not (self._is_valid_index(upper) and self._is_valid_index(lower)):
            return
        self.close_line_picker()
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
