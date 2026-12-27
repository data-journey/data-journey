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
    STARTER_CHOICES,
    CaseRow,
    CaseView,
    FunctionCaseGroup,
    format_value,
)
from engines.core.code_editor import FIRST_LINE_NO, CodeEditorSession, EditorLine, LineOption
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    PENDING_MARK,
    STATUS_PASS,
    resolve_localized,
)
from engines.screenplay.ui_labels import CASE_LABELS, POSITION_LABELS


class FixFunctionsSession(CodeEditorSession):
    """Testable ViewModel for the `laptop_debug_challenge` screen (code lines + inline picker)."""

    file_label: str = FILE_LABEL_FIX_FUNCTIONS

    def __init__(self, engine: FixFunctionsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or FixFunctionsEngine(), is_replay=is_replay)
        self.choices: dict[str, str] = self.engine.default_submission()

    # ChallengeSessionBase hooks
    def current_submission(self) -> dict[str, str]:
        return dict(self.choices)

    def _restore_starter_draft(self) -> None:
        self.choices = self.engine.default_submission()

    def _is_draft_valid(self) -> bool:
        return self.choices.keys() == LINE_OPTIONS.keys() and all(
            choice in LINE_OPTIONS[line_id] for line_id, choice in self.choices.items()
        )

    # Code view
    def code_lines(self) -> list[EditorLine]:
        """13 lines numbered as one file: count_ssr (6), a blank line, sell_total (6)."""
        lines: list[EditorLine] = []
        for function_id in FUNCTION_ORDER:
            if lines:
                lines.append(EditorLine(FIRST_LINE_NO + len(lines), ""))
            for line_id, fixed_code in FUNCTION_LAYOUT[function_id]:
                lines.append(self._code_line(FIRST_LINE_NO + len(lines), line_id, fixed_code))
        return lines

    def _code_line(self, line_no: int, line_id: str | None, fixed_code: str) -> EditorLine:
        if line_id is None:
            return EditorLine(line_no, fixed_code)
        choice = self.choices[line_id]
        return EditorLine(
            line_no=line_no,
            code=LINE_OPTIONS[line_id][choice],
            line_id=line_id,
            is_edited=choice != STARTER_CHOICES[line_id],
            is_focused=line_id in self.hint_line_ids,
        )

    @property
    def hint_line_ids(self) -> tuple[str, ...]:
        """Lines highlighted in the gutter: Lia's walkthrough focus, or the bug lines after hint 2.

        Nothing stays highlighted once the tests pass, so the "edited" marks show again.
        """
        if self.can_complete:
            return ()
        if self.walkthrough.is_showing:
            focus_id = self.walkthrough.focus_id
            return (focus_id,) if focus_id else ()
        if self.max_hint_tier < HINT_TIER_SHOWS_BUG_LINES:
            return ()
        return BUG_LINES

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

    def _apply_option(self, line_id: str, token: str) -> None:
        self.choices[line_id] = token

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
            passed = sum(1 for row in rows if row.status == STATUS_PASS)
            is_stale = self.has_untested_edits
            groups.append(
                FunctionCaseGroup(
                    function_id=function_id,
                    function_signature=FUNCTION_SIGNATURES[function_id],
                    passed=passed,
                    total=len(rows),
                    passed_text=PENDING_MARK if is_stale else str(passed),
                    is_done=not is_stale and passed == len(rows),
                    cases=tuple(self._case_view(row, is_pending, language) for row in rows),
                )
            )
        return groups
