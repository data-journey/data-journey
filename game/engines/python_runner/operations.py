"""Operators and built-ins the player's code really calls, each one unable to freeze the game."""

import builtins
import operator
from collections.abc import Callable
from typing import Any

from engines.python_runner.errors import RAISED_MARK, CodeStopped, ErrorKind, raised_message
from engines.python_runner.limits import MAX_INT_BITS, MAX_OUTPUT_CHARS, MAX_WEIGHT, ensure_size

ADD, MULTIPLY, POWER, MODULO = "+", "*", "**", "%"
MAX_ROUND_DIGITS = 20

# The errors the player may name in an `except`. Never `BaseException`: it would catch our brakes.
CATCHABLE_ERRORS = (Exception, IndexError, KeyError, NameError, TypeError, ValueError, ZeroDivisionError)

OPERATORS: dict[str, Callable[[Any, Any], Any]] = {
    ADD: operator.add,
    "-": operator.sub,
    MULTIPLY: operator.mul,
    "/": operator.truediv,
    "//": operator.floordiv,
    MODULO: operator.mod,
    POWER: operator.pow,
}


def _check_multiply(left: Any, right: Any) -> None:
    if isinstance(left, int) and isinstance(right, int):
        return
    for sequence, times in ((left, right), (right, left)):
        is_repetition = isinstance(sequence, (str, list, tuple)) and isinstance(times, int)
        if is_repetition and len(sequence) * times > MAX_WEIGHT:
            raise CodeStopped(ErrorKind.TOO_BIG)


def _check_power(base: Any, exponent: Any) -> None:
    both_int = isinstance(base, int) and isinstance(exponent, int)
    if both_int and base.bit_length() * exponent > MAX_INT_BITS:
        raise CodeStopped(ErrorKind.TOO_BIG)


def _check_modulo(left: Any, _right: Any) -> None:
    """`"%99999999d" % 1` builds a giant text; the course teaches f-strings instead."""
    if isinstance(left, str):
        raise CodeStopped(ErrorKind.NOT_YET, MODULO)


CHECKS_BEFORE: dict[str, Callable[[Any, Any], None]] = {
    MULTIPLY: _check_multiply,
    POWER: _check_power,
    MODULO: _check_modulo,
}


def calculate(symbol: str, left: Any, right: Any) -> Any:
    """`left <symbol> right`, refusing results too big before Python builds them."""
    if symbol in CHECKS_BEFORE:
        CHECKS_BEFORE[symbol](left, right)
    return ensure_size(OPERATORS[symbol](left, right))


def calculate_in_place(symbol: str, left: Any, right: Any) -> Any:
    """`left <symbol>= right`: a list keeps being the same list, as in Python."""
    if symbol == ADD and isinstance(left, list):
        operator.iadd(left, right)
        # Only the length: walking the whole list every turn would make a correct loop slow.
        if len(left) > MAX_WEIGHT:
            raise CodeStopped(ErrorKind.TOO_BIG)
        return left
    return calculate(symbol, left, right)


def limited_range(*args: Any) -> range:
    numbers = range(*args)
    # `bool` first: `len` of a range beyond the C limit raises OverflowError, which is also "too big".
    if numbers and len(numbers) > MAX_WEIGHT:
        raise CodeStopped(ErrorKind.TOO_BIG)
    return numbers


def limited_round(number: Any, ndigits: int | None = None) -> Any:
    if isinstance(ndigits, int) and abs(ndigits) > MAX_ROUND_DIGITS:
        raise CodeStopped(ErrorKind.TOO_BIG)
    return round(number, ndigits)


def mark_raised(error: Any) -> Any:
    """What follows `raise`: an error ready to be told apart from Python's own ones."""
    if isinstance(error, type) and issubclass(error, Exception):
        error = error()
    if isinstance(error, Exception):
        # Measured and written down now: later the player could make it grow without limit.
        setattr(error, RAISED_MARK, raised_message(ensure_size(error)))
    return error


def class_builder() -> Callable[..., type]:
    """What `class` calls: the mother must be a class made in this same run.

    A daughter of `int` or `dict` could answer our brakes with a lie about its own size.
    """
    made: set[type] = set()

    def build(body: Callable[..., Any], name: str, *mothers: Any) -> type:
        if any(mother not in made for mother in mothers):
            raise CodeStopped(ErrorKind.NOT_YET, name)
        created = builtins.__build_class__(body, name, *mothers)
        made.add(created)
        return created

    return build


def type_of(value: Any) -> type:
    """`type(value)`, without the ways to create classes: 3 arguments, or `type` of a type."""
    if isinstance(value, type):
        raise CodeStopped(ErrorKind.NOT_YET, "type")
    return type(value)


class Printer:
    """The `print` of one run: keeps the text instead of writing to a console."""

    def __init__(self) -> None:
        self.text = ""

    def print(self, *values: Any, sep: str = " ", end: str = "\n") -> None:
        self.text += sep.join(str(value) for value in values) + end
        if len(self.text) > MAX_OUTPUT_CHARS:
            raise CodeStopped(ErrorKind.TOO_BIG)

    def lines(self) -> tuple[str, ...]:
        return tuple(self.text.removesuffix("\n").split("\n")) if self.text else ()


def build_builtins(printer: Printer) -> dict[str, Any]:
    """Every built-in name the player can use; anything else is a NameError."""
    plain = (abs, bool, dict, enumerate, float, int, len, list, max, min, set, sorted, str, sum)
    names = {item.__name__: item for item in (*plain, *CATCHABLE_ERRORS)}
    names |= {"super": super, "__build_class__": class_builder()}
    return names | {"print": printer.print, "range": limited_range, "round": limited_round, "type": type_of}
