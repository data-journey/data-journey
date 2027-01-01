"""`CallMotherSession`: ViewModel of challenge 2.8 B in the `laptop_typed_challenge` screen."""

from engines.challenges.call_mother.content import FILE_LABEL_CALL_MOTHER
from engines.challenges.call_mother.engine import CallMotherEngine
from engines.challenges.call_mother.rules import ERR_COPIED, ERR_PYTHON, ERR_WRONG_DATA
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import CALL_MOTHER_CASE_LABELS


class CallMotherSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_COPIED, ERR_WRONG_DATA, ERR_PYTHON)
    case_labels = CALL_MOTHER_CASE_LABELS

    def __init__(self, engine: CallMotherEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or CallMotherEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_CALL_MOTHER
