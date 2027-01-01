"""Allow-list of the Python the notebook understands. What is not listed here never runs.

A new chapter widens these tables, always with a test in `tests/test_python_runner.py`.
"""

import ast
import re
from collections.abc import Collection

from engines.python_runner.errors import ErrorKind, RunError, shorten

ALLOWED_NODES: frozenset[type[ast.AST]] = frozenset(
    {
        ast.Module, ast.Expr, ast.Assign, ast.AugAssign, ast.Pass, ast.Assert,
        ast.If, ast.For, ast.While, ast.Break, ast.Continue, ast.Try, ast.ExceptHandler,
        ast.Import, ast.ImportFrom, ast.alias, ast.With, ast.withitem,
        ast.FunctionDef, ast.Lambda, ast.Return, ast.arguments, ast.arg, ast.Call, ast.keyword,
        ast.Name, ast.Load, ast.Store, ast.Constant, ast.JoinedStr, ast.FormattedValue,
        ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp, ast.comprehension,
        ast.List, ast.Set, ast.Tuple, ast.Dict, ast.Subscript, ast.Slice, ast.Attribute, ast.IfExp,
        ast.BinOp, ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.UnaryOp, ast.Not, ast.USub, ast.UAdd, ast.BoolOp, ast.And, ast.Or,
        ast.Compare, ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.In, ast.NotIn, ast.Is, ast.IsNot,
    }
)  # fmt: skip

# `bytes`, complex numbers and `...` have no size checks and no lesson (`bool` is an `int`).
ALLOWED_CONSTANTS = (str, int, float, type(None))

ALLOWED_METHODS: frozenset[str] = frozenset(
    {
        *("append", "fromisoformat", "get", "items", "keys", "loads", "lower", "reader", "split", "strip", "title"),
        *("upper", "values"),
    }
)
# Values a date keeps inside. They are read without parentheses.
ALLOWED_ATTRIBUTES: frozenset[str] = frozenset({"year", "month", "day", "hour", "minute"})
OPEN_FUNCTION = "open"
FORBIDDEN_NAMES: frozenset[str] = frozenset(
    {OPEN_FUNCTION, "exec", "eval", "compile", "input", "getattr", "setattr", "delattr", "globals", "locals", "vars"}
)
# `_` alone is a common loop variable; two underscores reach Python's internals and `_dj_` reaches ours.
FORBIDDEN_NAME_PATTERN = re.compile(r"^(__|_dj_)")
EVERYTHING = "*"
# A width such as `{x:9999999}` builds a giant text.
LONG_NUMBER_PATTERN = re.compile(r"\d{3,}")


def find_forbidden(tree: ast.AST, source: str, files: Collection[str] = ()) -> RunError | None:
    """First construct outside the allow-list, or None when the whole code may run.

    `files`: the project files this code may import. Any other import is refused here, before running.
    """
    for parent in ast.walk(tree):
        for node in ast.iter_child_nodes(parent):
            kind = _forbidden_import(node, files) or _forbidden_kind(node, parent)
            if kind is not None:
                # Operators have no position of their own: blame the expression around them.
                located = node if hasattr(node, "lineno") else parent
                segment = ast.get_source_segment(source, located) or ""
                return RunError(kind, getattr(located, "lineno", None), shorten(segment))
    return None


def _forbidden_import(node: ast.AST, files: Collection[str]) -> ErrorKind | None:
    """An import of something that is not a project file, or of everything at once (`*`)."""
    if isinstance(node, ast.Import):
        names = [alias.name for alias in node.names]
    elif isinstance(node, ast.ImportFrom):
        names = [node.module or ""]
    else:
        return None
    if set(names) <= set(files) and not any(alias.name == EVERYTHING for alias in node.names):
        return None
    return ErrorKind.IMPORT_NAME


def _forbidden_kind(node: ast.AST, parent: ast.AST) -> ErrorKind | None:
    if any(_is_forbidden_name(name) for name in _names_in(node)) and not _opens_a_file(node, parent):
        return ErrorKind.NOT_ALLOWED
    if type(node) not in ALLOWED_NODES or _is_unknown_constant(node):
        return ErrorKind.NOT_YET
    if isinstance(node, ast.Attribute) and not (_is_known_value(node) or _is_known_method_call(node, parent)):
        return ErrorKind.NOT_YET
    if isinstance(node, ast.Try) and node.finalbody:
        # `finally: continue` would swallow the brake that stops an endless loop.
        return ErrorKind.NOT_YET
    if isinstance(node, ast.FormattedValue) and not _has_simple_format(node):
        return ErrorKind.NOT_YET
    return None


def _is_unknown_constant(node: ast.AST) -> bool:
    return isinstance(node, ast.Constant) and not isinstance(node.value, ALLOWED_CONSTANTS)


def _names_in(node: ast.AST) -> tuple[str, ...]:
    """Identifiers written in `node` itself (variable, attribute, function, argument or imported name)."""
    values = (getattr(node, field, None) for field in ("id", "attr", "name", "asname", "arg"))
    return tuple(value for value in values if isinstance(value, str))


def _is_forbidden_name(name: str) -> bool:
    return name in FORBIDDEN_NAMES or FORBIDDEN_NAME_PATTERN.match(name) is not None


def _opens_a_file(node: ast.AST, parent: ast.AST) -> bool:
    """`open(...)` as a call. At run time it only finds the data files of the challenge (`project_files`)."""
    return isinstance(node, ast.Name) and node.id == OPEN_FUNCTION and _is_called(node, parent)


def _is_called(node: ast.AST, parent: ast.AST) -> bool:
    return isinstance(parent, ast.Call) and parent.func is node


def _is_known_value(node: ast.Attribute) -> bool:
    """`moment.hour`, only to read: nothing may be written inside a value."""
    return node.attr in ALLOWED_ATTRIBUTES and isinstance(node.ctx, ast.Load)


def _is_known_method_call(node: ast.Attribute, parent: ast.AST) -> bool:
    """Only `value.method(...)`: a method kept in a variable would escape the size checks."""
    return node.attr in ALLOWED_METHODS and _is_called(node, parent)


def _has_simple_format(node: ast.FormattedValue) -> bool:
    """True without a format, or with a short fixed one such as `{price:.2f}`."""
    if node.format_spec is None:
        return True
    parts = node.format_spec.values
    return all(isinstance(part, ast.Constant) and not LONG_NUMBER_PATTERN.search(part.value) for part in parts)
