"""`GoalCheckSession`: ViewModel of challenge 1.3 B in the `laptop_typed_challenge` screen."""

from engines.challenges.goal_check.content import FILE_LABEL_GOAL_CHECK
from engines.challenges.goal_check.engine import GoalCheckEngine
from engines.challenges.goal_check.rules import ERR_PYTHON, ERR_SWAPPED_SYMBOL
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import GOAL_CASE_LABELS


class GoalCheckSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the days."""

    shake_error_codes = (ERR_PYTHON, ERR_SWAPPED_SYMBOL)
    case_labels = GOAL_CASE_LABELS

    def __init__(self, engine: GoalCheckEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or GoalCheckEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_GOAL_CHECK
