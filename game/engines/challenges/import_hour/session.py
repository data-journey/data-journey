"""`ImportHourSession`: ViewModel of challenge 2.5 A in the `laptop_typed_challenge` screen."""

from engines.challenges.import_hour.content import FILE_LABEL_IMPORT_HOUR
from engines.challenges.import_hour.engine import ImportHourEngine
from engines.challenges.import_hour.rules import ERR_BACKWARDS, ERR_COPIED, ERR_NOT_FOUND, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import IMPORT_HOUR_CASE_LABELS


class ImportHourSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_COPIED, ERR_BACKWARDS, ERR_NOT_FOUND, ERR_PYTHON)
    case_labels = IMPORT_HOUR_CASE_LABELS

    def __init__(self, engine: ImportHourEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or ImportHourEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_IMPORT_HOUR
