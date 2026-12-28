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
MANGA_PANELS_DIR = "game/images/manga_panels"
BYTES_PER_KB = 1024
## Orçamento por painel do Guia Mangá (G3A-A2); como comprimir: openspec/specs/manga-assets-pipeline/spec.md
MAX_MANGA_PANEL_KB = 700

## Todo áudio do jogo precisa de origem e licença registradas (regra obrigatória do CREDITS.md)
AUDIO_DIR = "game/audio"
AUDIO_SUFFIXES = (".ogg", ".opus", ".mp3", ".wav", ".flac")
CREDITS_FILE = "CREDITS.md"

## Telas sem print próprio: aparecem dentro de outra (`use`), são de sistema ou duram um instante.
SNAPSHOT_PROBE_FILE = "tools/ui_snapshot_probe.rpy"
SCREENS_WITHOUT_SNAPSHOT = ("notify", "input", "skip_indicator")
## O probe fotografa estas sem citar o nome: desafios pelo registro (`screen_for_challenge`), HUD com o diálogo.
SCREENS_SHOT_INDIRECTLY = (
    "laptop_challenge",
    "laptop_loop_challenge",
    "laptop_debug_challenge",
    "laptop_typed_challenge",
    "vn_hud",
)
SCREEN_NAME_PATTERN = re.compile(r"^screen\s+(\w+)", re.M)
SCREEN_START_PATTERN = re.compile(r"^(?=screen\s)", re.M)
USED_SCREEN_PATTERN = re.compile(r"^\s+use\s+(\w+)", re.M)

## O que está na raiz e pode ir no pacote do jogador; o resto precisa de `build.classify(..., None)`.
BUILD_OPTIONS_FILE = "game/options.rpy"
SHIPPED_ROOT_ENTRIES = ("game", "CREDITS.md", "LICENSE", "icon.ico")

## `default` na coluna 0 é variável de store; `default` indentado dentro de `screen` é local da tela.
STORE_DEFAULT_PATTERN = re.compile(r"^default\s+\S")
RENPY_IMPORT_PATTERN = re.compile(r"^\s*(import\s+renpy\b|from\s+renpy\b)")
SCREEN_PATTERN = re.compile(r"^screen\s+\w+")
HEX_COLOR_PATTERN = re.compile(r"[\"']#[0-9A-Fa-f]{3,8}[\"']")
## `alt` interpola via `substitute` fora do escopo da tela: `[var]` local dá NameError em Self-Voicing/testes.
ALT_LOCAL_INTERP_PATTERN = re.compile(r"\balt\s+_\([^)]*\[[^\]]+\]")
MODAL_PATTERN = re.compile(r"^    modal True\b")
CLOSE_KEY = 'key "game_menu"'
## Sem isto, a roda do mouse volta a história por baixo da tela e apaga o desafio aberto (GAP-A2).
ROLLBACK_KEYS = ('key "rollback"', 'key "rollforward"')
## Moldura dos desafios: já declara as duas teclas para quem a usa.
ROLLBACK_GUARD_FRAME = "use dj_ide_window("
## `K_ESCAPE` ignora o clique direito e a remapeação do jogador (G3A-U5).
RETURN_NONE = "Return(None)"
FIXED_ESCAPE_KEY = '"K_ESCAPE"'
## `DJ_MONO_FONT` (JetBrains Mono) não tem kana/kanji: texto traduzível `_()` precisa da fonte principal (GAP-A3).
MONO_TRANSLATABLE_PATTERN = re.compile(r"\btext\s+_\([^)]*\).*\bfont\s+DJ_MONO_FONT\b")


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


def find_unsafe_alt_interpolations(text):
    """Linhas com `alt _("...[var]...")`, que quebram Self-Voicing/testes quando `var` é local da tela."""
    return [number for number, line in enumerate(text.splitlines(), 1) if ALT_LOCAL_INTERP_PATTERN.search(line)]


def find_mono_translatable_texts(text):
    """Linhas com `text _("...") font DJ_MONO_FONT`, que viram `□□` em japonês (GAP-A3)."""
    return [number for number, line in enumerate(text.splitlines(), 1) if MONO_TRANSLATABLE_PATTERN.search(line)]


def find_modals_without_close_key(text):
    """Linhas de `modal True` cuja tela não declara `key "game_menu"` (Esc e clique direito)."""
    missing, modal_line = [], None
    for number, line in enumerate(text.splitlines(), 1):
        if SCREEN_PATTERN.match(line):
            missing += [modal_line] if modal_line else []
            modal_line = None
        elif MODAL_PATTERN.match(line):
            modal_line = number
        elif CLOSE_KEY in line:
            modal_line = None
    return missing + ([modal_line] if modal_line else [])


def find_modals_without_rollback_guard(text):
    """Nomes das telas `modal True` que deixam a roda do mouse / PageUp chegar ao rollback do jogo."""
    missing = []
    for body in SCREEN_START_PATTERN.split(text)[1:]:
        is_modal = any(MODAL_PATTERN.match(line) for line in body.splitlines())
        is_guarded = ROLLBACK_GUARD_FRAME in body or all(key in body for key in ROLLBACK_KEYS)
        if is_modal and not is_guarded:
            missing.append(SCREEN_NAME_PATTERN.match(body).group(1))
    return missing


def find_fixed_escape_keys(text):
    """Linhas que usam a tecla fixa `K_ESCAPE` em vez do atalho `game_menu`."""
    return [number for number, line in enumerate(text.splitlines(), 1) if FIXED_ESCAPE_KEY in line]


def find_return_none(text):
    """Linhas com `Return(None)`: o Ren'Py devolve `True`, e quem chamou lê como sucesso (G3A, N1)."""
    return [
        number
        for number, line in enumerate(text.splitlines(), 1)
        if RETURN_NONE in line and not line.lstrip().startswith("#")
    ]


def engine_is_tested(module_name, test_sources):
    """True se algum arquivo de teste importa `engines.<module_name>` (caminho com pontos, ex.: `core.base`)."""
    import_pattern = re.compile(rf"\bengines\.{re.escape(module_name)}\b")
    return any(import_pattern.search(source) for source in test_sources)


def oversized_panels(sizes_by_path):
    """Caminhos de painéis acima do orçamento, a partir de {caminho: tamanho em bytes}."""
    limit = MAX_MANGA_PANEL_KB * BYTES_PER_KB
    return [path for path, size in sizes_by_path.items() if size > limit]


def uncredited_audio(audio_paths, credits_text):
    """Caminhos de áudio (ex.: `game/audio/sfx/click.ogg`) que o CREDITS.md não cita por inteiro."""
    return [path for path in audio_paths if f"`{path}`" not in credits_text]


def screens_without_snapshot(scripts_text, probe_text):
    """Telas que o jogador vê e nenhum print cobre: defeito visual nelas passaria sem ninguém olhar."""
    embedded = set(USED_SCREEN_PATTERN.findall(scripts_text)) | {*SCREENS_WITHOUT_SNAPSHOT, *SCREENS_SHOT_INDIRECTLY}
    return [
        name
        for name in SCREEN_NAME_PATTERN.findall(scripts_text)
        if name not in embedded and f'"{name}"' not in probe_text
    ]


def unclassified_root_entries(names, options_text):
    """Arquivos e pastas da raiz que iriam no pacote do jogador por esquecimento."""
    return [
        name
        for name in names
        if name not in SHIPPED_ROOT_ENTRIES
        and not name.startswith(".")
        and f'build.classify("{name}", None)' not in options_text
        and f'build.classify("{name}/**", None)' not in options_text
    ]


def _check_snapshots(repo_root, errors):
    scripts_text = "\n".join(read_text(script) for script in game_scripts(repo_root))
    missing = screens_without_snapshot(scripts_text, read_text(Path(repo_root) / SNAPSHOT_PROBE_FILE))
    errors += [f"tela `{name}` sem print em {SNAPSHOT_PROBE_FILE}" for name in missing]


def _check_package(repo_root, errors):
    root = Path(repo_root)
    names = sorted(entry.name for entry in root.iterdir())
    unclassified = unclassified_root_entries(names, read_text(root / BUILD_OPTIONS_FILE))
    errors += [f"{name}: iria no pacote do jogador; classifique em {BUILD_OPTIONS_FILE}" for name in unclassified]


def _check_audio_credits(repo_root, errors):
    root = Path(repo_root)
    files = sorted(path for path in (root / AUDIO_DIR).rglob("*") if path.suffix.lower() in AUDIO_SUFFIXES)
    if not files:
        return
    missing = uncredited_audio([relative(path, repo_root) for path in files], read_text(root / CREDITS_FILE))
    errors += [f"{path}: áudio sem origem e licença no {CREDITS_FILE}" for path in missing]


def _check_manga_panels(repo_root, errors):
    panels = sorted((Path(repo_root) / MANGA_PANELS_DIR).glob("*.png"))
    sizes = {relative(panel, repo_root): panel.stat().st_size for panel in panels}
    errors += [f"{path}: painel acima de {MAX_MANGA_PANEL_KB} KB (G3A-A2)" for path in oversized_panels(sizes)]


def _check_modal_keys(path, text, errors):
    errors += [
        f'{path}:{line}: tela modal sem `key "game_menu"` (G3A-U5)' for line in find_modals_without_close_key(text)
    ]
    errors += [
        f'{path}: tela modal `{name}` sem `key "rollback"` e `key "rollforward"` (GAP-A2)'
        for name in find_modals_without_rollback_guard(text)
    ]
    errors += [f'{path}:{line}: use `key "game_menu"`, não `K_ESCAPE`' for line in find_fixed_escape_keys(text)]
    errors += [f"{path}:{line}: `Return(None)` devolve True; use um valor explícito" for line in find_return_none(text)]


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
        _check_modal_keys(path, text, errors)
        errors += [
            f"{path}:{line}: `alt` com `[var]` local quebra Self-Voicing/testes; use `__(...) % {{...}}`"
            for line in find_unsafe_alt_interpolations(text)
        ]
        errors += [
            f"{path}:{line}: texto traduzível `_()` com `DJ_MONO_FONT` quebra em japonês (GAP-A3)"
            for line in find_mono_translatable_texts(text)
        ]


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
    _check_manga_panels(repo_root, errors)
    _check_audio_credits(repo_root, errors)
    _check_snapshots(repo_root, errors)
    _check_package(repo_root, errors)
    return CheckResult(errors, [])
