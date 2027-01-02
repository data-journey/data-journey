"""`WhoCameBackSession`: ViewModel of challenge 2.6 B in the `laptop_typed_challenge` screen."""

from engines.challenges.who_came_back.content import FILE_LABEL_WHO_CAME_BACK
from engines.challenges.who_came_back.engine import WhoCameBackEngine
from engines.challenges.who_came_back.rules import ERR_PYTHON, ERR_QUOTED, ERR_STILL_TEXT, ERR_WRONG_LABEL
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import WHO_CAME_BACK_CASE_LABELS


class WhoCameBackSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_STILL_TEXT, ERR_QUOTED, ERR_WRONG_LABEL, ERR_PYTHON)
    case_labels = WHO_CAME_BACK_CASE_LABELS

    def __init__(self, engine: WhoCameBackEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or WhoCameBackEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_WHO_CAME_BACK
