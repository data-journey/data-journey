"""Coerência do fluxo OpenSpec + Stage Gates (camada 3, piloto em `fix-ch00-session1-gaps`).

Regras:
1. Toda mudança ativa em `openspec/changes/<c>/` tem `proposal.md`, `tasks.md` e `gate.md`.
2. Em `tasks.md`, nada da seção cujo título começa com "Fechamento" é marcado enquanto houver tarefa aberta antes dela
   (seções com "Backlog" no título ficam de fora).
3. Mudança arquivada não tem tarefa aberta.
4. `gate.md`: declara a fase atual (1–6); todo critério marcado tem evidência,
   e caminhos citados na evidência existem; com Fechamento iniciado ou mudança arquivada,
   todos os critérios estão marcados.
5. Tarefa aberta de mudança ativa diz quem faz: `(dono: criador)`, `(dono: agente)`...

Uso direto (trava de publicação do CI): `python tools/openspec_check.py --gate-closed <mudança>`
sai com 0 só se o `gate.md` da mudança (ativa ou arquivada) estiver fechado.
"""

import argparse
import re
import sys
from pathlib import Path

from qa_common import REPO_ROOT, CheckResult, read_text, relative

CHANGES_DIR = "openspec/changes"
ARCHIVE_DIR_NAME = "archive"
TASKS_FILE = "tasks.md"
GATE_FILE = "gate.md"
REQUIRED_CHANGE_FILES = ("proposal.md", TASKS_FILE, GATE_FILE)
CLOSING_SECTION = "Fechamento"
EXEMPT_SECTION_MARKER = "Backlog"
FIRST_STAGE = 1
LAST_STAGE = 6
EXIT_GATE_CLOSED = 0
EXIT_GATE_OPEN = 1

SECTION_PATTERN = re.compile(r"^##\s+(.+?)\s*$")
TASK_PATTERN = re.compile(r"^\s*- \[( |x|X)\]\s+(.*)$")
STAGE_PATTERN = re.compile(r"^\*\*Fase atual:\*\*\s*(\d+)", re.M)
EVIDENCE_PATTERN = re.compile(r"evid[eê]ncia:\s*(.*)$", re.I)
OWNER_PATTERN = re.compile(r"\(dono: [^)]+\)")
PATH_IN_BACKTICKS_PATTERN = re.compile(r"`([^`\s]+/[^`\s]+)`")


def parse_tasks(text):
    """Lista de (seção, marcada, texto) para cada checkbox de um Markdown."""
    tasks, section = [], ""
    for line in text.splitlines():
        heading = SECTION_PATTERN.match(line)
        if heading:
            section = heading.group(1)
            continue
        task = TASK_PATTERN.match(line)
        if task:
            tasks.append((section, task.group(1) != " ", task.group(2)))
    return tasks


def is_closing_section(section):
    """Seção de encerramento da mudança (título começa com "Fechamento")."""
    return section.startswith(CLOSING_SECTION)


def tasks_without_owner(tasks):
    """Tarefas abertas sem `(dono: ...)`: o que não é de ninguém fica para trás."""
    return [text for _, done, text in tasks if not done and not OWNER_PATTERN.search(text)]


def closing_started(tasks):
    """True se alguma tarefa da seção de Fechamento já foi marcada."""
    return any(done for section, done, _ in tasks if is_closing_section(section))


def premature_closing(tasks):
    """Tarefas abertas antes do Fechamento, se o Fechamento já começou (senão, lista vazia)."""
    if not closing_started(tasks):
        return []
    return [
        text
        for section, done, text in tasks
        if not done and not is_closing_section(section) and EXEMPT_SECTION_MARKER not in section
    ]


def gate_problems(text, closing, path_exists):
    """Problemas de um `gate.md`. `path_exists(caminho)` diz se um caminho do repositório existe."""
    problems = []
    stage = STAGE_PATTERN.search(text)
    if not stage or not FIRST_STAGE <= int(stage.group(1)) <= LAST_STAGE:
        problems.append(f"sem '**Fase atual:** N' válido ({FIRST_STAGE}–{LAST_STAGE})")
    for _, done, criterion in parse_tasks(text):
        evidence = EVIDENCE_PATTERN.search(criterion)
        evidence_text = evidence.group(1).strip() if evidence else ""
        if done and not evidence_text:
            problems.append(f"critério marcado sem evidência: {criterion}")
        problems += [
            f"evidência aponta para caminho inexistente: {path}"
            for path in PATH_IN_BACKTICKS_PATTERN.findall(evidence_text)
            if done and not path_exists(path)
        ]
        if closing and not done:
            problems.append(f"Fechamento/arquivo com critério de gate aberto: {criterion}")
    return problems


def open_gate_reasons(change_dir, repo_root):
    """Por que o gate da mudança ainda não está fechado (lista vazia = fechado). Na dúvida, está aberto."""
    gate_path = Path(change_dir) / GATE_FILE
    if not gate_path.is_file():
        return [f"{GATE_FILE} não encontrado em {Path(change_dir).name}"]
    text = read_text(gate_path)
    if not parse_tasks(text):
        return [f"{GATE_FILE} sem nenhum critério"]
    return gate_problems(text, True, lambda path: (Path(repo_root) / path).exists())


def gate_closed(change_dir, repo_root=REPO_ROOT):
    """True se o `gate.md` existe e todos os critérios estão marcados com evidência válida."""
    return not open_gate_reasons(change_dir, repo_root)


def find_change_dir(change_name, repo_root=REPO_ROOT):
    """Pasta da mudança: a ativa ou, se já foi arquivada, a do arquivo (com ou sem data na frente)."""
    changes_root = Path(repo_root) / CHANGES_DIR
    active = changes_root / change_name
    if active.is_dir():
        return active
    archived_name = re.compile(rf"(\d{{4}}-\d{{2}}-\d{{2}}-)?{re.escape(change_name)}")
    archived = sorted(
        path for path in (changes_root / ARCHIVE_DIR_NAME).glob("*") if archived_name.fullmatch(path.name)
    )
    return archived[-1] if archived else active


def _check_change(change_dir, archived, repo_root, errors):
    name = relative(change_dir, repo_root)
    if not archived:
        errors += [
            f"{name}: falta {required}" for required in REQUIRED_CHANGE_FILES if not (change_dir / required).is_file()
        ]
    tasks_path = change_dir / TASKS_FILE
    tasks = parse_tasks(read_text(tasks_path)) if tasks_path.is_file() else []
    errors += [
        f"{name}/{TASKS_FILE}: Fechamento marcado com tarefa aberta: {text}" for text in premature_closing(tasks)
    ]
    if not archived:
        errors += [f"{name}/{TASKS_FILE}: tarefa aberta sem dono: {text}" for text in tasks_without_owner(tasks)]
    else:
        errors += [
            f"{name}/{TASKS_FILE}: mudança arquivada com tarefa aberta: {text}" for _, done, text in tasks if not done
        ]
    gate_path = change_dir / GATE_FILE
    if gate_path.is_file():
        closing = archived or closing_started(tasks)

        def exists(path):
            return (Path(repo_root) / path).exists()

        errors += [f"{name}/{GATE_FILE}: {problem}" for problem in gate_problems(read_text(gate_path), closing, exists)]


def finished_change_warning(change_dir, repo_root):
    """Lista com o aviso de mudança ativa sem tarefa aberta (ela já pode ir para `archive/`), ou vazia."""
    tasks_path = change_dir / TASKS_FILE
    tasks = parse_tasks(read_text(tasks_path)) if tasks_path.is_file() else []
    if not tasks or any(not done for _, done, _ in tasks):
        return []
    return [f"{relative(change_dir, repo_root)}: sem tarefa aberta, mova para {CHANGES_DIR}/{ARCHIVE_DIR_NAME}/"]


def check(repo_root):
    """Valida todas as mudanças ativas e arquivadas do OpenSpec."""
    errors, warnings = [], []
    changes_root = Path(repo_root) / CHANGES_DIR
    for change_dir in sorted(path for path in changes_root.iterdir() if path.is_dir()):
        if change_dir.name == ARCHIVE_DIR_NAME:
            for archived_dir in sorted(path for path in change_dir.iterdir() if path.is_dir()):
                _check_change(archived_dir, True, repo_root, errors)
            continue
        _check_change(change_dir, False, repo_root, errors)
        warnings += finished_change_warning(change_dir, repo_root)
    return CheckResult(errors, warnings)


def main(arguments=None):
    """Diz se o Stage Gate de uma mudança está fechado (código de saída 0) ou aberto (1)."""
    parser = argparse.ArgumentParser(description="Consulta o Stage Gate de uma mudança do OpenSpec.")
    parser.add_argument("--gate-closed", metavar="MUDANÇA", required=True, help="nome da pasta em openspec/changes/")
    change_name = parser.parse_args(arguments).gate_closed
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    reasons = open_gate_reasons(find_change_dir(change_name), REPO_ROOT)
    if not reasons:
        print(f"Gate fechado: {change_name}")
        return EXIT_GATE_CLOSED
    print(f"Gate aberto: {change_name}")
    for reason in reasons:
        print(f"  - {reason}")
    return EXIT_GATE_OPEN


if __name__ == "__main__":
    sys.exit(main())
