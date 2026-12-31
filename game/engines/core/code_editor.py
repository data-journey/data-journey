"""The code editor of the NekoCode window: its lines, its inline picker and the player's cursor.

Every code challenge shows a Python file whose ► lines open a list of alternatives.
`CodeEditorSession` owns that interaction once; each challenge Session only says which
lines its draft produces, which options a line has and how a choice changes the draft.
"""

from abc import abstractmethod
from dataclasses import dataclass

from engines.core.contracts import DEFAULT_LANGUAGE, ChallengeResult
from engines.core.session_base import ChallengeSessionBase

FIRST_LINE_NO = 1

TEST_FILE_PREFIX = "test_"


@dataclass(frozen=True)
class LineMove:
    """The rule a ▲ ▼ pair moves, and which directions are still free."""

    rule_index: int
    can_move_up: bool
    can_move_down: bool


@dataclass(frozen=True)
class EditorLine:
    """One line of the file on screen; `line_id` is None on read-only lines."""

    line_no: int
    code: str
    line_id: str | None = None
    is_edited: bool = False
    is_flagged: bool = False
    is_focused: bool = False
    move: LineMove | None = None

    @property
    def is_editable(self) -> bool:
        return self.line_id is not None


@dataclass(frozen=True)
class LineOption:
    """One alternative of an editable line, as the picker lists it."""

    token: str
    code: str
    label: str | None
    is_current: bool
    is_original: bool


class CodeEditorSession(ChallengeSessionBase):
    """Contract and shared picker behaviour of every challenge edited line by line.

    Invariants:
    - At most one picker is open, always on an editable line.
    - Picking the current option closes the picker and never marks the draft dirty.
    """

    # Class defaults, so sessions restored from older saves start with the picker closed.
    open_line_id: str | None = None
    cursor_line_id: str | None = None
    file_label: str = ""
    # Challenges that can also be typed turn these on (`TypedEditorSession`).
    has_typing: bool = False
    is_typing: bool = False

    # Hooks each challenge implements -------------------------------------------------
    @abstractmethod
    def code_lines(self) -> list[EditorLine]:
        """The file as the draft writes it right now."""

    @abstractmethod
    def line_options(self, line_id: str, language: str | None = DEFAULT_LANGUAGE) -> list[LineOption]:
        """Alternatives of an editable line (empty for unknown ids)."""

    @abstractmethod
    def _apply_option(self, line_id: str, token: str) -> None:
        """Write a valid, different option into the draft."""

    # What the editor shows -------------------------------------------------------------
    @property
    def test_command(self) -> str:
        """Command line shown on top of the terminal."""
        return f"> python {TEST_FILE_PREFIX}{self.file_label.removeprefix(TEST_FILE_PREFIX)}"

    @property
    def edited_count(self) -> int:
        """Lines that differ from the file the player received."""
        return sum(1 for line in self.code_lines() if line.is_edited)

    @property
    def cursor_line_no(self) -> int:
        """Line number of the last line the player clicked (the first line before any click)."""
        if self.cursor_line_id is None:
            return FIRST_LINE_NO
        return next((line.line_no for line in self.code_lines() if line.line_id == self.cursor_line_id), FIRST_LINE_NO)

    @property
    def open_line_index(self) -> int | None:
        """Index in `code_lines()` of the line whose picker is open (to anchor the popover)."""
        if self.open_line_id is None:
            return None
        line_ids = [line.line_id for line in self.code_lines()]
        return line_ids.index(self.open_line_id) if self.open_line_id in line_ids else None

    # Picker actions --------------------------------------------------------------------
    def toggle_line_picker(self, line_id: str) -> None:
        """Open the picker on `line_id`, close it if already open; ignores read-only lines."""
        if not self.line_options(line_id):
            return
        self.cursor_line_id = line_id
        self.open_line_id = None if self.open_line_id == line_id else line_id

    def close_line_picker(self) -> None:
        self.open_line_id = None

    def choose_line_option(self, line_id: str, token: str) -> None:
        """Swap a line to another option and close the picker; only a real change marks the draft dirty."""
        chosen = next((option for option in self.line_options(line_id) if option.token == token), None)
        if chosen is None:
            return
        self.close_line_picker()
        if chosen.is_current:
            return
        self._apply_option(line_id, token)
        self._mark_dirty()

    # Shared flow -----------------------------------------------------------------------
    def run_tests(self, language: str | None = DEFAULT_LANGUAGE) -> ChallengeResult:
        self.close_line_picker()
        return super().run_tests(language)

    def reset_draft(self) -> None:
        self.close_line_picker()
        self.cursor_line_id = None
        super().reset_draft()
