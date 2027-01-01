"""Safe display of Python code and inline `code` inside Ren'Py text.

Ren'Py reads `[name]` as variable interpolation and `{tag}` as text markup, and
challenge code is full of `item["rarity"]`. Every engine string that reaches a
`text` displayable goes through these helpers so it shows literally.
"""

import re
from dataclasses import dataclass

PYTHON_KEYWORDS: tuple[str, ...] = (
    "def",
    "for",
    "in",
    "if",
    "elif",
    "else",
    "return",
    "from",
    "import",
    "with",
    "as",
    "class",
    "raise",
    "try",
    "except",
    "pass",
    "assert",
    "lambda",
    "not",
    "and",
    "or",
    "True",
    "False",
    "None",
)

# A `#` outside quotes starts a comment: a note, not code that runs. Whichever quote opens first rules.
_STRING_OR_COMMENT = re.compile(r"""("[^"]*"|'[^']*'|#.*)""")
# The group name is the `CodeColors` field that paints it.
_CODE_TOKEN = re.compile(
    r"\b(?:(?P<keyword>" + "|".join(PYTHON_KEYWORDS) + r")\b|(?P<function>[A-Za-z_]\w*)(?=\()|(?P<number>\d+)\b)"
)
# Symbols that must not be left alone at a line break ("C → SELL", "10 + 25").
_GLUED_SYMBOL = re.compile(r" ([→+]) (?=\S)")
_GLUED = "\u00a0\\1\u00a0"
_INLINE_CODE = re.compile(r"`([^`]+)`")


@dataclass(frozen=True)
class CodeColors:
    """Syntax theme of the code editor (hex colors)."""

    keyword: str
    string: str
    function: str
    number: str
    comment: str


def escape_renpy_text(text: str) -> str:
    """Escape `[` and `{` so Ren'Py shows them literally instead of interpolating or styling."""
    return str(text).replace("[", "[[").replace("{", "{{")


def _paint(text: str, color: str) -> str:
    return f"{{color={color}}}{text}{{/color}}"


def highlight_code_line(line: str, colors: CodeColors) -> str:
    """Escape a code line and color its keywords, function names, numbers and string literals."""
    rendered: list[str] = []
    for index, part in enumerate(_STRING_OR_COMMENT.split(str(line))):
        escaped = escape_renpy_text(part)
        is_string_or_comment = index % 2 == 1
        if is_string_or_comment:
            rendered.append(_paint(escaped, colors.comment if part.startswith("#") else colors.string))
            continue
        rendered.append(_CODE_TOKEN.sub(lambda match: _paint(match.group(), getattr(colors, match.lastgroup)), escaped))
    return "".join(rendered)


def code_spans(text: str, mono_font: str) -> str:
    """Render each `backtick` span in the monospace font, without the backticks; tags stay as written."""
    return _INLINE_CODE.sub(lambda match: f"{{font={mono_font}}}{match.group(1)}{{/font}}", text)


def inline_code_markup(text: str, mono_font: str) -> str:
    """Escape a message and render each `backtick` span in the monospace font, without the backticks."""
    return code_spans(_GLUED_SYMBOL.sub(_GLUED, escape_renpy_text(text)), mono_font)
