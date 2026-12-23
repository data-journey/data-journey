"""Política de branches do Data Journey (o que o pre-commit não tem pronto).

Fluxo:
    main      <- só recebe PR vindo de `develop` (release) ou de `fix/*` (hotfix)
    develop   <- recebe PR das branches de trabalho
    feat/<x>, fix/<x>, chore/<x>, docs/<x>   <- branches de trabalho (criadas a partir de develop)
Ninguém dá push direto em `main` nem em `develop`.

As mensagens de commit (Conventional Commits) são checadas pelo hook pronto
`conventional-pre-commit` em `.pre-commit-config.yaml`; a lista de tipos de lá precisa
ser igual a `ALLOWED_TYPES` (o teste `tests/test_git_policy.py` garante).

Uso (hooks locais do pre-commit e CI):
    python tools/git_policy.py branch <nome>
    python tools/git_policy.py current-branch   # nome da branch atual (commit em main/develop: no-commit-to-branch)
    python tools/git_policy.py pr <branch-origem> <branch-destino>
    python tools/git_policy.py pre-push      # lê PRE_COMMIT_REMOTE_BRANCH (definida pelo pre-commit)
Saída: 0 = ok, 1 = violação.
"""

import os
import re
import subprocess
import sys

ALLOWED_TYPES = ("feat", "fix", "chore", "docs")
MAIN_BRANCH = "main"
DEVELOP_BRANCH = "develop"
PROTECTED_BRANCHES = (MAIN_BRANCH, DEVELOP_BRANCH)
HOTFIX_PREFIX = "fix/"
MAIN_ALLOWED_SOURCES = (DEVELOP_BRANCH,)
PR_ARGUMENTS = 2  # origem, destino
BRANCH_REF_PREFIX = "refs/heads/"
REMOTE_BRANCH_ENV = "PRE_COMMIT_REMOTE_BRANCH"
EXIT_OK = 0
EXIT_VIOLATION = 1

_TYPES = "|".join(ALLOWED_TYPES)
WORK_BRANCH_PATTERN = re.compile(rf"^({_TYPES})/[a-z0-9][a-z0-9._-]*(/[a-z0-9._-]+)*$")


def branch_name_problems(branch):
    """Problemas do nome da branch; `main`/`develop` e `<tipo>/<descricao-kebab>` são aceitos."""
    if branch in PROTECTED_BRANCHES or WORK_BRANCH_PATTERN.match(branch):
        return []
    allowed = ", ".join(f"{branch_type}/<descricao>" for branch_type in ALLOWED_TYPES)
    return [f"branch {branch!r} fora do padrão: use {allowed} (minúsculas, sem espaços)"]


def pull_request_problems(source, target):
    """Regras de destino do PR: `main` só aceita `develop` ou hotfix `fix/*`; `develop` aceita branches de trabalho."""
    problems = branch_name_problems(source)
    if target == MAIN_BRANCH and source not in MAIN_ALLOWED_SOURCES and not source.startswith(HOTFIX_PREFIX):
        problems.append(
            f"PR para {MAIN_BRANCH} só pode vir de {DEVELOP_BRANCH} ou de {HOTFIX_PREFIX}*: veio de {source!r}"
        )
    if target not in PROTECTED_BRANCHES:
        problems.append(f"PR deve mirar {DEVELOP_BRANCH} (ou {MAIN_BRANCH} para release/hotfix): mirou {target!r}")
    return problems


def pre_push_problems(remote_ref):
    """Bloqueia push direto em branch protegida e push de branch com nome fora do padrão.

    `remote_ref` é a ref de destino (`refs/heads/<branch>`); tags e refs vazias passam.
    """
    if not remote_ref.startswith(BRANCH_REF_PREFIX):
        return []
    branch = remote_ref[len(BRANCH_REF_PREFIX) :]
    if branch in PROTECTED_BRANCHES:
        return [f"push direto em {branch!r} bloqueado: crie uma branch <tipo>/<descricao> e abra um PR"]
    return branch_name_problems(branch)


def current_branch():
    completed = subprocess.run(
        ["git", "symbolic-ref", "--quiet", "--short", "HEAD"], check=False, capture_output=True, text=True
    )
    return completed.stdout.strip()


def _report(problems):
    for problem in problems:
        print(f"git-policy: {problem}", file=sys.stderr)
    return EXIT_VIOLATION if problems else EXIT_OK


def main(arguments, environ=None):
    environ = os.environ if environ is None else environ
    command, values = (arguments[0], arguments[1:]) if arguments else ("", [])
    if command == "branch" and len(values) == 1:
        return _report(branch_name_problems(values[0]))
    if command == "current-branch" and not values:
        return _report(branch_name_problems(current_branch()) if current_branch() else [])
    if command == "pr" and len(values) == PR_ARGUMENTS:
        return _report(pull_request_problems(values[0], values[1]))
    if command == "pre-push" and not values:
        return _report(pre_push_problems(environ.get(REMOTE_BRANCH_ENV, "")))
    print(__doc__, file=sys.stderr)
    return EXIT_VIOLATION


if __name__ == "__main__":
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
