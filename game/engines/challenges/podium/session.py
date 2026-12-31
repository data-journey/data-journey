"""`PodiumSession`: ViewModel of challenge 1.5 B in the `laptop_typed_challenge` screen."""

from engines.challenges.podium.content import FILE_LABEL_PODIUM
from engines.challenges.podium.engine import PodiumEngine
from engines.challenges.podium.rules import ERR_PARENTHESES, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import PODIUM_CASE_LABELS


class PodiumSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the lists."""

    shake_error_codes = (ERR_PARENTHESES, ERR_PYTHON)
    case_labels = PODIUM_CASE_LABELS

    def __init__(self, engine: PodiumEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or PodiumEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_PODIUM
