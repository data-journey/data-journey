"""`ActivePlayerSession`: ViewModel of challenge 1.4 B in the `laptop_typed_challenge` screen."""

from engines.challenges.active_player.content import FILE_LABEL_ACTIVE_PLAYER
from engines.challenges.active_player.engine import ActivePlayerEngine
from engines.challenges.active_player.rules import ERR_PYTHON, ERR_SYMBOL
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import ACTIVE_CASE_LABELS


class ActivePlayerSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the accounts."""

    shake_error_codes = (ERR_PYTHON, ERR_SYMBOL)
    case_labels = ACTIVE_CASE_LABELS

    def __init__(self, engine: ActivePlayerEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or ActivePlayerEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_ACTIVE_PLAYER
