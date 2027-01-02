"""`UniqueIdsSession`: ViewModel of challenge 2.3 B in the `laptop_typed_challenge` screen."""

from engines.challenges.unique_ids.content import FILE_LABEL_UNIQUE_IDS
from engines.challenges.unique_ids.engine import UniqueIdsEngine
from engines.challenges.unique_ids.rules import ERR_OTHER_IDS, ERR_PYTHON, ERR_REPEATED
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import UNIQUE_IDS_CASE_LABELS


class UniqueIdsSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (
        ERR_REPEATED,
        ERR_OTHER_IDS,
        ERR_PYTHON,
    )
    case_labels = UNIQUE_IDS_CASE_LABELS

    def __init__(self, engine: UniqueIdsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or UniqueIdsEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_UNIQUE_IDS
