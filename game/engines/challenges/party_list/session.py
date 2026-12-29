"""`PartyListSession`: ViewModel of challenge 1.6 B in the `laptop_typed_challenge` screen."""

from engines.challenges.party_list.content import FILE_LABEL_PARTY_LIST
from engines.challenges.party_list.engine import PartyListEngine
from engines.challenges.party_list.rules import ERR_ASSIGNED_APPEND, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import PARTY_LIST_CASE_LABELS


class PartyListSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the lists."""

    shake_error_codes = (ERR_ASSIGNED_APPEND, ERR_PYTHON)
    case_labels = PARTY_LIST_CASE_LABELS

    def __init__(self, engine: PartyListEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or PartyListEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_PARTY_LIST
