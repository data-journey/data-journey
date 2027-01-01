"""`PlayerMouldSession`: ViewModel of challenge 2.7 A in the `laptop_typed_challenge` screen."""

from engines.challenges.player_mould.content import FILE_LABEL_PLAYER_MOULD
from engines.challenges.player_mould.engine import PlayerMouldEngine
from engines.challenges.player_mould.rules import ERR_NOT_KEPT, ERR_PYTHON, ERR_SELF_LOST, ERR_SWAPPED
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import PLAYER_MOULD_CASE_LABELS


class PlayerMouldSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_SELF_LOST, ERR_NOT_KEPT, ERR_SWAPPED, ERR_PYTHON)
    case_labels = PLAYER_MOULD_CASE_LABELS

    def __init__(self, engine: PlayerMouldEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or PlayerMouldEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_PLAYER_MOULD
