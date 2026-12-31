"""`FirstAssertSession`: ViewModel of challenge 1.9 A in the `laptop_typed_challenge` screen."""

from engines.challenges.first_assert.content import FILE_LABEL_FIRST_ASSERT
from engines.challenges.first_assert.engine import FirstAssertEngine
from engines.challenges.first_assert.rules import ERR_PYTHON, ERR_TOO_LOOSE
from engines.challenges.shared.named_function_engine import NamedFunctionSession
from engines.screenplay.ui_labels import FIRST_ASSERT_CASE_LABELS


class FirstAssertSession(NamedFunctionSession):
    """Only what is special here: the file name and the names of the functions under test."""

    shake_error_codes = (
        ERR_TOO_LOOSE,
        ERR_PYTHON,
    )
    case_labels = FIRST_ASSERT_CASE_LABELS

    def __init__(self, engine: FirstAssertEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or FirstAssertEngine(), is_replay=is_replay)
        self.file_label = FILE_LABEL_FIRST_ASSERT
