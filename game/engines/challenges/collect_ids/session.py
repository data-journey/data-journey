"""`CollectIdsSession`: ViewModel of challenge 2.3 A in the `laptop_typed_challenge` screen."""

from engines.challenges.collect_ids.content import FILE_LABEL_COLLECT_IDS
from engines.challenges.collect_ids.engine import CollectIdsEngine
from engines.challenges.collect_ids.rules import ERR_OTHER_LIST, ERR_PYTHON, ERR_WHOLE_CARDS
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import COLLECT_IDS_CASE_LABELS


class CollectIdsSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (
        ERR_WHOLE_CARDS,
        ERR_OTHER_LIST,
        ERR_PYTHON,
    )
    case_labels = COLLECT_IDS_CASE_LABELS

    def __init__(self, engine: CollectIdsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or CollectIdsEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_COLLECT_IDS
