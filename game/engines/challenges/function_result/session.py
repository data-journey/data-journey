"""`FunctionResultSession`: ViewModel of challenge 1.8 B in the `laptop_typed_challenge` screen."""

from engines.challenges.function_result.content import FILE_LABEL_FUNCTION_RESULT
from engines.challenges.function_result.engine import FunctionResultEngine
from engines.challenges.function_result.rules import ERR_PYTHON, ERR_STILL_TOTAL
from engines.challenges.shared.named_function_engine import NamedFunctionSession
from engines.screenplay.ui_labels import FUNCTION_RESULT_CASE_LABELS


class FunctionResultSession(NamedFunctionSession):
    """Only what is special here: the file name and the names of the servers."""

    shake_error_codes = (
        ERR_STILL_TOTAL,
        ERR_PYTHON,
    )
    case_labels = FUNCTION_RESULT_CASE_LABELS

    def __init__(self, engine: FunctionResultEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or FunctionResultEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_FUNCTION_RESULT
