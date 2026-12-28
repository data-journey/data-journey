"""What the terminal shows for each test of a typed challenge: "Esperado", "Saiu" and the Python error."""

from collections.abc import Iterable

from engines.core.contracts import STATUS_FAIL
from engines.core.typed_engine import OutputRow, show_spaces
from engines.python_runner.errors import RunError


def shown_expected(row: OutputRow, is_stale: bool) -> str:
    """Only a failed row marks its spaces, so the two texts can be compared."""
    return show_spaces(row.expected) if row.status == STATUS_FAIL and not is_stale else row.expected


def shown_actual(row: OutputRow, is_stale: bool) -> str | None:
    """What came out; None without a result, after a Python error or when the code changed."""
    if is_stale or not row.actual:
        return None
    return show_spaces(row.actual) if row.status == STATUS_FAIL else row.actual


def first_error(rows: Iterable[OutputRow], is_stale: bool) -> RunError | None:
    """The Python error to explain below the table; None when the code changed since the test."""
    return None if is_stale else next((row.error for row in rows if row.error), None)
