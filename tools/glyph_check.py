"""Caracteres que o jogo escreve, separados pela fonte que os desenha (G3A-Q1).

Só lê texto; quem cruza com o `cmap` das fontes é `tests/test_glyph_coverage.py`, que precisa do `fonttools`.

- `.rpy`: toda string da linha; vai para a fonte mono quando a linha tem `font DJ_MONO_FONT`.
- `game/tl/`: só o lado traduzido (`new "..."`).
- Python (roteiro e glossário): toda string, menos docstrings; trechos `assim` vão para a fonte mono.
"""

import ast
import re
from collections import defaultdict
from pathlib import Path

from qa_common import read_text, relative

MAIN_FONT = "M PLUS 1p"
MONO_FONT = "JetBrains Mono"
FONT_FILES = {
    MAIN_FONT: ("MPLUS1p-Regular.ttf", "MPLUS1p-Bold.ttf"),
    MONO_FONT: ("JetBrainsMono-Regular.ttf",),
}
SCRIPT_GLOBS = ("game/*.rpy", "game/screens/*.rpy", "game/state/*.rpy", "game/chapters/*.rpy")
TRANSLATION_GLOB = "game/tl/**/*.rpy"
PYTHON_GLOBS = ("game/engines/screenplay/**/*.py", "game/engines/data/*.py")

# Emoji só em mensagem do NekoSlack; a lista é a de openspec/specs/ui-ux-wireframes/spec.md.
CHAT_LINE_PATTERN = re.compile(r'^\s*chat_\w+ "')
CHAT_EMOJI = frozenset("⏳🌇🌟🌱🌳🌴🌷🍿🎁🎂🎈🎉🏆🏊🐱👀👋👏💛💪💾📅📈📞🖊😄😅😱🙂🚀🥳🥹🦉🦵🧼🪑")

STRING_PATTERN = re.compile(r'"((?:[^"\\]|\\.)*)"')
TRANSLATED_PATTERN = re.compile(r'^\s*new\s+"((?:[^"\\]|\\.)*)"')
INLINE_CODE_PATTERN = re.compile(r"`([^`]+)`")
MONO_MARK = "font DJ_MONO_FONT"
# Texto de tela na história: o Character `on_screen` usa a fonte mono; `{font=[gui.text_font]}` volta à principal.
ON_SCREEN_PATTERN = re.compile(r'^\s*on_screen\s+"')
MAIN_FONT_SPAN_PATTERN = re.compile(r"\{font=\[gui\.text_font\]\}(.*?)\{/font\}")
COMMENT_MARK = "#"
DOCSTRING_OWNERS = (ast.Module, ast.ClassDef, ast.FunctionDef)


def _split_inline_code(text):
    """(texto comum, código entre crases): a tela desenha o segundo em fonte mono."""
    return INLINE_CODE_PATTERN.sub(" ", text), " ".join(INLINE_CODE_PATTERN.findall(text))


def script_texts(text):
    """Pares (fonte, texto) das strings de um `.rpy` do jogo."""
    pairs = []
    for line in text.splitlines():
        if line.lstrip().startswith(COMMENT_MARK):
            continue
        is_on_screen = ON_SCREEN_PATTERN.match(line) is not None
        font = MONO_FONT if is_on_screen or MONO_MARK in line else MAIN_FONT
        literals = STRING_PATTERN.findall(line)
        if is_on_screen:
            pairs += [(MAIN_FONT, span) for literal in literals for span in MAIN_FONT_SPAN_PATTERN.findall(literal)]
            literals = [MAIN_FONT_SPAN_PATTERN.sub("", literal) for literal in literals]
        if CHAT_LINE_PATTERN.match(line):
            literals = ["".join(char for char in literal if char not in CHAT_EMOJI) for literal in literals]
        pairs += [(font, literal) for literal in literals]
    return pairs


def translation_texts(text):
    """Pares (fonte, texto) do lado traduzido de um `.rpy` de `game/tl/`."""
    matches = (TRANSLATED_PATTERN.match(line) for line in text.splitlines())
    return [(MAIN_FONT, match.group(1)) for match in matches if match]


def _docstrings(tree):
    owners = [node for node in ast.walk(tree) if isinstance(node, DOCSTRING_OWNERS)]
    return {id(node.body[0].value) for node in owners if ast.get_docstring(node, clean=False) is not None}


def python_texts(text):
    """Pares (fonte, texto) das strings de um módulo de roteiro, sem docstrings."""
    tree = ast.parse(text)
    docstrings = _docstrings(tree)
    pairs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docstrings:
            plain, code = _split_inline_code(node.value)
            pairs += [(MAIN_FONT, plain), (MONO_FONT, code)]
    return pairs


def missing_glyphs(pairs, codepoints_by_font):
    """Conjunto de (caractere, fonte) sem desenho em alguma das fontes, a partir dos pares (fonte, texto)."""
    return {
        (character, font)
        for font, text in pairs
        for character in text
        if character.isprintable() and ord(character) not in codepoints_by_font[font]
    }


def collect_texts(repo_root):
    """{caminho do arquivo: pares (fonte, texto)} de tudo o que o jogo escreve na tela."""
    root = Path(repo_root)
    readers = [(glob, script_texts) for glob in SCRIPT_GLOBS]
    readers += [(TRANSLATION_GLOB, translation_texts)]
    readers += [(glob, python_texts) for glob in PYTHON_GLOBS]
    texts = defaultdict(list)
    for glob, reader in readers:
        for path in sorted(root.glob(glob)):
            texts[relative(path, repo_root)] += reader(read_text(path))
    return dict(texts)
