"""`run_code`: runs what the player typed and always comes back with an answer."""

import ast
import warnings
from dataclasses import dataclass, field
from types import CodeType
from typing import Any

from engines.python_runner.errors import PLAYER_FILE, ErrorKind, RunError, runtime_error, syntax_error
from engines.python_runner.instrument import (
    NAME_ANY_ERROR,
    NAME_CALCULATE,
    NAME_CALCULATE_IN_PLACE,
    NAME_SIZE,
    NAME_TICK,
    Instrumenter,
)
from engines.python_runner.limits import StepCounter, ensure_size
from engines.python_runner.operations import Printer, build_builtins, calculate, calculate_in_place
from engines.python_runner.syntax_rules import find_forbidden

MAX_SOURCE_CHARS = 4_000
SIMPLE_TYPES = (str, int, float, bool)


@dataclass(frozen=True)
class RunOutcome:
    """What a run printed, the simple variables it left and the error that stopped it (if any).

    Output printed before an error is kept, as in a real terminal. Only primitives, safe to save.
    """

    output: tuple[str, ...] = ()
    variables: dict[str, str | int | float | bool] = field(default_factory=dict)
    error: RunError | None = None


def run_code(source: str) -> RunOutcome:
    """Run `source` without disk, network or imports; never raises because of the player's code."""
    prepared = _prepare(source)
    if isinstance(prepared, RunError):
        return RunOutcome(error=prepared)
    printer = Printer()
    namespace = _build_namespace(printer)
    own_names = frozenset(namespace)
    error = _execute(prepared, namespace)
    variables = {
        name: value for name, value in namespace.items() if name not in own_names and type(value) in SIMPLE_TYPES
    }
    return RunOutcome(printer.lines(), variables, error)


def _prepare(source: str) -> CodeType | RunError:
    """Read, check and instrument the code."""
    if len(source) > MAX_SOURCE_CHARS:
        return RunError(ErrorKind.TOO_BIG)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)
            tree = ast.parse(source, PLAYER_FILE)
            forbidden = find_forbidden(tree, source)
            if forbidden is not None:
                return forbidden
            return compile(Instrumenter().visit(tree), PLAYER_FILE, "exec")
    except SyntaxError as error:
        return syntax_error(error)
    except (ValueError, RecursionError, MemoryError):
        # Null characters or absurdly nested brackets: Python gives up before pointing at a line.
        return RunError(ErrorKind.SYNTAX)


def _build_namespace(printer: Printer) -> dict[str, Any]:
    return {
        "__builtins__": build_builtins(printer),
        "__name__": "__main__",
        NAME_TICK: StepCounter().tick,
        NAME_SIZE: ensure_size,
        NAME_CALCULATE: calculate,
        NAME_CALCULATE_IN_PLACE: calculate_in_place,
        NAME_ANY_ERROR: Exception,
    }


def _execute(code: CodeType, namespace: dict[str, Any]) -> RunError | None:
    try:
        exec(code, namespace)
    except (KeyboardInterrupt, SystemExit):
        raise
    except BaseException as error:
        return runtime_error(error)
    return None
