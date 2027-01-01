"""`SortPointsSession`: ViewModel of challenge 2.2 A in the `laptop_typed_challenge` screen."""

from engines.challenges.sort_points.content import FILE_LABEL_SORT_POINTS
from engines.challenges.sort_points.engine import SortPointsEngine
from engines.challenges.sort_points.rules import ERR_ASCENDING, ERR_OTHER_LIST, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import SORT_POINTS_CASE_LABELS


class SortPointsSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (
        ERR_ASCENDING,
        ERR_OTHER_LIST,
        ERR_PYTHON,
    )
    case_labels = SORT_POINTS_CASE_LABELS

    def __init__(self, engine: SortPointsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or SortPointsEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_SORT_POINTS
