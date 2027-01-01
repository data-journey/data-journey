"""`ReadHourSession`: ViewModel of challenge 2.5 B in the `laptop_typed_challenge` screen."""

from engines.challenges.read_hour.content import FILE_LABEL_READ_HOUR
from engines.challenges.read_hour.engine import ReadHourEngine
from engines.challenges.read_hour.rules import ERR_ASKED_THE_TEXT, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import READ_HOUR_CASE_LABELS


class ReadHourSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_ASKED_THE_TEXT, ERR_PYTHON)
    case_labels = READ_HOUR_CASE_LABELS

    def __init__(self, engine: ReadHourEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or ReadHourEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_READ_HOUR
