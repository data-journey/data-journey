"""Joga os episódios de verdade no Ren'Py, sem pessoa: prova que cada percurso chega ao fim do conteúdo.

Roda à mão, fora do CI, numa cópia temporária de `game/` com saves próprios. Cada percurso segue uma coluna das
opções de menu, faz todas as perguntas das rodas e resolve os desafios pelos blocos. Não mede diversão nem tempo.

Uso:
    python tools/autopilot.py                       # do 2.1 ao fim, percursos 0, 1 e 2, ao mesmo tempo
    python tools/autopilot.py --start ch01_ep1
Saída: `ui-snapshots/percursos/percurso_<n>.txt` (todas as falas) e fotos das cenas com ilustração ou objeto.
"""

import argparse
import os
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import REPO_ROOT
from qa_gate import SDK_ENV_VAR, renpy_launcher, resolve_sdk_dir
from ui_snapshots import EXIT_FAILED, EXIT_OK, OUTPUT_DIR, run_probe

ROUTES_DIR = OUTPUT_DIR / "percursos"
PROBE_FILE = Path(__file__).resolve().parent / "autopilot_probe.rpy"
ROUTES = (0, 1, 2)
DEFAULT_START = "ch02_ep1"
## Sem janela: não toma a tela de quem está usando o computador
HEADLESS = {"SDL_VIDEODRIVER": "dummy", "RENPY_RENDERER": "sw"}
END_MARK = "FIM"


def reached_the_end(log_text):
    """True se a última linha do percurso é a marca de fim."""
    lines = log_text.splitlines()
    return bool(lines) and lines[-1].endswith(f"| {END_MARK}")


def play_route(sdk_dir, start_label, route):
    """Joga um percurso. Devolve o erro, ou None se ele chegou ao fim."""
    variables = {
        **HEADLESS,
        "DJ_AUTOPILOT_DIR": str(ROUTES_DIR),
        "DJ_AUTOPILOT_ROUTE": str(route),
        "DJ_AUTOPILOT_START": start_label,
    }
    error = run_probe(sdk_dir, PROBE_FILE, variables)
    if error:
        return error
    log = ROUTES_DIR / f"percurso_{route}.txt"
    if log.is_file() and reached_the_end(log.read_text(encoding="utf-8")):
        return None
    return "parou antes do fim do conteúdo"


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Partida automática dos episódios")
    parser.add_argument("--start", default=DEFAULT_START, help="label do primeiro episódio")
    parser.add_argument("--sdk", default=resolve_sdk_dir(REPO_ROOT, os.environ), help="pasta do Ren'Py SDK")
    options = parser.parse_args(arguments)
    if not options.sdk or not renpy_launcher(options.sdk).is_file():
        print(f"Ren'Py SDK não encontrado: defina {SDK_ENV_VAR} ou use --sdk")
        return EXIT_FAILED
    shutil.rmtree(ROUTES_DIR, ignore_errors=True)
    ROUTES_DIR.mkdir(parents=True)
    with ThreadPoolExecutor(max_workers=len(ROUTES)) as pool:
        errors = list(pool.map(lambda route: play_route(options.sdk, options.start, route), ROUTES))
    for route, error in zip(ROUTES, errors, strict=True):
        print(f"percurso {route}: {error or 'chegou ao fim'}")
    return EXIT_FAILED if any(errors) else EXIT_OK


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
