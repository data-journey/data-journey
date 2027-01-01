"""`PlayerAnswersSession`: ViewModel of challenge 2.7 B in the `laptop_typed_challenge` screen."""

from engines.challenges.player_answers.content import FILE_LABEL_PLAYER_ANSWERS
from engines.challenges.player_answers.engine import PlayerAnswersEngine
from engines.challenges.player_answers.rules import ERR_ASKED_THE_MOULD, ERR_NO_SELF, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import PLAYER_ANSWERS_CASE_LABELS


class PlayerAnswersSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (ERR_NO_SELF, ERR_ASKED_THE_MOULD, ERR_PYTHON)
    case_labels = PLAYER_ANSWERS_CASE_LABELS

    def __init__(self, engine: PlayerAnswersEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or PlayerAnswersEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_PLAYER_ANSWERS
