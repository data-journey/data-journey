"""`PlayerStatusSession`: ViewModel of challenge 1.4 A in the `laptop_typed_challenge` screen."""

from engines.challenges.player_status.content import FILE_LABEL_PLAYER_STATUS
from engines.challenges.player_status.engine import PlayerStatusEngine
from engines.challenges.player_status.rules import ERR_ELSE_WITH_QUESTION, ERR_NO_COLON, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import STATUS_CASE_LABELS


class PlayerStatusSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the accounts."""

    shake_error_codes = (ERR_PYTHON, ERR_NO_COLON, ERR_ELSE_WITH_QUESTION)
    case_labels = STATUS_CASE_LABELS

    def __init__(self, engine: PlayerStatusEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or PlayerStatusEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_PLAYER_STATUS
