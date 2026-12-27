"""`LoopSumSession`: ViewModel of the `laptop_loop_challenge` screen."""

from engines.challenges.loop_sum.engine import LoopSumEngine
from engines.challenges.loop_sum.rules import (
    CODE_FOR,
    CODE_INIT,
    CODE_RETURN,
    SLOT_CONDITION,
    SLOT_OPERATION,
    SLOT_RETURN,
    SLOT_TOTAL_INIT,
    TotalSummary,
    is_valid_draft,
    simulate_sell_total,
)
from engines.challenges.shared.item_code import POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP, code_line, if_line
from engines.core.code_editor import FIRST_LINE_NO, CodeEditorSession, EditorLine, LineOption
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeResult,
    resolve_localized,
)
from engines.screenplay.ui_labels import POSITION_LABELS

OUTSIDE_LOOP_DEPTH = 1
INSIDE_LOOP_DEPTH = 2
INSIDE_IF_DEPTH = 3


class LoopSumSession(CodeEditorSession):
    """Testable ViewModel for the `laptop_loop_challenge` screen (4 editable lines + trace)."""

    def __init__(self, engine: LoopSumEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or LoopSumEngine(), is_replay=is_replay)
        self.file_label: str = self.engine.variant.file_label
        self.draft: dict[str, str] = self.engine.default_submission()
        self.last_total: int | None = None

    # ChallengeSessionBase hooks
    def current_submission(self) -> dict[str, str]:
        return dict(self.draft)

    def _restore_starter_draft(self) -> None:
        self.draft = self.engine.default_submission()
        self.last_total = None

    def _is_draft_valid(self) -> bool:
        return is_valid_draft(self.draft, self.engine.variant.slot_options)

    def _evaluate_draft(self, language: str | None) -> ChallengeResult:
        """Evaluate and keep the value the drafted function returned."""
        result = super()._evaluate_draft(language)
        self.last_total = simulate_sell_total(self.draft, self.engine.items)[1] if self._is_draft_valid() else None
        return result

    # Code view
    def _slot_code(self, slot_id: str, value: str) -> str:
        """The Python line that `value` writes for a slot; position slots only change the indentation."""
        depth = INSIDE_LOOP_DEPTH if value == POSITION_INSIDE_LOOP else OUTSIDE_LOOP_DEPTH
        codes = {
            SLOT_TOTAL_INIT: code_line(depth, CODE_INIT),
            SLOT_CONDITION: if_line(INSIDE_LOOP_DEPTH, value),
            SLOT_OPERATION: code_line(INSIDE_IF_DEPTH, value),
            SLOT_RETURN: code_line(depth, CODE_RETURN),
        }
        return codes[slot_id]

    def _slot_line(self, line_no: int, slot_id: str) -> EditorLine:
        value = self.draft[slot_id]
        return EditorLine(
            line_no=line_no,
            code=self._slot_code(slot_id, value),
            line_id=slot_id,
            is_edited=value != self.engine.default_submission()[slot_id],
            is_flagged=self.is_flagged_slot(slot_id),
            is_focused=self.hint_target_slot_id == slot_id,
        )

    def code_lines(self) -> list[EditorLine]:
        """Always 6 lines; `total = 0` sits before or after the `for` line, as the draft says."""
        starts_before_loop = self.draft[SLOT_TOTAL_INIT] == POSITION_BEFORE_LOOP
        head = (SLOT_TOTAL_INIT, None) if starts_before_loop else (None, SLOT_TOTAL_INIT)
        lines = [EditorLine(FIRST_LINE_NO, self.engine.variant.code_def)]
        for slot_id in (*head, SLOT_CONDITION, SLOT_OPERATION, SLOT_RETURN):
            line_no = FIRST_LINE_NO + len(lines)
            lines.append(EditorLine(line_no, CODE_FOR) if slot_id is None else self._slot_line(line_no, slot_id))
        return lines

    def line_options(self, line_id: str, language: str | None = DEFAULT_LANGUAGE) -> list[LineOption]:
        """Options of a slot; positions also carry a localized label ("before the for")."""
        original = self.engine.default_submission().get(line_id)
        return [
            LineOption(
                token=value,
                code=self._slot_code(line_id, value),
                label=resolve_localized(POSITION_LABELS[value], language) if value in POSITION_LABELS else None,
                is_current=self.draft.get(line_id) == value,
                is_original=original == value,
            )
            for value in self.engine.variant.slot_options.get(line_id, ())
        ]

    def _apply_option(self, line_id: str, token: str) -> None:
        self.draft[line_id] = token

    # Feedback
    def is_flagged_slot(self, slot_id: str) -> bool:
        """True only for the slot behind the main error of the latest test (no pending edit)."""
        error_code = self.failed_error_code
        return error_code is not None and self.engine.variant.error_slot.get(error_code) == slot_id

    @property
    def hint_target_slot_id(self) -> str | None:
        """Slot to highlight: Lia's walkthrough focus, or the top wrong slot while hint 3 is shown."""
        if self.walkthrough.is_showing:
            return self.walkthrough.focus_id
        if not self.is_final_hint_showing:
            return None
        error_code = self.engine.first_error(self.draft)
        return self.engine.variant.error_slot.get(error_code) if error_code else None

    def total_summary(self) -> TotalSummary:
        """Returned total vs expected; the verdict of the test run."""
        expected = self.engine.expected_total
        if self.last_result is None:
            return TotalSummary(actual=None, expected=expected, status=STATUS_PENDING)
        status = STATUS_PASS if self.last_result.passed else STATUS_FAIL
        return TotalSummary(actual=self.last_total, expected=expected, status=status)
