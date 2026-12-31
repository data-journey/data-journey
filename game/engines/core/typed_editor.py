"""`TypedEditorSession`: the code editor with two ways of writing the same lines, typing or blocks.

Blocks reuse the inline picker of `CodeEditorSession`; typing changes one text field per line.
"""

from dataclasses import dataclass
from enum import StrEnum
from typing import ClassVar

from engines.core.code_editor import FIRST_LINE_NO, CodeEditorSession, EditorLine, LineOption
from engines.core.contracts import DEFAULT_LANGUAGE, LocalizedText, ResultRow, resolve_localized
from engines.core.typed_engine import INDENT, MAX_PIECE_CHARS, PieceSlot, TypedPieceEngine, TypedSubmission
from engines.progression.player_name import DEFAULT_PLAYER_NAME
from engines.screenplay.ui_labels import BLANK_LINE_LABEL


class EditMode(StrEnum):
    """How the player is writing now. The values go into saves: never rename them."""

    TYPE = "type"
    BLOCKS = "blocks"


OTHER_MODE: dict[EditMode, EditMode] = {EditMode.TYPE: EditMode.BLOCKS, EditMode.BLOCKS: EditMode.TYPE}


@dataclass(frozen=True)
class TypedLine(EditorLine):
    """An editor line split around the piece the player writes; a read-only line is all `prefix`."""

    prefix: str = ""
    piece: str = ""
    suffix: str = ""
    # Levels the player indented, drawn as guides before `prefix`; only lines with `max_indent` change it.
    indent_level: int = 0
    can_indent: bool = False


class TypedEditorSession(CodeEditorSession):
    """ViewModel of the challenges that fill one piece per line.

    Invariants:
    - Each mode keeps its own draft; switching never erases the other one.
    - Both modes go through the same tests and pay the same rank.
    - Switching to a draft that writes different code asks for a new test.
    - The indentation the player chose is shared by both modes: switching never moves a line.
    """

    has_typing = True
    engine: TypedPieceEngine
    # Name of each test in the terminal, by `case_id`.
    case_labels: ClassVar[dict[str, LocalizedText]]
    # None only in sessions restored from saves older than the indentation; `rebind_engine` fills it.
    indent_levels: dict[str, int] | None = None

    def __init__(self, engine: TypedPieceEngine, is_replay: bool = False) -> None:
        super().__init__(engine, is_replay=is_replay)
        self.player_name = DEFAULT_PLAYER_NAME
        self.edit_mode = EditMode.TYPE
        # The screen rebuilds the text fields when this changes, so the text cursor starts fresh.
        self.restore_count = 0
        self._restore_starter_draft()

    def set_player_name(self, player_name: str) -> None:
        """The name on the badge: the tests and the blocks use it."""
        self.player_name = player_name

    # ChallengeSessionBase hooks ------------------------------------------------------
    def _restore_starter_draft(self) -> None:
        self.typed_pieces = {slot.line_id: slot.starter for slot in self.engine.slots}
        self.block_tokens = {slot.line_id: slot.starter_block for slot in self.engine.slots}
        self.indent_levels = {slot.line_id: 0 for slot in self.engine.slots}
        self.restore_count += 1

    def rebind_engine(self, engine: TypedPieceEngine) -> None:
        """Sessions saved before the player could indent keep their draft, with no indentation."""
        if self.indent_levels is None:
            self.indent_levels = {slot.line_id: 0 for slot in engine.slots}
        super().rebind_engine(engine)

    def _is_draft_valid(self) -> bool:
        blocks_by_line = {slot.line_id: slot.blocks for slot in self.engine.slots}
        same_lines = set(self.typed_pieces) == set(self.block_tokens) == set(self.indent_levels) == set(blocks_by_line)
        return same_lines and all(token in blocks_by_line[line_id] for line_id, token in self.block_tokens.items())

    def current_submission(self) -> TypedSubmission:
        return TypedSubmission(tuple(self._written(slot) for slot in self.engine.slots), self.player_name)

    def _is_draft_edited(self) -> bool:
        """True when either draft changed, also the one off screen."""
        slots = self.engine.slots
        return any(
            self.typed_pieces[slot.line_id] != slot.starter
            or self.block_tokens[slot.line_id] != slot.starter_block
            or self.indent_levels[slot.line_id] > 0
            for slot in slots
        )

    def pending_rows(self) -> list[ResultRow]:
        return self.engine.expected_rows(self.player_name)

    # Typing --------------------------------------------------------------------------
    @property
    def is_typing(self) -> bool:
        return self.edit_mode is EditMode.TYPE

    @property
    def active_line_id(self) -> str:
        """Line whose field receives the keyboard (the first one before any click)."""
        return self.cursor_line_id or self.engine.slots[0].line_id

    @property
    def cursor_line_no(self) -> int:
        """Before any click the cursor is already in the first field, below the given lines."""
        return next(line.line_no for line in self.code_lines() if line.line_id == self.active_line_id)

    def set_piece(self, line_id: str, text: str) -> None:
        """Keep what the player typed; only a real change asks for a new test."""
        # One line only: a line break would shift the numbers of the lines below.
        piece = "".join(text.splitlines())[:MAX_PIECE_CHARS]
        if piece == self.typed_pieces[line_id]:
            return
        self.typed_pieces[line_id] = piece
        self._mark_dirty()

    def focus_line(self, line_id: str) -> None:
        self.cursor_line_id = line_id

    def focus_next_line(self) -> None:
        """`Tab`: the next field, going back to the first after the last."""
        line_ids = [slot.line_id for slot in self.engine.slots]
        self.cursor_line_id = line_ids[(line_ids.index(self.active_line_id) + 1) % len(line_ids)]

    @property
    def can_indent_active_line(self) -> bool:
        """True when `Tab` indents the active line instead of going to the next field."""
        return self._slot(self.active_line_id).max_indent > 0

    def indent_line(self, line_id: str, levels: int) -> None:
        """Move the line `levels` to the right (negative: to the left), within 0 and the slot's `max_indent`."""
        slot = self._slot(line_id)
        indent_level = min(max(self.indent_levels[line_id] + levels, 0), slot.max_indent)
        if indent_level == self.indent_levels[line_id]:
            return
        self.indent_levels[line_id] = indent_level
        self._mark_dirty()

    def _slot(self, line_id: str) -> PieceSlot:
        return next(slot for slot in self.engine.slots if slot.line_id == line_id)

    @property
    def is_on_last_line(self) -> bool:
        return self.active_line_id == self.engine.slots[-1].line_id

    def switch_mode(self) -> None:
        """Change between typing and blocks, keeping both drafts."""
        code_before = self.current_submission()
        self.close_line_picker()
        self.edit_mode = OTHER_MODE[self.edit_mode]
        if self.current_submission() != code_before:
            self._mark_dirty()

    # CodeEditorSession hooks -----------------------------------------------------------
    def _piece(self, line_id: str) -> str:
        if self.is_typing:
            return self.typed_pieces[line_id]
        return self.engine.block_code(self.block_tokens[line_id], self.player_name)

    def _written(self, slot: PieceSlot) -> str:
        """The piece as it goes into the file: the player's indentation, then what they wrote."""
        return INDENT * self.indent_levels[slot.line_id] + self._piece(slot.line_id)

    def code_lines(self) -> list[TypedLine]:
        failed_result = self.last_result if self.failed_error_code is not None else None
        flagged_id = self.engine.flagged_line_id(failed_result) if failed_result else None
        lines = self._read_only_lines(self.engine.given_lines, FIRST_LINE_NO)
        for slot in self.engine.slots:
            lines += self._read_only_lines(slot.lines_above, FIRST_LINE_NO + len(lines))
            piece = self._piece(slot.line_id)
            indent_level = self.indent_levels[slot.line_id]
            lines.append(
                TypedLine(
                    line_no=FIRST_LINE_NO + len(lines),
                    code=slot.code(self._written(slot)),
                    line_id=slot.line_id,
                    is_edited=piece != slot.starter or indent_level > 0,
                    is_flagged=slot.line_id == flagged_id,
                    is_focused=self.walkthrough.is_showing and self.walkthrough.focus_id == slot.line_id,
                    prefix=slot.prefix,
                    piece=piece,
                    suffix=slot.suffix,
                    indent_level=indent_level,
                    can_indent=slot.max_indent > 0,
                )
            )
        return lines + self._read_only_lines(self.engine.closing_lines, FIRST_LINE_NO + len(lines))

    @staticmethod
    def _read_only_lines(codes: tuple[str, ...], first_line_no: int) -> list[TypedLine]:
        return [TypedLine(line_no=line_no, code=code, prefix=code) for line_no, code in enumerate(codes, first_line_no)]

    def traceback_lines(self) -> tuple[str, ...]:
        """Python's own error text, for the challenges about reading it; the others show a friendly sentence."""
        return ()

    def line_options(self, line_id: str, language: str | None = DEFAULT_LANGUAGE) -> list[LineOption]:
        """The blocks of a line; none while typing, so the picker never opens over a text field."""
        slot = next((slot for slot in self.engine.slots if slot.line_id == line_id), None)
        if self.is_typing or slot is None:
            return []
        blank_label = resolve_localized(BLANK_LINE_LABEL, language)
        indent = INDENT * self.indent_levels[line_id]
        return [
            LineOption(
                token=token,
                code=slot.code(indent + self.engine.block_code(token, self.player_name)),
                label=None if slot.code(self.engine.block_code(token, self.player_name)).strip() else blank_label,
                is_current=self.block_tokens[line_id] == token,
                is_original=slot.starter_block == token,
            )
            for token in slot.blocks
        ]

    def _apply_option(self, line_id: str, token: str) -> None:
        self.block_tokens[line_id] = token
