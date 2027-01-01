"""Gera o bundle distribuível do Data Journey com o Ren'Py SDK (local ou no CI).

Passos:
  1. QA Gate completo (`tools/qa_gate.py` com lint), a não ser que `--skip-gate` (o CI já rodou o gate antes)
  2. `renpy launcher distribute <projeto> --destination dist/ --package <pacote> --no-update`

Uso:
    python tools/build_bundle.py                     # pacote "pc" (Windows + Linux) em dist/
    python tools/build_bundle.py --package mac
    python tools/build_bundle.py --sdk C:/renpy-8.6.2-sdk --destination C:/builds
Os arquivos que entram/saem do bundle são definidos por `build.classify` em `game/options.rpy`.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import qa_gate
from qa_common import REPO_ROOT

DEFAULT_PACKAGE = "pc"
PACKAGES = ("pc", "win", "linux", "mac", "market")
DEFAULT_DESTINATION = REPO_ROOT / "dist"
DISTRIBUTE_TIMEOUT_SECONDS = 1800
OPTIONS_FILE = "game/options.rpy"
VERSION_PATTERN = re.compile(r'^define config\.version = "([^"]+)"', re.M)
CI_TAG_VAR = "GITHUB_REF_NAME"
EXIT_OK = 0
EXIT_FAILED = 1


def distribute_command(sdk_dir, project_dir, destination, package):
    """Linha de comando do `distribute` do launcher do Ren'Py (testável sem rodar o SDK)."""
    return [
        str(qa_gate.renpy_launcher(sdk_dir)),
        "launcher",
        "distribute",
        str(project_dir),
        "--destination",
        str(destination),
        "--package",
        package,
        "--no-update",
    ]


def built_packages(destination, package):
    """Arquivos gerados para o pacote (ex.: `DataJourney-0.1.0-alpha-mac.zip`)."""
    return sorted(path for path in Path(destination).iterdir() if f"-{package}" in path.name)


def version_tag_warning(version, tags):
    """Aviso quando a versão do jogo já saiu: dois pacotes diferentes teriam o mesmo nome. None se é nova."""
    tag = f"v{version}"
    if tag not in tags:
        return None
    return f"AVISO: a versão {version} já tem a tag {tag}. Suba `config.version` em game/options.rpy antes de publicar."


def warn_if_version_was_released():
    """Lê a versão do jogo e as tags do git. Sem git, ou no release da própria tag no CI, não há o que avisar."""
    if shutil.which("git") is None:
        return
    options_text = (REPO_ROOT / OPTIONS_FILE).read_text(encoding="utf-8")
    version = VERSION_PATTERN.search(options_text).group(1)
    listed = subprocess.run(["git", "tag"], check=False, cwd=REPO_ROOT, capture_output=True, text=True)
    warning = version_tag_warning(version, listed.stdout.split())
    if warning and os.environ.get(CI_TAG_VAR) != f"v{version}":
        print(warning, file=sys.stderr)


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Gera o bundle do Data Journey")
    parser.add_argument(
        "--sdk",
        default=os.environ.get(qa_gate.SDK_ENV_VAR),
        help=f"pasta do Ren'Py SDK (padrão: ${qa_gate.SDK_ENV_VAR})",
    )
    parser.add_argument("--package", default=DEFAULT_PACKAGE, choices=PACKAGES)
    parser.add_argument("--destination", default=str(DEFAULT_DESTINATION))
    parser.add_argument(
        "--skip-gate", action="store_true", help="não roda o QA Gate antes (use só no CI, depois do job de QA)"
    )
    options = parser.parse_args(arguments)

    if not options.sdk:
        print(f"Defina {qa_gate.SDK_ENV_VAR} ou passe --sdk com a pasta do Ren'Py SDK.", file=sys.stderr)
        return EXIT_FAILED
    if not options.skip_gate and not qa_gate.run_gate(REPO_ROOT, options.sdk, fast=False):
        print("Bundle cancelado: QA Gate reprovado.", file=sys.stderr)
        return EXIT_FAILED

    warn_if_version_was_released()
    # o launcher roda com cwd no SDK: um destino relativo iria parar dentro do SDK
    destination = Path(options.destination).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    command = distribute_command(options.sdk, REPO_ROOT, destination, options.package)
    print("Gerando bundle:", " ".join(command))
    completed = subprocess.run(command, check=False, cwd=options.sdk, timeout=DISTRIBUTE_TIMEOUT_SECONDS)
    if completed.returncode != EXIT_OK:
        print(f"distribute falhou (código {completed.returncode}).", file=sys.stderr)
        return EXIT_FAILED
    artifacts = built_packages(destination, options.package)
    if not artifacts:
        print(f"distribute terminou, mas nenhum pacote {options.package!r} apareceu em {destination}.", file=sys.stderr)
        return EXIT_FAILED
    for artifact in artifacts:
        print("  ->", artifact)
    return EXIT_OK


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
