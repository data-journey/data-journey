"""`CleanNameSession`: ViewModel of challenge 1.2 A in the `laptop_typed_challenge` screen."""

from engines.challenges.clean_name.content import FILE_LABEL_CLEAN_NAME
from engines.challenges.clean_name.engine import CleanNameEngine
from engines.challenges.clean_name.rules import ERR_LOOSE_METHOD, ERR_MISSING_CALL, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import CROOKED_CASE_LABELS


class CleanNameSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the accounts."""

    shake_error_codes = (ERR_PYTHON, ERR_MISSING_CALL, ERR_LOOSE_METHOD)
    case_labels = CROOKED_CASE_LABELS

    def __init__(self, engine: CleanNameEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or CleanNameEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_CLEAN_NAME
