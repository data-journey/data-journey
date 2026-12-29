"""`ChampionSession`: ViewModel of challenge 1.5 A in the `laptop_typed_challenge` screen."""

from engines.challenges.champion.content import FILE_LABEL_CHAMPION
from engines.challenges.champion.engine import ChampionEngine
from engines.challenges.champion.rules import ERR_PARENTHESES, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import CHAMPION_CASE_LABELS


class ChampionSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the lists."""

    shake_error_codes = (ERR_PARENTHESES, ERR_PYTHON)
    case_labels = CHAMPION_CASE_LABELS

    def __init__(self, engine: ChampionEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or ChampionEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_CHAMPION
