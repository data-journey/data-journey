"""`TotalGemsSession`: ViewModel of challenge 1.3 A in the `laptop_typed_challenge` screen."""

from engines.challenges.total_gems.content import FILE_LABEL_TOTAL_GEMS
from engines.challenges.total_gems.engine import TotalGemsEngine
from engines.challenges.total_gems.rules import ERR_NOT_A_NUMBER, ERR_PYTHON
from engines.core.contracts import MentorPose
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import SALES_CASE_LABELS


class TotalGemsSession(TypedEditorSession):
    """Only what is special here: the file name, the names of the days and Lia giving every hint."""

    shake_error_codes = (ERR_PYTHON, ERR_NOT_A_NUMBER)
    case_labels = SALES_CASE_LABELS

    def __init__(self, engine: TotalGemsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or TotalGemsEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_TOTAL_GEMS

    def hint_mentor(self, tier: int) -> MentorPose:
        """They are whispering under the table: Yara is above it."""
        return MENTOR_LIA, EXPR_EXPLAINING
