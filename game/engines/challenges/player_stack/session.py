"""`PlayerStackSession`: ViewModel of challenge 1.7 B in the `laptop_typed_challenge` screen."""

from engines.challenges.player_stack.content import FILE_LABEL_PLAYER_STACK
from engines.challenges.player_stack.engine import PlayerStackEngine
from engines.challenges.player_stack.rules import ERR_PYTHON, ERR_WHOLE_STACK
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import PLAYER_STACK_CASE_LABELS


class PlayerStackSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the stacks."""

    shake_error_codes = (ERR_WHOLE_STACK, ERR_PYTHON)
    case_labels = PLAYER_STACK_CASE_LABELS

    def __init__(self, engine: PlayerStackEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or PlayerStackEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_PLAYER_STACK
