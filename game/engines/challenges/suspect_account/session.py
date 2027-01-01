"""`SuspectAccountSession`: ViewModel of challenge 2.8 A in the `laptop_typed_challenge` screen."""

from engines.challenges.suspect_account.content import FILE_LABEL_SUSPECT_ACCOUNT
from engines.challenges.suspect_account.engine import SuspectAccountEngine
from engines.challenges.suspect_account.rules import ERR_NO_PARENTHESES, ERR_PYTHON, ERR_WRONG_NAME
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import SUSPECT_ACCOUNT_CASE_LABELS


class SuspectAccountSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_NO_PARENTHESES, ERR_WRONG_NAME, ERR_PYTHON)
    case_labels = SUSPECT_ACCOUNT_CASE_LABELS

    def __init__(self, engine: SuspectAccountEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or SuspectAccountEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_SUSPECT_ACCOUNT
