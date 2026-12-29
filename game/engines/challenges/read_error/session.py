"""`ReadErrorSession`: ViewModel of challenge 1.2 B in the `laptop_typed_challenge` screen."""

from engines.challenges.read_error.content import FILE_LABEL_READ_ERROR
from engines.challenges.read_error.engine import ReadErrorEngine
from engines.challenges.read_error.rules import ERR_NEW_NAME, ERR_PYTHON
from engines.core.contracts import MentorPose
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.core.typed_editor import TypedEditorSession
from engines.core.typed_output import first_error, name_error_traceback
from engines.screenplay.ui_labels import CROOKED_CASE_LABELS


class ReadErrorSession(TypedEditorSession):
    """The only challenge that shows Python's own error, and Lia gives every hint: Yara is at her desk."""

    shake_error_codes = (ERR_PYTHON, ERR_NEW_NAME)
    case_labels = CROOKED_CASE_LABELS

    def __init__(self, engine: ReadErrorEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or ReadErrorEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_READ_ERROR

    def hint_mentor(self, tier: int) -> MentorPose:
        return MENTOR_LIA, EXPR_EXPLAINING

    def traceback_lines(self) -> tuple[str, ...]:
        error = first_error(self.results.rows(), self.has_untested_edits)
        return name_error_traceback(error, [line.code for line in self.code_lines()], self.file_label)
