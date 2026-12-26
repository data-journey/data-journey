"""QA Gate do Data Journey num comando só (seção 5 do AGENTS.md).

Etapas, em ordem:
  1. Espelhos `.claude/` x fonte `.agents/`
  2. Regras de arquitetura (`tools/repo_rules.py`)
  3. Cobertura de tradução EN/JA (`tools/translation_check.py`)
  4. Coerência do OpenSpec + Stage Gates (`tools/openspec_check.py`)
  5. Processo de game dev: MoSCoW, riscos e lista do agente auditor (`tools/process_check.py`)
  6. Ruff: lint + complexidade do Python (`pyproject.toml`; instalar com `pip install -r requirements-dev.txt`)
  7. Testes unitários (`python -m unittest discover -s tests`)
  8. `renpy lint` — SDK vindo de `--sdk`, da variável `RENPY_SDK` ou do `env.RENPY_SDK` em
     `.claude/settings.local.json` (local, fora do git); sem SDK a etapa é "pulada", nunca "aprovada"

Uso:
    python tools/qa_gate.py           # gate completo
    python tools/qa_gate.py --fast    # sem o lint (pre-commit)
    python tools/qa_gate.py --sdk C:/caminho/renpy-8.6.2-sdk
Saída: 0 = aprovado, 1 = reprovado.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import openspec_check
import process_check
import repo_rules
import sync_agent_mirrors
import translation_check
from qa_common import REPO_ROOT, CheckResult

SDK_ENV_VAR = "RENPY_SDK"
LOCAL_SETTINGS_PATH = Path(".claude") / "settings.local.json"
SETTINGS_ENV_KEY = "env"
LINT_TIMEOUT_SECONDS = 600
LINT_HEADER = "lint report"
SKIPPED_TESTS_PATTERN = re.compile(r"skipped=(\d+)")
LINT_ISSUE_PATTERN = re.compile(r"^\S+\.rpy:\d+")
WINDOWS_LAUNCHER = "renpy.exe"
POSIX_LAUNCHER = "renpy.sh"
EXIT_PASSED = 0
EXIT_FAILED = 1
STATUS_PASSED = "OK"
STATUS_FAILED = "FALHOU"
STATUS_SKIPPED = "PULADO"


def renpy_launcher(sdk_dir):
    """Executável do SDK para o sistema atual."""
    return Path(sdk_dir) / (WINDOWS_LAUNCHER if os.name == "nt" else POSIX_LAUNCHER)


def sdk_from_local_settings(repo_root):
    """`env.RENPY_SDK` de `.claude/settings.local.json`; None se o arquivo faltar ou for inválido."""
    try:
        settings = json.loads((Path(repo_root) / LOCAL_SETTINGS_PATH).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    env = settings.get(SETTINGS_ENV_KEY) if isinstance(settings, dict) else None
    return env.get(SDK_ENV_VAR) if isinstance(env, dict) else None


def resolve_sdk_dir(repo_root, environ):
    """Pasta do SDK: variável de ambiente `RENPY_SDK` primeiro, depois `.claude/settings.local.json`."""
    return environ.get(SDK_ENV_VAR) or sdk_from_local_settings(repo_root)


def parse_lint_output(output):
    """Erros do relatório do `renpy lint` (linhas `arquivo.rpy:N ...`); sem cabeçalho = lint não rodou."""
    if LINT_HEADER not in output:
        return ["o lint não gerou relatório:\n" + output.strip()]
    return [line.strip() for line in output.splitlines() if LINT_ISSUE_PATTERN.match(line.strip())]


def check_mirrors(_repo_root):
    expected = sync_agent_mirrors.build_expected_mirrors()
    stale = sync_agent_mirrors.find_out_of_sync(expected) + sync_agent_mirrors.find_orphan_mirrors(expected)
    hint = "rode: python tools/sync_agent_mirrors.py"
    return CheckResult([f"{path.relative_to(REPO_ROOT).as_posix()} fora de sincronia ({hint})" for path in stale], [])


DEV_TOOLS_INSTALL_HINT = "instale as ferramentas de dev: python -m pip install -r requirements-dev.txt"
RUFF_MISSING_MARKER = "No module named ruff"
RUFF_SUMMARY_PREFIXES = ("Found ", "[*] ", "No fixes available")


def check_ruff(repo_root):
    """Ruff com a configuração de `pyproject.toml` (estilo, bugs comuns, números mágicos e complexidade)."""
    completed = subprocess.run(
        [sys.executable, "-m", "ruff", "check", "--output-format", "concise", "."],
        check=False,
        cwd=repo_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if completed.returncode == 0:
        return CheckResult([], [])
    if RUFF_MISSING_MARKER in completed.stderr:
        return CheckResult([f"ruff não instalado ({DEV_TOOLS_INSTALL_HINT})"], [])
    issues = [line for line in completed.stdout.splitlines() if line and not line.startswith(RUFF_SUMMARY_PREFIXES)]
    return CheckResult(issues or [completed.stderr.strip()], [])


def skipped_tests_warning(unittest_output):
    """Aviso com o total de testes pulados (hoje, só os glifos sem `fonttools`); lista vazia se não houve."""
    skipped = SKIPPED_TESTS_PATTERN.search(unittest_output)
    return [f"{skipped.group(1)} teste(s) pulado(s): {DEV_TOOLS_INSTALL_HINT}"] if skipped else []


def check_unit_tests(repo_root):
    completed = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        check=False,
        cwd=repo_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if completed.returncode == 0:
        return CheckResult([], skipped_tests_warning(completed.stderr))
    return CheckResult([completed.stderr.strip() or completed.stdout.strip()], [])


def check_lint(repo_root, sdk_dir):
    launcher = renpy_launcher(sdk_dir)
    if not launcher.is_file():
        return CheckResult([f"SDK sem {launcher.name}: {sdk_dir}"], [])
    completed = subprocess.run(
        [str(launcher), str(repo_root), "lint"],
        check=False,
        cwd=sdk_dir,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=LINT_TIMEOUT_SECONDS,
    )
    return CheckResult(parse_lint_output(completed.stdout + completed.stderr), [])


def run_gate(repo_root, sdk_dir, fast):
    """Roda as etapas e imprime o relatório. Devolve True se o gate passou."""
    steps = [
        ("Espelhos .claude/ x .agents/", check_mirrors),
        ("Regras de arquitetura", repo_rules.check),
        ("Tradução EN/JA", translation_check.check),
        ("OpenSpec + Stage Gates", openspec_check.check),
        ("Processo (MoSCoW, riscos, auditor)", process_check.check),
        ("Ruff (lint + complexidade)", check_ruff),
        ("Testes unitários", check_unit_tests),
    ]
    passed = True
    for title, step in steps:
        passed = _report(title, step(repo_root)) and passed
    if fast:
        print(f"[{STATUS_SKIPPED}] renpy lint (modo --fast)")
    elif not sdk_dir:
        print(f"[{STATUS_SKIPPED}] renpy lint: defina {SDK_ENV_VAR}, use --sdk ou {LOCAL_SETTINGS_PATH.as_posix()}")
    else:
        passed = _report("renpy lint", check_lint(repo_root, sdk_dir)) and passed
    print("\nQA Gate:", "APROVADO" if passed else "REPROVADO")
    return passed


def _report(title, result):
    print(f"[{STATUS_FAILED if result.errors else STATUS_PASSED}] {title}")
    for error in result.errors:
        print(f"    ERRO  {error}")
    for warning in result.warnings:
        print(f"    AVISO {warning}")
    return not result.errors


def main(arguments=None):
    parser = argparse.ArgumentParser(description="QA Gate do Data Journey")
    parser.add_argument("--fast", action="store_true", help="pula o renpy lint")
    parser.add_argument(
        "--sdk",
        default=resolve_sdk_dir(REPO_ROOT, os.environ),
        help=f"pasta do Ren'Py SDK (padrão: ${SDK_ENV_VAR} ou {LOCAL_SETTINGS_PATH.as_posix()})",
    )
    options = parser.parse_args(arguments)
    return EXIT_PASSED if run_gate(REPO_ROOT, options.sdk, options.fast) else EXIT_FAILED


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
