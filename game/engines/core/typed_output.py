"""What the terminal shows for each test of a typed challenge: "Esperado", "Saiu" and the Python error."""

from collections.abc import Iterable

from engines.core.contracts import STATUS_FAIL
from engines.core.typed_engine import OutputRow, python_error, show_spaces
from engines.python_runner.errors import ErrorKind, RunError

# A row of the terminal is one line high: a second line would cover the next row.
LINE_BREAK_MARK = " ⏎ "

TRACEBACK_HEADER = "Traceback (most recent call last):"
TRACEBACK_PLACE = '  File "{file}", line {line_no}, in <module>'
TRACEBACK_NAME_ERROR = "NameError: name '{name}' is not defined"


def shown_expected(row: OutputRow, is_stale: bool) -> str:
    """Only a failed row marks its spaces, so the two texts can be compared. Always one line, like the output."""
    shown = show_spaces(row.expected) if row.status == STATUS_FAIL and not is_stale else row.expected
    return shown.replace("\n", LINE_BREAK_MARK)


def shown_actual(row: OutputRow, is_stale: bool) -> str | None:
    """What came out; None without a result, after a Python error or when the code changed."""
    if is_stale or not row.actual:
        return None
    shown = show_spaces(row.actual) if row.status == STATUS_FAIL else row.actual
    return shown.replace("\n", LINE_BREAK_MARK)


def first_error(rows: Iterable[OutputRow], is_stale: bool) -> RunError | None:
    """The Python error to explain below the table; None when the code changed since the test."""
    return None if is_stale else python_error(rows)


def name_error_traceback(error: RunError | None, code_lines: list[str], file_label: str) -> tuple[str, ...]:
    """The four lines Python prints for an unknown name; empty for any other error, or without a line to blame.

    Always in English, as in real Python. `code_lines` is the whole file, from line 1.
    """
    if error is None or error.kind is not ErrorKind.NAME or error.line_no is None:
        return ()
    return (
        TRACEBACK_HEADER,
        TRACEBACK_PLACE.format(file=file_label, line_no=error.line_no),
        "    " + code_lines[error.line_no - 1],
        TRACEBACK_NAME_ERROR.format(name=error.detail),
    )
