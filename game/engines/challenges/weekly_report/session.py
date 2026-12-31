"""`WeeklyReportSession`: ViewModel of challenge 1.9 B in the `laptop_typed_challenge` screen."""

from engines.challenges.weekly_report.content import FILE_LABEL_WEEKLY_REPORT
from engines.challenges.weekly_report.engine import WeeklyReportEngine
from engines.challenges.weekly_report.rules import ERR_PYTHON, ERR_WRONG_INDENT
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import WEEKLY_REPORT_CASE_LABELS


class WeeklyReportSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the servers."""

    shake_error_codes = (
        ERR_WRONG_INDENT,
        ERR_PYTHON,
    )
    case_labels = WEEKLY_REPORT_CASE_LABELS

    def __init__(self, engine: WeeklyReportEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or WeeklyReportEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_WEEKLY_REPORT
