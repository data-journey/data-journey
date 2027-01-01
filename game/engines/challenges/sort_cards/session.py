"""`SortCardsSession`: ViewModel of challenge 2.2 B in the `laptop_typed_challenge` screen."""

from engines.challenges.sort_cards.content import FILE_LABEL_SORT_CARDS
from engines.challenges.sort_cards.engine import SortCardsEngine
from engines.challenges.sort_cards.rules import ERR_PYTHON, ERR_TIE_BROKEN, ERR_WHOLE_CARD
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import SORT_CARDS_CASE_LABELS


class SortCardsSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (
        ERR_WHOLE_CARD,
        ERR_TIE_BROKEN,
        ERR_PYTHON,
    )
    case_labels = SORT_CARDS_CASE_LABELS

    def __init__(self, engine: SortCardsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or SortCardsEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_SORT_CARDS
