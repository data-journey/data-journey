"""What the player may write with classes: a plain mould with methods, one mother at most and `super().__init__`.

An attribute such as `player.level` is accepted only when the code itself creates it (`self.level = ...` or a method)
and Python's own values have nothing with that name: `text.format` or `loop.gi_frame` would escape the brakes.
"""

import ast
import io
from collections.abc import Collection, Iterable
from datetime import datetime
from types import CodeType, FrameType, FunctionType, GeneratorType, MethodType, ModuleType, TracebackType

from engines.python_runner.limits import DICT_VIEWS

INIT_METHOD = "__init__"
SUPER_FUNCTION = "super"
SELF_NAME = "self"
MAX_MOTHERS = 1

_PYTHON_TYPES: tuple[type, ...] = (
    *(str, int, float, bool, list, tuple, dict, set, range, type, slice, Exception, datetime, io.StringIO),
    *(CodeType, FrameType, FunctionType, GeneratorType, MethodType, ModuleType, TracebackType),
    *DICT_VIEWS,
)
PYTHON_ATTRIBUTES: frozenset[str] = frozenset(name for python_type in _PYTHON_TYPES for name in dir(python_type))


def created_attributes(trees: Iterable[ast.AST]) -> frozenset[str]:
    """Names the code puts inside its own cards: what `self.` receives and the methods of the classes."""
    names = {
        name
        for tree in trees
        for node in ast.walk(tree)
        for name in ((node.attr,) if is_kept_in_self(node) else _method_names(node))
    }
    return frozenset(names - PYTHON_ATTRIBUTES)


def _method_names(node: ast.AST) -> tuple[str, ...]:
    if not isinstance(node, ast.ClassDef):
        return ()
    return tuple(item.name for item in node.body if isinstance(item, ast.FunctionDef))


def is_kept_in_self(node: ast.AST) -> bool:
    """`self.level = ...`: the only place where an attribute may be written."""
    is_written = isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store)
    return is_written and isinstance(node.value, ast.Name) and node.value.id == SELF_NAME


def is_never_created(node: ast.AST, attributes: Collection[str]) -> bool:
    """`player.level` in a code with cards where nobody kept a `level`: a slip of the player, not an unknown lesson."""
    is_read = isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Load)
    return is_read and bool(attributes) and node.attr not in PYTHON_ATTRIBUTES


def is_plain_class(node: ast.ClassDef) -> bool:
    """A class with methods only: no decorator, no metaclass, no loose code in the body."""
    is_simple = not node.decorator_list and not node.keywords and len(node.bases) <= MAX_MOTHERS
    return is_simple and all(_belongs_in_a_class(item) for item in node.body)


def _belongs_in_a_class(item: ast.stmt) -> bool:
    is_text = isinstance(item, ast.Expr) and isinstance(item.value, ast.Constant)
    return is_text or isinstance(item, (ast.FunctionDef, ast.Pass))


def is_birth_method(node: ast.AST, parent: ast.AST) -> bool:
    """`def __init__` inside a class, or `super().__init__(...)`: the two places where that name is taught."""
    if isinstance(node, ast.FunctionDef):
        return node.name == INIT_METHOD and isinstance(parent, ast.ClassDef)
    is_called = isinstance(node, ast.Attribute) and isinstance(parent, ast.Call) and parent.func is node
    return is_called and node.attr == INIT_METHOD and _is_super(node.value)


def _is_super(node: ast.AST) -> bool:
    is_plain_call = isinstance(node, ast.Call) and not node.args and not node.keywords
    return is_plain_call and isinstance(node.func, ast.Name) and node.func.id == SUPER_FUNCTION
