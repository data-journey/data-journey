"""`WelcomeMessageSession`: ViewModel of challenge 1.1 B in the `laptop_typed_challenge` screen."""

from engines.challenges.welcome_message.content import FILE_LABEL_WELCOME
from engines.challenges.welcome_message.engine import WelcomeMessageEngine
from engines.challenges.welcome_message.rules import ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import WELCOME_CASE_LABELS


class WelcomeMessageSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the accounts."""

    shake_error_codes = (ERR_PYTHON,)
    case_labels = WELCOME_CASE_LABELS

    def __init__(self, engine: WelcomeMessageEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or WelcomeMessageEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_WELCOME
