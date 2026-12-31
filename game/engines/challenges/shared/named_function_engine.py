"""Engine and Session of the challenges that show and run the function with the name the player chose."""

from dataclasses import replace

from engines.challenges.shared.named_function import NAME_MARK
from engines.core.fixed_cases import FileCase, FixedCasesEngine
from engines.core.typed_editor import TypedEditorSession
from engines.core.typed_engine import PieceSlot

DEFAULT_FUNCTION_NAME = "count_active_players"


class NamedFunctionEngine(FixedCasesEngine):
    """A challenge whose file has the player's function: every `NAME_MARK` turns into its name."""

    slot_templates: tuple[PieceSlot, ...]
    case_templates: tuple[FileCase, ...]
    closing_templates: tuple[str, ...]
    block_templates: dict[str, str]

    def __init__(self, function_name: str = DEFAULT_FUNCTION_NAME) -> None:
        self.function_name = function_name
        self.slots = self.slot_templates
        self.cases = tuple(replace(case, given_lines=self._named(case.given_lines)) for case in self.case_templates)
        self.given_lines = self.cases[0].given_lines
        self.closing_lines = self._named(self.closing_templates)
        codes = self._named(tuple(self.block_templates.values()))
        self.block_codes = dict(zip(self.block_templates, codes, strict=True))

    def _named(self, lines: tuple[str, ...]) -> tuple[str, ...]:
        return tuple(line.replace(NAME_MARK, self.function_name) for line in lines)


class NamedFunctionSession(TypedEditorSession):
    """ViewModel of those challenges. The name lives in the engine and survives a load."""

    engine: NamedFunctionEngine

    def set_function_name(self, function_name: str) -> None:
        """The name chosen in the story; empty (the scene was never played) keeps the default one."""
        if function_name and function_name != self.engine.function_name:
            super().rebind_engine(type(self.engine)(function_name))

    def rebind_engine(self, engine: NamedFunctionEngine) -> None:
        """The registry only knows the default name: keep the one of this save."""
        super().rebind_engine(type(engine)(self.engine.function_name))
