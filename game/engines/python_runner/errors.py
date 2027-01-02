"""What can go wrong in the player's code, as data the screens can translate.

The sentences live in `engines.screenplay.python_errors`; here an error is only its kind, line and detail.
"""

import re
from dataclasses import dataclass
from enum import StrEnum

PLAYER_FILE = "<player>"
MAX_DETAIL_LENGTH = 30
MAX_MESSAGE_LENGTH = 60
RAISED_MARK = "raised_by_player"
# What Python says when the parentheses hand over too much or too little
WRONG_ARGUMENTS = re.compile(r"takes .*arguments?|missing \d+ required|unexpected keyword argument")
ELLIPSIS = "…"


class ErrorKind(StrEnum):
    """One friendly sentence per kind. The values go into saves: never rename them."""

    SYNTAX = "syntax"
    SYNTAX_QUOTE = "syntax_quote"
    SYNTAX_BRACKET = "syntax_bracket"
    SYNTAX_COLON = "syntax_colon"
    SYNTAX_INDENT = "syntax_indent"
    NAME = "name"
    LOCAL_NAME = "local_name"
    TYPE = "type"
    VALUE = "value"
    INDEX = "index"
    KEY = "key"
    ATTRIBUTE = "attribute"
    IMPORT_NAME = "import_name"
    ZERO_DIVISION = "zero_division"
    ASSERTION = "assertion"
    RAISED = "raised"
    ARGUMENTS = "arguments"
    NOT_YET = "not_yet"
    NOT_ALLOWED = "not_allowed"
    ENDLESS = "endless"
    SLOW = "slow"
    TOO_BIG = "too_big"
    OTHER = "other"


@dataclass(frozen=True)
class RunError:
    """The error that stopped a run; `line_no` is None when no line can be blamed."""

    kind: ErrorKind
    line_no: int | None = None
    detail: str = ""


class CodeStopped(BaseException):
    """Raised by our own guards. A `BaseException`, so the player's `except Exception` cannot swallow it."""

    def __init__(self, kind: ErrorKind, detail: str = "") -> None:
        super().__init__(kind.value)
        self.kind = kind
        self.detail = detail


# First match wins: subclasses come before their parents.
EXCEPTION_KINDS: tuple[tuple[type[BaseException], ErrorKind], ...] = (
    (UnboundLocalError, ErrorKind.LOCAL_NAME),
    (NameError, ErrorKind.NAME),
    (IndexError, ErrorKind.INDEX),
    (KeyError, ErrorKind.KEY),
    (AttributeError, ErrorKind.ATTRIBUTE),
    (ImportError, ErrorKind.IMPORT_NAME),
    (ZeroDivisionError, ErrorKind.ZERO_DIVISION),
    (TypeError, ErrorKind.TYPE),
    (ValueError, ErrorKind.VALUE),
    (AssertionError, ErrorKind.ASSERTION),
    (RecursionError, ErrorKind.ENDLESS),
    (OverflowError, ErrorKind.TOO_BIG),
    (MemoryError, ErrorKind.TOO_BIG),
)

# Pieces of CPython 3.12 messages, the version embedded in Ren'Py 8.6.
SYNTAX_MESSAGE_KINDS: tuple[tuple[str, ErrorKind], ...] = (
    ("unterminated", ErrorKind.SYNTAX_QUOTE),
    ("was never closed", ErrorKind.SYNTAX_BRACKET),
    ("unmatched", ErrorKind.SYNTAX_BRACKET),
    ("does not match", ErrorKind.SYNTAX_BRACKET),
    ("expected ':'", ErrorKind.SYNTAX_COLON),
)


def shorten(text: str, limit: int = MAX_DETAIL_LENGTH) -> str:
    """First line of `text`, cut to fit inside an error sentence."""
    first_line = text.strip().partition("\n")[0]
    if len(first_line) <= limit:
        return first_line
    return first_line[: limit - 1] + ELLIPSIS


def syntax_error(error: SyntaxError) -> RunError:
    """Classify code that Python could not even read."""
    if isinstance(error, IndentationError):
        return RunError(ErrorKind.SYNTAX_INDENT, error.lineno)
    message = error.msg or ""
    kind = next((kind for piece, kind in SYNTAX_MESSAGE_KINDS if piece in message), ErrorKind.SYNTAX)
    return RunError(kind, error.lineno)


def raised_message(error: Exception) -> str:
    """What the terminal shows for an error raised on purpose: its type and its message."""
    text, name = str(error), type(error).__name__
    return shorten(f"{name}: {text}" if text else name, MAX_MESSAGE_LENGTH)


def runtime_error(error: BaseException) -> RunError:
    """Classify an exception raised while the player's code was running."""
    line_no = _player_line(error)
    if isinstance(error, CodeStopped):
        return RunError(error.kind, line_no, error.detail)
    message = getattr(error, RAISED_MARK, "")
    if message:
        return RunError(ErrorKind.RAISED, line_no, message)
    if isinstance(error, TypeError) and WRONG_ARGUMENTS.search(str(error)):
        return RunError(ErrorKind.ARGUMENTS, line_no, _detail(error))
    kind = next((kind for exception, kind in EXCEPTION_KINDS if isinstance(error, exception)), ErrorKind.OTHER)
    return RunError(kind, line_no, _detail(error))


def _player_line(error: BaseException) -> int | None:
    """Deepest line of the traceback that belongs to the player, never one of our helpers."""
    line_no, step = None, error.__traceback__
    while step is not None:
        if step.tb_frame.f_code.co_filename == PLAYER_FILE:
            line_no = step.tb_lineno
        step = step.tb_next
    return line_no


def _detail(error: BaseException) -> str:
    if isinstance(error, (AttributeError, NameError)):
        return shorten(error.name or "")
    if isinstance(error, ImportError):
        return shorten(getattr(error, "name_from", None) or error.name or "")
    if isinstance(error, KeyError) and error.args:
        return shorten(repr(error.args[0]))
    return ""
