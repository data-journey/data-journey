"""Brakes of a run: how long it may take and how big its values may grow.

The step counter gives the same answer on every computer; the clock is only a safety net,
for code whose single steps are slow.
"""

import time
from collections.abc import Iterable
from typing import Any

from engines.python_runner.errors import CodeStopped, ErrorKind

MAX_STEPS = 50_000
MAX_SECONDS = 1.0
MAX_WEIGHT = 20_000
MAX_INT_BITS = 4_096
MAX_OUTPUT_CHARS = 10_000

DICT_VIEWS = (type({}.keys()), type({}.values()), type({}.items()))
SEQUENCES = (list, set, tuple, *DICT_VIEWS)


class StepCounter:
    """Counts loop turns and function calls of one run."""

    def __init__(self) -> None:
        self.steps = 0
        self.deadline = time.monotonic() + MAX_SECONDS

    def tick(self) -> None:
        """Called by the instrumented code at the start of every loop turn and function."""
        self.steps += 1
        if self.steps > MAX_STEPS:
            raise CodeStopped(ErrorKind.ENDLESS)
        if time.monotonic() > self.deadline:
            raise CodeStopped(ErrorKind.SLOW)


def _parts(value: Any) -> Iterable[Any]:
    """The values written out together with `value`: what it holds inside."""
    if isinstance(value, dict):
        return (*value.keys(), *value.values())
    if isinstance(value, SEQUENCES):
        return value
    return value.args if isinstance(value, Exception) else ()


def ensure_size(value: Any) -> Any:
    """Return `value`, or stop the run if it is too big once fully written out.

    A list that holds the same list twice weighs double: that is what `print` and `==` would walk.
    """
    if isinstance(value, int):
        if value.bit_length() > MAX_INT_BITS:
            raise CodeStopped(ErrorKind.TOO_BIG)
        return value
    weight, pending = 0, [value]
    while pending:
        current = pending.pop()
        weight += 1
        if isinstance(current, str):
            weight += len(current)
        else:
            pending.extend(_parts(current))
        if weight + len(pending) > MAX_WEIGHT:
            raise CodeStopped(ErrorKind.TOO_BIG)
    return value
