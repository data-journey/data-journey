"""`FirstFunctionSession`: ViewModel of challenge 1.8 A in the `laptop_typed_challenge` screen."""

from engines.challenges.first_function.content import FILE_LABEL_FIRST_FUNCTION
from engines.challenges.first_function.engine import FirstFunctionEngine
from engines.challenges.first_function.rules import ERR_NO_DEF_WORD, ERR_PYTHON
from engines.challenges.shared.named_function_engine import NamedFunctionSession
from engines.screenplay.ui_labels import FIRST_FUNCTION_CASE_LABELS


class FirstFunctionSession(NamedFunctionSession):
    """Only what is special here: the file name and the names of the servers."""

    shake_error_codes = (
        ERR_NO_DEF_WORD,
        ERR_PYTHON,
    )
    case_labels = FIRST_FUNCTION_CASE_LABELS

    def __init__(self, engine: FirstFunctionEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or FirstFunctionEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_FIRST_FUNCTION
