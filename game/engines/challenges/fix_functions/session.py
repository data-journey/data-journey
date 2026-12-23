"""`FixFunctionsSession`: ViewModel of the `laptop_debug_challenge` screen."""

from typing import Any

from engines.challenges.fix_functions.content import FILE_LABEL_FIX_FUNCTIONS
from engines.challenges.fix_functions.engine import FixFunctionsEngine
from engines.challenges.fix_functions.rules import (
    BUG_LINES,
    CASE_LABELS,
    FUNCTION_LAYOUT,
    FUNCTION_ORDER,
    FUNCTION_SIGNATURES,
    HINT_TIER_SHOWS_BUG_LINES,
    LINE_OPTIONS,
    LINE_ORDER,
    OPTION_LABELS,
    ORIGINAL_OPTION,
    PENDING_TEXT,
    ROW_ACTUAL,
    ROW_CASE,
    ROW_EXPECTED,
    ROW_FUNCTION,
    ROW_INPUT_IDS,
    ROW_STATUS,
    STARTER_CHOICES,
    TEST_CASES,
    format_value,
)
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeResult,
    resolve_localized,
)
from engines.core.mentors import (
    EXPR_SMUG,
    HINT_MENTOR_DISPATCH,
    MENTOR_YARA,
)
from engines.core.session_base import ChallengeSessionBase
from engines.screenplay.chapter_00 import FIX_FUNCTIONS


class FixFunctionsSession(ChallengeSessionBase):
    """Testable ViewModel for the `laptop_debug_challenge` screen (code lines + inline picker)."""

    def __init__(self, engine: FixFunctionsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or FixFunctionsEngine(), is_replay=is_replay)
        self.choices: dict[str, int] = self.engine.default_submission()
        self.open_line_id: str | None = None

    # ChallengeSessionBase hooks
    def current_submission(self) -> dict[str, int]:
        return dict(self.choices)

    def _restore_starter_draft(self) -> None:
        self.choices = self.engine.default_submission()
        self.open_line_id = None

    def hint_mentor(self, tier: int) -> tuple[str, str]:
        return HINT_MENTOR_DISPATCH[tier]

    def pretest_panel(self) -> tuple[str, str, dict[str, str]]:
        return MENTOR_YARA, EXPR_SMUG, FIX_FUNCTIONS.pretest

    def run_tests(self, language: str | None = DEFAULT_LANGUAGE) -> ChallengeResult:
        self.open_line_id = None
        return super().run_tests(language)

    @property
    def file_label(self) -> str:
        return FILE_LABEL_FIX_FUNCTIONS

    # Code view
    def code_lines(self) -> list[dict[str, Any]]:
        """13 lines: count_ssr (6), a blank separator, sell_total (6); editable lines show the chosen option."""
        lines: list[dict[str, Any]] = []
        for function_id in FUNCTION_ORDER:
            if lines:
                lines.append(self._line(None, 0, "", is_blank=True))
            for line_no, (line_id, fixed_code) in enumerate(FUNCTION_LAYOUT[function_id], start=1):
                code = LINE_OPTIONS[line_id][self.choices[line_id]][0] if line_id else fixed_code
                lines.append(self._line(line_id, line_no, code))
        return lines

    def _line(self, line_id: str | None, line_no: int, code: str, is_blank: bool = False) -> dict[str, Any]:
        is_edited = bool(line_id) and self.choices[line_id] != STARTER_CHOICES[line_id]
        return {
            "line_id": line_id,
            "line_no": line_no,
            "code": code,
            "is_editable": bool(line_id),
            "is_edited": is_edited,
            "is_blank": is_blank,
        }

    @property
    def open_line_index(self) -> int | None:
        """Index in `code_lines()` of the line whose picker is open (to anchor the popover)."""
        if self.open_line_id is None:
            return None
        ids = [line["line_id"] for line in self.code_lines()]
        return ids.index(self.open_line_id) if self.open_line_id in ids else None

    @property
    def edited_count(self) -> int:
        return sum(1 for line_id in LINE_ORDER if self.choices[line_id] != STARTER_CHOICES[line_id])

    @property
    def hint_line_ids(self) -> tuple[str, ...]:
        """Lines highlighted in the gutter: Lia's walkthrough focus, or the bug lines after hint 2."""
        if self.walkthrough.is_showing:
            focus_id = self.walkthrough.focus_id
            return (focus_id,) if focus_id else ()
        if self.max_hint_tier < HINT_TIER_SHOWS_BUG_LINES:
            return ()
        return BUG_LINES

    # Picker actions
    def toggle_line_picker(self, line_id: str) -> None:
        """Open the picker on `line_id`, close it if already open; ignores fixed lines."""
        if line_id not in LINE_OPTIONS:
            return
        self.open_line_id = None if self.open_line_id == line_id else line_id

    def close_line_picker(self) -> None:
        self.open_line_id = None

    def line_options(self, line_id: str, language: str | None = DEFAULT_LANGUAGE) -> list[dict[str, Any]]:
        """Options of an editable line, marking the current and the original one."""
        options = LINE_OPTIONS.get(line_id, ())
        return [
            {
                "option_index": index,
                "code": code,
                "label": resolve_localized(OPTION_LABELS[(line_id, index)], language)
                if (line_id, index) in OPTION_LABELS
                else None,
                "is_current": self.choices.get(line_id) == index,
                "is_original": index == ORIGINAL_OPTION,
            }
            for index, (code, _token) in enumerate(options)
        ]

    def choose_line_option(self, line_id: str, option_index: int) -> None:
        """Swap a line to another option and close the picker; only a real change marks the draft dirty."""
        if line_id not in LINE_OPTIONS or not 0 <= option_index < len(LINE_OPTIONS[line_id]):
            return
        self.open_line_id = None
        if self.choices[line_id] == option_index:
            return
        self.choices[line_id] = option_index
        self._mark_dirty()

    # Results
    def preview_rows(self) -> list[dict[str, Any]]:
        if self.last_result is not None:
            return self.last_result.rows_preview
        return [
            {
                ROW_FUNCTION: function_id,
                ROW_CASE: case_id,
                ROW_INPUT_IDS: list(item_ids),
                ROW_EXPECTED: self.engine.expected_value(function_id, item_ids),
                ROW_ACTUAL: None,
                ROW_STATUS: STATUS_PENDING,
            }
            for function_id, case_id, item_ids in TEST_CASES
        ]

    def test_groups(self, language: str | None = DEFAULT_LANGUAGE) -> list[dict[str, Any]]:
        """Cases grouped per function for the right-hand table."""
        is_pending = self.last_result is None
        groups: list[dict[str, Any]] = []
        for function_id in FUNCTION_ORDER:
            rows = [row for row in self.preview_rows() if row[ROW_FUNCTION] == function_id]
            cases = [
                {
                    "input_text": resolve_localized(CASE_LABELS[row[ROW_CASE]], language),
                    "expected_text": format_value(row[ROW_EXPECTED]),
                    "actual_text": PENDING_TEXT if is_pending else format_value(row[ROW_ACTUAL]),
                    "actual_is_error": not is_pending and row[ROW_ACTUAL] is None,
                    "status": row[ROW_STATUS],
                }
                for row in rows
            ]
            groups.append(
                {
                    "function_id": function_id,
                    "function_signature": FUNCTION_SIGNATURES[function_id],
                    "passed": sum(1 for row in rows if row[ROW_STATUS] == STATUS_PASS),
                    "total": len(rows),
                    "cases": cases,
                }
            )
        return groups
