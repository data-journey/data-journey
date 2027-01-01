"""Fotografa as telas do Cap. 0 em cada estado e idioma, para a revisão visual do Stage Gate (G3A-Q2).

Roda à mão, fora do CI. Usa uma cópia temporária de `game/` e uma pasta de saves própria: os saves e as
preferências do jogador não são tocados. Os 3 idiomas rodam ao mesmo tempo, cada um na sua janela.

Uso:
    python tools/ui_snapshots.py                    # PT-BR, EN e JA
    python tools/ui_snapshots.py --language ja      # só um
Saída: `ui-snapshots/<idioma>/<tela>_<estado>.png` (fora do git). Código de saída 1 se algum idioma falhar.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import GAME_DIR_NAME, REPO_ROOT
from qa_gate import SDK_ENV_VAR, renpy_launcher, resolve_sdk_dir

OUTPUT_DIR = REPO_ROOT / "ui-snapshots"
PROBE_FILE = Path(__file__).resolve().parent / "ui_snapshot_probe.rpy"
# pasta de saída -> idioma do Ren'Py ("" = PT-BR, o idioma base)
LANGUAGES = {"pt_br": "", "en": "english", "ja": "japanese"}
IGNORED_IN_COPY = shutil.ignore_patterns("*.rpyc", "*.rpymc", "__pycache__", "cache", "saves")
RUN_TIMEOUT_SECONDS = 420
ERROR_FILES = ("errors.txt", "traceback.txt")
EXIT_OK = 0
EXIT_FAILED = 1


def failure_report(project_dir, returncode):
    """Texto do erro do Ren'Py, ou None quando a execução terminou bem."""
    reports = [project_dir / name for name in ERROR_FILES if (project_dir / name).is_file()]
    if reports:
        return reports[0].read_text(encoding="utf-8", errors="replace")
    return None if returncode == 0 else f"o Ren'Py saiu com o código {returncode}"


def run_probe(sdk_dir, probe_file, variables):
    """Roda o jogo numa cópia temporária com a sonda `probe_file`. Devolve o erro do Ren'Py, ou None."""
    with tempfile.TemporaryDirectory(prefix="dj-probe-", ignore_cleanup_errors=True) as temporary:
        project_dir = Path(temporary) / "project"
        shutil.copytree(REPO_ROOT / GAME_DIR_NAME, project_dir / GAME_DIR_NAME, ignore=IGNORED_IN_COPY)
        shutil.copy(probe_file, project_dir / GAME_DIR_NAME)
        command = [str(renpy_launcher(sdk_dir)), str(project_dir), "run", "--savedir", str(Path(temporary) / "saves")]
        try:
            completed = subprocess.run(
                command,
                check=False,
                cwd=sdk_dir,
                env={**os.environ, **variables},
                capture_output=True,
                timeout=RUN_TIMEOUT_SECONDS,
            )
        except subprocess.TimeoutExpired:
            return failure_report(project_dir, 0) or f"passou de {RUN_TIMEOUT_SECONDS} s"
        return failure_report(project_dir, completed.returncode)


def take_snapshots(sdk_dir, folder_name, output_root):
    """Fotografa um idioma. Devolve (pasta, quantidade de imagens, erro ou None)."""
    output_dir = Path(output_root) / folder_name
    shutil.rmtree(output_dir, ignore_errors=True)
    output_dir.mkdir(parents=True)
    variables = {"DJ_SNAPSHOT_DIR": str(output_dir), "DJ_SNAPSHOT_LANGUAGE": LANGUAGES[folder_name]}
    error = run_probe(sdk_dir, PROBE_FILE, variables)
    return folder_name, len(list(output_dir.glob("*.png"))), error


def count_problems(counts):
    """Problemas nas quantidades por idioma: pasta vazia ou idioma com menos imagens que outro."""
    expected = max(counts.values(), default=0)
    if not expected:
        return ["nenhuma imagem gerada"]
    return [f"{folder}: {count} imagens, esperadas {expected}" for folder, count in counts.items() if count < expected]


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Capturas das telas do Cap. 0 (tela x estado x idioma)")
    parser.add_argument("--language", choices=LANGUAGES, action="append", help="só este idioma (pode repetir)")
    parser.add_argument("--sdk", default=resolve_sdk_dir(REPO_ROOT, os.environ), help="pasta do Ren'Py SDK")
    options = parser.parse_args(arguments)
    if not options.sdk or not renpy_launcher(options.sdk).is_file():
        print(f"Ren'Py SDK não encontrado: defina {SDK_ENV_VAR} ou use --sdk")
        return EXIT_FAILED
    folders = options.language or list(LANGUAGES)
    with ThreadPoolExecutor(max_workers=len(folders)) as pool:
        results = list(pool.map(lambda folder: take_snapshots(options.sdk, folder, OUTPUT_DIR), folders))
    for folder, count, error in results:
        print(f"{folder}: {count} imagens em {OUTPUT_DIR / folder}")
        if error:
            print(f"  ERRO: {error}")
    problems = count_problems({folder: count for folder, count, _ in results})
    for problem in problems:
        print(f"ERRO: {problem}")
    return EXIT_FAILED if problems or any(error for _, _, error in results) else EXIT_OK


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
