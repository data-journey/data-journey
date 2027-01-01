"""`StopReportSession`: ViewModel of challenge 2.9 A in the `laptop_typed_challenge` screen."""

from engines.challenges.stop_report.content import FILE_LABEL_STOP_REPORT
from engines.challenges.stop_report.engine import StopReportEngine
from engines.challenges.stop_report.rules import ERR_PYTHON, ERR_RAISED_TEXT, ERR_STILL_PUBLISHED
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import STOP_REPORT_CASE_LABELS


class StopReportSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_RAISED_TEXT, ERR_PYTHON, ERR_STILL_PUBLISHED)
    case_labels = STOP_REPORT_CASE_LABELS

    def __init__(self, engine: StopReportEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or StopReportEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_STOP_REPORT
