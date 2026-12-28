"""`GreetingLabelSession`: ViewModel of challenge 1.1 A in the `laptop_typed_challenge` screen."""

from engines.challenges.greeting_label.content import FILE_LABEL_GREETING
from engines.challenges.greeting_label.engine import GreetingLabelEngine
from engines.challenges.greeting_label.rules import ERR_PYTHON
from engines.core.contracts import MentorPose
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import GREETING_CASE_LABELS


class GreetingLabelSession(TypedEditorSession):
    """Only what is special here: the file name, and Lia giving every hint."""

    shake_error_codes = (ERR_PYTHON,)
    case_labels = GREETING_CASE_LABELS

    def __init__(self, engine: GreetingLabelEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or GreetingLabelEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_GREETING

    def hint_mentor(self, tier: int) -> MentorPose:
        """Yara has not arrived yet in this scene."""
        return MENTOR_LIA, EXPR_EXPLAINING
