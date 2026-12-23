"""`FixFunctionsSession`: ViewModel of the `laptop_debug_challenge` screen."""

from engines.challenges.fix_functions.content import FILE_LABEL_FIX_FUNCTIONS
from engines.challenges.fix_functions.engine import FixFunctionsEngine
from engines.challenges.fix_functions.rules import (
    BUG_LINES,
    FUNCTION_LAYOUT,
    FUNCTION_ORDER,
    FUNCTION_SIGNATURES,
    HINT_TIER_SHOWS_BUG_LINES,
    LINE_OPTIONS,
    LINE_ORDER,
    STARTER_CHOICES,
    CaseRow,
    CaseView,
    FixCodeLine,
    FunctionCaseGroup,
    LineOption,
    format_value,
)
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    PENDING_MARK,
    STATUS_PASS,
    ChallengeResult,
    resolve_localized,
)
from engines.core.session_base import ChallengeSessionBase
from engines.screenplay.ui_labels import CASE_LABELS, POSITION_LABELS

FIRST_LINE_NO = 1
SEPARATOR_LINE_NO = 0
SEPARATOR_LINE = FixCodeLine(None, SEPARATOR_LINE_NO, "", is_editable=False, is_edited=False, is_blank=True)


class FixFunctionsSession(ChallengeSessionBase):
    """Testable ViewModel for the `laptop_debug_challenge` screen (code lines + inline picker)."""

    file_label: str = FILE_LABEL_FIX_FUNCTIONS

    def __init__(self, engine: FixFunctionsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or FixFunctionsEngine(), is_replay=is_replay)
        self.choices: dict[str, str] = self.engine.default_submission()
        self.open_line_id: str | None = None

    # ChallengeSessionBase hooks
    def current_submission(self) -> dict[str, str]:
        return dict(self.choices)

    def _restore_starter_draft(self) -> None:
        self.choices = self.engine.default_submission()
        self.open_line_id = None

    def run_tests(self, language: str | None = DEFAULT_LANGUAGE) -> ChallengeResult:
        self.open_line_id = None
        return super().run_tests(language)

    # Code view
    def _is_edited(self, line_id: str) -> bool:
        return self.choices[line_id] != STARTER_CHOICES[line_id]

    def code_lines(self) -> list[FixCodeLine]:
        """13 lines: count_ssr (6), a blank separator, sell_total (6); editable lines show the chosen option."""
        lines: list[FixCodeLine] = []
        for function_id in FUNCTION_ORDER:
            if lines:
                lines.append(SEPARATOR_LINE)
            for line_no, (line_id, fixed_code) in enumerate(FUNCTION_LAYOUT[function_id], start=FIRST_LINE_NO):
                lines.append(self._code_line(line_id, line_no, fixed_code))
        return lines

    def _code_line(self, line_id: str | None, line_no: int, fixed_code: str) -> FixCodeLine:
        if line_id is None:
            return FixCodeLine(None, line_no, fixed_code, is_editable=False, is_edited=False, is_blank=False)
        code = LINE_OPTIONS[line_id][self.choices[line_id]]
        return FixCodeLine(line_id, line_no, code, is_editable=True, is_edited=self._is_edited(line_id), is_blank=False)

    @property
    def open_line_index(self) -> int | None:
        """Index in `code_lines()` of the line whose picker is open (to anchor the popover)."""
        if self.open_line_id is None:
            return None
        line_ids = [line.line_id for line in self.code_lines()]
        return line_ids.index(self.open_line_id) if self.open_line_id in line_ids else None

    @property
    def edited_count(self) -> int:
        return sum(1 for line_id in LINE_ORDER if self._is_edited(line_id))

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

    def line_options(self, line_id: str, language: str | None = DEFAULT_LANGUAGE) -> list[LineOption]:
        """Options of an editable line, marking the current and the original one.

        Position options ("inside/after the for") also carry a localized label.
        """
        return [
            LineOption(
                token=token,
                code=code,
                label=resolve_localized(POSITION_LABELS[token], language) if token in POSITION_LABELS else None,
                is_current=self.choices.get(line_id) == token,
                is_original=STARTER_CHOICES.get(line_id) == token,
            )
            for token, code in LINE_OPTIONS.get(line_id, {}).items()
        ]

    def choose_line_option(self, line_id: str, token: str) -> None:
        """Swap a line to another option and close the picker; only a real change marks the draft dirty."""
        if token not in LINE_OPTIONS.get(line_id, {}):
            return
        self.open_line_id = None
        if self.choices[line_id] == token:
            return
        self.choices[line_id] = token
        self._mark_dirty()

    # Results
    def _case_view(self, row: CaseRow, is_pending: bool, language: str | None) -> CaseView:
        return CaseView(
            input_text=resolve_localized(CASE_LABELS[row.case_id], language),
            expected_text=format_value(row.expected),
            actual_text=PENDING_MARK if is_pending else format_value(row.actual),
            actual_is_error=not is_pending and row.actual is None,
            status=row.status,
        )

    def test_groups(self, language: str | None = DEFAULT_LANGUAGE) -> list[FunctionCaseGroup]:
        """Cases grouped per function for the right-hand table."""
        is_pending = self.last_result is None
        all_rows = self.results.rows()
        groups: list[FunctionCaseGroup] = []
        for function_id in FUNCTION_ORDER:
            rows = [row for row in all_rows if row.function_id == function_id]
            groups.append(
                FunctionCaseGroup(
                    function_id=function_id,
                    function_signature=FUNCTION_SIGNATURES[function_id],
                    passed=sum(1 for row in rows if row.status == STATUS_PASS),
                    total=len(rows),
                    cases=tuple(self._case_view(row, is_pending, language) for row in rows),
                )
            )
        return groups
