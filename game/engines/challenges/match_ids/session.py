"""`MatchIdsSession`: ViewModel of challenge 2.4 B in the `laptop_typed_challenge` screen."""

from engines.challenges.match_ids.content import FILE_LABEL_MATCH_IDS
from engines.challenges.match_ids.engine import MatchIdsEngine
from engines.challenges.match_ids.rules import ERR_BACKWARDS, ERR_EVERYONE, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import MATCH_IDS_CASE_LABELS


class MatchIdsSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (
        ERR_EVERYONE,
        ERR_BACKWARDS,
        ERR_PYTHON,
    )
    case_labels = MATCH_IDS_CASE_LABELS

    def __init__(self, engine: MatchIdsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or MatchIdsEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_MATCH_IDS
