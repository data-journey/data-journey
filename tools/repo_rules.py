"""Regras de arquitetura do AGENTS.md verificadas estaticamente (seção 4).

Cada regra é uma função pura sobre o texto de um arquivo, para ser testável sem tocar o disco,
mais `check(repo_root)`, que aplica todas ao repositório real.
"""

import re
from pathlib import Path

from qa_common import CheckResult, game_scripts, read_text, relative

STATE_DIR = "game/state/"
GUI_FILE = "game/gui.rpy"
SCREENS_DIR = "game/screens"
ENGINES_DIR = "game/engines"
TESTS_DIR = "tests"
PACKAGE_INIT = "__init__"
MAX_SCREENS_PER_FILE = 1

## `default` na coluna 0 é variável de store; `default` indentado dentro de `screen` é local da tela.
STORE_DEFAULT_PATTERN = re.compile(r"^default\s+\S")
RENPY_IMPORT_PATTERN = re.compile(r"^\s*(import\s+renpy\b|from\s+renpy\b)")
SCREEN_PATTERN = re.compile(r"^screen\s+\w+")
HEX_COLOR_PATTERN = re.compile(r"[\"']#[0-9A-Fa-f]{3,8}[\"']")


def find_store_defaults(text):
    """Números de linha (1-based) com `default` de store (fora de telas)."""
    return [number for number, line in enumerate(text.splitlines(), 1) if STORE_DEFAULT_PATTERN.match(line)]


def find_renpy_imports(text):
    """Linhas que importam `renpy` (proibido nos motores Python puro)."""
    return [number for number, line in enumerate(text.splitlines(), 1) if RENPY_IMPORT_PATTERN.match(line)]


def count_screens(text):
    """Quantas `screen` são declaradas no arquivo."""
    return sum(1 for line in text.splitlines() if SCREEN_PATTERN.match(line))


def find_hex_colors(text):
    """Linhas com cor hex literal (devem usar as constantes `DJ_*` de `game/gui.rpy`)."""
    return [number for number, line in enumerate(text.splitlines(), 1) if HEX_COLOR_PATTERN.search(line)]


def engine_is_tested(module_name, test_sources):
    """True se algum arquivo de teste importa `engines.<module_name>` (caminho com pontos, ex.: `core.base`)."""
    import_pattern = re.compile(rf"\bengines\.{re.escape(module_name)}\b")
    return any(import_pattern.search(source) for source in test_sources)


def _check_scripts(repo_root, errors):
    for script in game_scripts(repo_root):
        path = relative(script, repo_root)
        text = read_text(script)
        if not path.startswith(STATE_DIR):
            errors += [f"{path}:{line}: `default` fora de {STATE_DIR}" for line in find_store_defaults(text)]
        if path != GUI_FILE:
            errors += [
                f"{path}:{line}: cor hex solta; use uma constante DJ_* de {GUI_FILE}" for line in find_hex_colors(text)
            ]
        if path.startswith(SCREENS_DIR + "/") and count_screens(text) > MAX_SCREENS_PER_FILE:
            errors.append(f"{path}: {count_screens(text)} telas no arquivo (máximo {MAX_SCREENS_PER_FILE})")


def _check_engines(repo_root, errors):
    root = Path(repo_root)
    test_sources = [read_text(path) for path in sorted((root / TESTS_DIR).glob("test_*.py"))]
    engines_root = root / ENGINES_DIR
    for module in sorted(engines_root.rglob("*.py")):
        path = relative(module, repo_root)
        dotted_name = ".".join(module.relative_to(engines_root).with_suffix("").parts)
        errors += [
            f"{path}:{line}: motor importa renpy (deve ser Python puro)"
            for line in find_renpy_imports(read_text(module))
        ]
        if module.stem != PACKAGE_INIT and not engine_is_tested(dotted_name, test_sources):
            errors.append(f"{path}: nenhum teste em {TESTS_DIR}/ importa engines.{dotted_name}")


def check(repo_root):
    """Aplica todas as regras de arquitetura ao repositório."""
    errors = []
    _check_scripts(repo_root, errors)
    _check_engines(repo_root, errors)
    return CheckResult(errors, [])
