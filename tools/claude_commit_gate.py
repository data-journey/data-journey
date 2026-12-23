"""Hook PreToolUse do Claude Code (`.claude/settings.json`): QA Gate antes de commit feito por agentes.

Lê o JSON do hook no stdin e olha `tool_input.command`:
- `git commit`  -> roda `tools/qa_gate.py` (completo se houver `RENPY_SDK`, senão `--fast`);
                   reprovado = exit 2 (o Claude Code bloqueia o comando e mostra o motivo).
- `git push` para `main`/`develop` (explícito ou a partir delas) -> exit 2.
- Qualquer outro comando -> exit 0, sem custo.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import git_policy
import qa_gate
from qa_common import REPO_ROOT

ACTION_NONE = "none"
ACTION_RUN_GATE = "run_gate"
ACTION_BLOCK_PUSH = "block_push"
EXIT_ALLOW = 0
EXIT_BLOCK = 2
PUSH_REFSPEC_MIN_ARGUMENTS = 2  # `git push <remoto> <refspec>`

## `git` só conta na posição de comando (início de linha ou após ; & | ( ), com opções globais
## como `-C pasta`; texto citado em heredoc/strings não dispara o hook.
GIT_COMMAND_PREFIX = r"(?:^|[;&|(])\s*git(?:\s+-[cC]\s+\S+|\s+--?[\w-]+(?:=\S+)?)*\s+"
GIT_COMMIT_PATTERN = re.compile(GIT_COMMAND_PREFIX + r"commit\b", re.M)
GIT_PUSH_PATTERN = re.compile(GIT_COMMAND_PREFIX + r"push\b([^;&|\n]*)", re.M)


def decide(command, current_branch):
    """Ação do hook para um comando de shell, dada a branch atual."""
    push = GIT_PUSH_PATTERN.search(command)
    if push:
        arguments = push.group(1).split()
        targets_protected = any(arg.split(":")[-1] in git_policy.PROTECTED_BRANCHES for arg in arguments)
        has_refspec = len([arg for arg in arguments if not arg.startswith("-")]) >= PUSH_REFSPEC_MIN_ARGUMENTS
        if targets_protected or (not has_refspec and current_branch in git_policy.PROTECTED_BRANCHES):
            return ACTION_BLOCK_PUSH
    if GIT_COMMIT_PATTERN.search(command):
        return ACTION_RUN_GATE
    return ACTION_NONE


def _current_branch():
    completed = subprocess.run(
        ["git", "branch", "--show-current"], check=False, cwd=REPO_ROOT, capture_output=True, text=True
    )
    return completed.stdout.strip()


def main(stdin_text):
    try:
        command = json.loads(stdin_text).get("tool_input", {}).get("command", "")
    except (ValueError, AttributeError):
        return EXIT_ALLOW
    action = decide(command, _current_branch())
    if action == ACTION_BLOCK_PUSH:
        print(
            "git-policy: push direto em main/develop bloqueado. Use uma branch <tipo>/<descricao> e abra um PR.",
            file=sys.stderr,
        )
        return EXIT_BLOCK
    if action == ACTION_RUN_GATE:
        sdk = os.environ.get(qa_gate.SDK_ENV_VAR)
        gate = [sys.executable, str(REPO_ROOT / "tools" / "qa_gate.py")] + ([] if sdk else ["--fast"])
        completed = subprocess.run(
            gate, check=False, cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace"
        )
        if completed.returncode != 0:
            print("QA Gate reprovado; commit bloqueado.\n" + completed.stdout[-4000:], file=sys.stderr)
            return EXIT_BLOCK
    return EXIT_ALLOW


if __name__ == "__main__":
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.stdin.read()))
