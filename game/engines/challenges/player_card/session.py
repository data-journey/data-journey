"""`PlayerCardSession`: ViewModel of challenge 1.7 A in the `laptop_typed_challenge` screen."""

from engines.challenges.player_card.content import FILE_LABEL_PLAYER_CARD
from engines.challenges.player_card.engine import PlayerCardEngine
from engines.challenges.player_card.rules import ERR_BY_POSITION, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import PLAYER_CARD_CASE_LABELS


class PlayerCardSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the cards."""

    shake_error_codes = (ERR_BY_POSITION, ERR_PYTHON)
    case_labels = PLAYER_CARD_CASE_LABELS

    def __init__(self, engine: PlayerCardEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or PlayerCardEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_PLAYER_CARD
