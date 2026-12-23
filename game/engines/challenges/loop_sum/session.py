"""`LoopSumSession`: ViewModel of the `laptop_loop_challenge` screen."""

from engines.challenges.loop_sum.engine import LoopSumEngine
from engines.challenges.loop_sum.rules import (
    CODE_FOR,
    CODE_INIT,
    CODE_RETURN,
    POSITION_SLOTS,
    SLOT_CONDITION,
    SLOT_IDS,
    SLOT_OPERATION,
    SLOT_RETURN,
    SLOT_TAGS,
    SLOT_TOTAL_INIT,
    LoopCodeLine,
    SlotDisplay,
    TotalSummary,
    is_valid_draft,
    simulate_sell_total,
)
from engines.challenges.shared.item_code import POSITION_AFTER_LOOP, POSITION_BEFORE_LOOP, code_line, if_line
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeResult,
    resolve_localized,
)
from engines.core.session_base import ChallengeSessionBase
from engines.screenplay.ui_labels import POSITION_LABELS, SLOT_LABELS

FIRST_LINE_NO = 1


class LoopSumSession(ChallengeSessionBase):
    """Testable ViewModel for the `laptop_loop_challenge` screen (4 cyclable slots + trace)."""

    slot_ids: tuple[str, ...] = SLOT_IDS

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

    def run_tests(self, language: str | None = DEFAULT_LANGUAGE) -> ChallengeResult:
        """Run the shared test flow and keep the value the drafted function returned."""
        result = super().run_tests(language)
        is_valid = is_valid_draft(self.draft, self.engine.variant.slot_options)
        self.last_total = simulate_sell_total(self.draft, self.engine.items)[1] if is_valid else None
        return result

    # Slots
    def slot_tag(self, slot_id: str) -> str:
        return SLOT_TAGS.get(slot_id, "")

    def slot_label(self, slot_id: str, language: str | None = DEFAULT_LANGUAGE) -> str:
        return resolve_localized(SLOT_LABELS.get(slot_id, {}), language)

    def slot_display(self, slot_id: str, language: str | None = DEFAULT_LANGUAGE) -> SlotDisplay:
        """Current slot value: positions are localized words, condition/operation are code."""
        value = self.draft.get(slot_id, "")
        if slot_id in POSITION_SLOTS:
            return SlotDisplay(text=resolve_localized(POSITION_LABELS.get(value, {}), language), is_code=False)
        return SlotDisplay(text=value, is_code=True)

    def cycle_slot(self, slot_id: str, step: int = 1) -> None:
        """Move a slot to the next/previous option (wraps around); unknown slots are ignored."""
        options = self.engine.variant.slot_options.get(slot_id)
        if not options:
            return
        current = self.draft.get(slot_id)
        position = options.index(current) if current in options else 0
        self.draft[slot_id] = options[(position + step) % len(options)]
        self._mark_dirty()

    def code_lines(self) -> list[LoopCodeLine]:
        """Always 8 code lines; the unused position of S1/S4 is a ghost line (no code)."""
        init_before = self.draft[SLOT_TOTAL_INIT] == POSITION_BEFORE_LOOP
        return_after = self.draft[SLOT_RETURN] == POSITION_AFTER_LOOP
        layout = (
            (self.engine.variant.code_def, None, False),
            (code_line(1, CODE_INIT), SLOT_TOTAL_INIT, not init_before),
            (CODE_FOR, None, False),
            (code_line(2, CODE_INIT), SLOT_TOTAL_INIT, init_before),
            (if_line(2, self.draft[SLOT_CONDITION]), SLOT_CONDITION, False),
            (code_line(3, self.draft[SLOT_OPERATION]), SLOT_OPERATION, False),
            (code_line(2, CODE_RETURN), SLOT_RETURN, return_after),
            (code_line(1, CODE_RETURN), SLOT_RETURN, not return_after),
        )
        return [
            LoopCodeLine(line_no=number, code="" if is_ghost else code, slot_id=slot_id, is_ghost=is_ghost)
            for number, (code, slot_id, is_ghost) in enumerate(layout, start=FIRST_LINE_NO)
        ]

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
