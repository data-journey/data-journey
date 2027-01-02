"""`CountCountriesSession`: ViewModel of challenge 2.4 A in the `laptop_typed_challenge` screen."""

from engines.challenges.count_countries.content import FILE_LABEL_COUNT_COUNTRIES
from engines.challenges.count_countries.engine import CountCountriesEngine
from engines.challenges.count_countries.rules import ERR_NOT_A_NUMBER, ERR_ONE_TOO_MANY, ERR_PYTHON
from engines.core.typed_editor import TypedEditorSession
from engines.screenplay.ui_labels import COUNT_COUNTRIES_CASE_LABELS


class CountCountriesSession(TypedEditorSession):
    """Only what is special here: the file name and the names of the tests."""

    shake_error_codes = (
        ERR_NOT_A_NUMBER,
        ERR_ONE_TOO_MANY,
        ERR_PYTHON,
    )
    case_labels = COUNT_COUNTRIES_CASE_LABELS

    def __init__(self, engine: CountCountriesEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or CountCountriesEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_COUNT_COUNTRIES
