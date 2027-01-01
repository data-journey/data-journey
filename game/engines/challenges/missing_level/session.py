"""`MissingLevelSession`: ViewModel of challenge 2.1 B in the `laptop_typed_challenge` screen."""

from engines.challenges.missing_level.content import FILE_LABEL_MISSING_LEVEL
from engines.challenges.missing_level.engine import MissingLevelEngine
from engines.challenges.missing_level.rules import ERR_BRACKET, ERR_LOST_LEVEL, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import MISSING_LEVEL_CASE_LABELS


class MissingLevelSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (
        ERR_BRACKET,
        ERR_LOST_LEVEL,
        ERR_PYTHON,
    )
    case_labels = MISSING_LEVEL_CASE_LABELS

    def __init__(self, engine: MissingLevelEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or MissingLevelEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_MISSING_LEVEL
