"""Safe display of Python code and inline `code` inside Ren'Py text.

Ren'Py reads `[name]` as variable interpolation and `{tag}` as text markup, and
challenge code is full of `item["rarity"]`. Every engine string that reaches a
`text` displayable goes through these helpers so it shows literally.
"""

import re

PYTHON_KEYWORDS: tuple[str, ...] = ("def", "for", "in", "if", "elif", "else", "return")

_STRING_LITERAL = re.compile(r'("[^"]*")')
_KEYWORD = re.compile(r"\b(" + "|".join(PYTHON_KEYWORDS) + r")\b")
_INLINE_CODE = re.compile(r"`([^`]+)`")


def escape_renpy_text(text: str) -> str:
    """Escape `[` and `{` so Ren'Py shows them literally instead of interpolating or styling."""
    return str(text).replace("[", "[[").replace("{", "{{")


def highlight_code_line(line: str, keyword_color: str, string_color: str | None = None) -> str:
    """Escape a code line and color its Python keywords and, with `string_color`, its string literals."""
    parts = _STRING_LITERAL.split(str(line))
    rendered: list[str] = []
    for index, part in enumerate(parts):
        escaped = escape_renpy_text(part)
        is_string_literal = index % 2 == 1
        if is_string_literal:
            rendered.append(f"{{color={string_color}}}{escaped}{{/color}}" if string_color else escaped)
            continue
        rendered.append(_KEYWORD.sub(lambda match: f"{{color={keyword_color}}}{match.group(1)}{{/color}}", escaped))
    return "".join(rendered)


def inline_code_markup(text: str, mono_font: str) -> str:
    """Escape a message and render each `backtick` span in the monospace font, without the backticks."""
    escaped = escape_renpy_text(text)
    return _INLINE_CODE.sub(lambda match: f"{{font={mono_font}}}{match.group(1)}{{/font}}", escaped)
