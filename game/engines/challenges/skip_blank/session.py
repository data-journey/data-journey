"""`SkipBlankSession`: ViewModel of challenge 2.1 A in the `laptop_typed_challenge` screen."""

from engines.challenges.skip_blank.content import FILE_LABEL_SKIP_BLANK
from engines.challenges.skip_blank.engine import SkipBlankEngine
from engines.challenges.skip_blank.rules import ERR_CATCHES_ALL, ERR_OTHER_ERROR, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import SKIP_BLANK_CASE_LABELS


class SkipBlankSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (
        ERR_OTHER_ERROR,
        ERR_CATCHES_ALL,
        ERR_PYTHON,
    )
    case_labels = SKIP_BLANK_CASE_LABELS

    def __init__(self, engine: SkipBlankEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or SkipBlankEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_SKIP_BLANK
