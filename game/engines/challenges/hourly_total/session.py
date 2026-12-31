"""`HourlyTotalSession`: ViewModel of challenge 1.6 A in the `laptop_typed_challenge` screen."""

from engines.challenges.hourly_total.content import FILE_LABEL_HOURLY_TOTAL
from engines.challenges.hourly_total.engine import HourlyTotalEngine
from engines.challenges.hourly_total.rules import ERR_COMPARED, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import HOURLY_TOTAL_CASE_LABELS


class HourlyTotalSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the lists."""

    shake_error_codes = (ERR_COMPARED, ERR_PYTHON)
    case_labels = HOURLY_TOTAL_CASE_LABELS

    def __init__(self, engine: HourlyTotalEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or HourlyTotalEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_HOURLY_TOTAL
