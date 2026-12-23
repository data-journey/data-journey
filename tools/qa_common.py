"""Tipos e utilitários compartilhados pelos validadores do QA Gate (`tools/qa_gate.py`)."""

from pathlib import Path
from typing import NamedTuple

REPO_ROOT = Path(__file__).resolve().parent.parent
GAME_DIR_NAME = "game"
TRANSLATION_DIR_NAME = "tl"
RPY_GLOB = "**/*.rpy"
TEXT_ENCODING = "utf-8"


class CheckResult(NamedTuple):
    """Resultado de um validador: `errors` reprovam o gate, `warnings` só aparecem no relatório."""

    errors: list[str]
    warnings: list[str]


def relative(path, repo_root):
    """Caminho relativo à raiz do repositório, sempre com `/` (igual em Windows e Linux)."""
    return Path(path).relative_to(repo_root).as_posix()


def read_text(path):
    """Lê um arquivo de texto do repositório em UTF-8."""
    return Path(path).read_text(encoding=TEXT_ENCODING)


def game_scripts(repo_root, include_translations=False):
    """Lista os `.rpy` de `game/` (sem `game/tl/`, a não ser que pedido), em ordem estável."""
    game_dir = Path(repo_root) / GAME_DIR_NAME
    translation_dir = game_dir / TRANSLATION_DIR_NAME
    scripts = sorted(game_dir.glob(RPY_GLOB))
    if include_translations:
        return scripts
    return [path for path in scripts if translation_dir not in path.parents]
