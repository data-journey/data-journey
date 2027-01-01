"""Rewrites the player's tree so loops count steps and values are measured as they grow.

Every new node copies the position of the original one: errors keep pointing at the player's line.
"""

import ast
import copy

NAME_TICK = "_dj_tick"
NAME_SIZE = "_dj_size"
NAME_CALCULATE = "_dj_calculate"
NAME_CALCULATE_IN_PLACE = "_dj_calculate_in_place"
NAME_ANY_ERROR = "_dj_any_error"
NAME_RAISED = "_dj_raised"

# `len` never walks its argument; measuring it would make `while len(values) < n` slow.
UNMEASURED_FUNCTIONS = frozenset({"len"})

OPERATOR_SYMBOLS: dict[type[ast.operator], str] = {
    ast.Add: "+",
    ast.Sub: "-",
    ast.Mult: "*",
    ast.Div: "/",
    ast.FloorDiv: "//",
    ast.Mod: "%",
    ast.Pow: "**",
}


def _call(name: str, args: list[ast.expr], position: ast.AST) -> ast.Call:
    function = ast.copy_location(ast.Name(id=name, ctx=ast.Load()), position)
    return ast.copy_location(ast.Call(func=function, args=args, keywords=[]), position)


def _sized(node: ast.expr) -> ast.Call:
    return _call(NAME_SIZE, [node], node)


class Instrumenter(ast.NodeTransformer):
    """Adds the brakes of `limits` and `operations` to a tree already approved by `syntax_rules`."""

    def _with_tick(self, node: ast.For | ast.While | ast.FunctionDef) -> ast.AST:
        self.generic_visit(node)
        tick = ast.copy_location(ast.Expr(value=_call(NAME_TICK, [], node)), node)
        node.body.insert(0, tick)
        return node

    visit_For = visit_While = visit_FunctionDef = _with_tick  # noqa: N815 (names set by `ast`)

    def visit_Lambda(self, node: ast.Lambda) -> ast.Lambda:
        """`lambda x: value` becomes `lambda x: tick() or value`: the tick gives None, so `value` is the answer."""
        self.generic_visit(node)
        values = [_call(NAME_TICK, [], node), node.body]
        node.body = ast.copy_location(ast.BoolOp(op=ast.Or(), values=values), node)
        return node

    def _with_size(self, node: ast.expr) -> ast.expr:
        """Lists, sets, tuples, dicts and f-strings being built (not the names on the left of `=`)."""
        self.generic_visit(node)
        is_target = isinstance(getattr(node, "ctx", None), ast.Store)
        return node if is_target else _sized(node)

    visit_List = visit_Set = visit_Tuple = visit_Dict = visit_JoinedStr = _with_size  # noqa: N815

    visit_ListComp = visit_SetComp = visit_DictComp = _with_size  # noqa: N815

    def visit_comprehension(self, node: ast.comprehension) -> ast.comprehension:
        """`for x in values` becomes `for x in values if not tick()`: the tick gives None, so every item stays."""
        self.generic_visit(node)
        tick = _call(NAME_TICK, [], node.iter)
        node.ifs.insert(0, ast.copy_location(ast.UnaryOp(op=ast.Not(), operand=tick), node.iter))
        return node

    def visit_FormattedValue(self, node: ast.FormattedValue) -> ast.FormattedValue:
        """Only the value: the format after `:` must stay a plain f-string piece."""
        node.value = _sized(self.visit(node.value))
        return node

    def visit_ExceptHandler(self, node: ast.ExceptHandler) -> ast.ExceptHandler:
        """A bare `except:` catches every Python error, never the brakes (`CodeStopped`)."""
        self.generic_visit(node)
        if node.type is None:
            node.type = ast.copy_location(ast.Name(id=NAME_ANY_ERROR, ctx=ast.Load()), node)
        return node

    def visit_Raise(self, node: ast.Raise) -> ast.Raise:
        """Marks the error the player raised on purpose: its message is shown, as in a terminal."""
        self.generic_visit(node)
        if node.exc is not None:
            node.exc = _call(NAME_RAISED, [node.exc], node)
        return node

    def visit_BinOp(self, node: ast.BinOp) -> ast.Call:
        self.generic_visit(node)
        symbol = ast.copy_location(ast.Constant(OPERATOR_SYMBOLS[type(node.op)]), node)
        return _call(NAME_CALCULATE, [symbol, node.left, node.right], node)

    def visit_AugAssign(self, node: ast.AugAssign) -> ast.Assign:
        """`x += y` becomes `x = in_place("+", x, y)`.

        In `values[i] += y` the index is evaluated twice, which only shows if it has side effects.
        """
        self.generic_visit(node)
        current = copy.deepcopy(node.target)
        current.ctx = ast.Load()
        symbol = ast.copy_location(ast.Constant(OPERATOR_SYMBOLS[type(node.op)]), node)
        value = _call(NAME_CALCULATE_IN_PLACE, [symbol, current, node.value], node)
        return ast.copy_location(ast.Assign(targets=[node.target], value=value), node)

    def visit_Assign(self, node: ast.Assign) -> ast.Assign:
        self.generic_visit(node)
        if any(isinstance(target, ast.Subscript) for target in node.targets):
            node.value = _sized(node.value)
        return node

    def visit_Call(self, node: ast.Call) -> ast.Call:
        """Measure what goes into a call: a list that grew by `append` was never measured as a whole."""
        self.generic_visit(node)
        if isinstance(node.func, ast.Name) and node.func.id in UNMEASURED_FUNCTIONS:
            return node
        node.args = [_sized(argument) for argument in node.args]
        for keyword in node.keywords:
            keyword.value = _sized(keyword.value)
        return node
