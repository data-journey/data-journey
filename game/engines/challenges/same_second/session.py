"""`SameSecondSession`: ViewModel of challenge 2.9 B in the `laptop_typed_challenge` screen."""

from engines.challenges.same_second.content import FILE_LABEL_SAME_SECOND
from engines.challenges.same_second.engine import SameSecondEngine
from engines.challenges.same_second.rules import ERR_NO_RESERVE, ERR_PYTHON, ERR_STILL_TEXT
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import SAME_SECOND_CASE_LABELS


class SameSecondSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_STILL_TEXT, ERR_NO_RESERVE, ERR_PYTHON)
    case_labels = SAME_SECOND_CASE_LABELS

    def __init__(self, engine: SameSecondEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or SameSecondEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_SAME_SECOND
