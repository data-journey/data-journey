"""`ReadCsvSession`: ViewModel of challenge 2.6 A in the `laptop_typed_challenge` screen."""

from engines.challenges.read_csv.content import FILE_LABEL_READ_CSV
from engines.challenges.read_csv.engine import ReadCsvEngine
from engines.challenges.read_csv.rules import ERR_CUT, ERR_NO_CSV, ERR_PYTHON, ERR_READ_THE_NAME
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import READ_CSV_CASE_LABELS


class ReadCsvSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_CUT, ERR_READ_THE_NAME, ERR_NO_CSV, ERR_PYTHON)
    case_labels = READ_CSV_CASE_LABELS

    def __init__(self, engine: ReadCsvEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or ReadCsvEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_READ_CSV
