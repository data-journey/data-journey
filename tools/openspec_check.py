"""Coerência do fluxo OpenSpec + Stage Gates (camada 3, piloto em `fix-ch00-session1-gaps`).

Regras:
1. Toda mudança ativa em `openspec/changes/<c>/` tem `proposal.md` e `tasks.md`.
2. Em `tasks.md`, nada da seção cujo título começa com "Fechamento" é marcado enquanto houver tarefa aberta antes dela
   (seções com "Backlog" no título ficam de fora).
3. Mudança arquivada não tem tarefa aberta.
4. `gate.md` (quando existe): declara a fase atual (1–6); todo critério marcado tem evidência,
   e caminhos citados na evidência existem; com Fechamento iniciado ou mudança arquivada,
   todos os critérios estão marcados.
"""

import re
from pathlib import Path

from qa_common import CheckResult, read_text, relative

CHANGES_DIR = "openspec/changes"
ARCHIVE_DIR_NAME = "archive"
REQUIRED_CHANGE_FILES = ("proposal.md", "tasks.md")
TASKS_FILE = "tasks.md"
GATE_FILE = "gate.md"
CLOSING_SECTION = "Fechamento"
EXEMPT_SECTION_MARKER = "Backlog"
FIRST_STAGE = 1
LAST_STAGE = 6

SECTION_PATTERN = re.compile(r"^##\s+(.+?)\s*$")
TASK_PATTERN = re.compile(r"^\s*- \[( |x|X)\]\s+(.*)$")
STAGE_PATTERN = re.compile(r"^\*\*Fase atual:\*\*\s*(\d+)", re.M)
EVIDENCE_PATTERN = re.compile(r"evid[eê]ncia:\s*(.*)$", re.I)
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
    if archived:
        errors += [
            f"{name}/{TASKS_FILE}: mudança arquivada com tarefa aberta: {text}" for _, done, text in tasks if not done
        ]
    gate_path = change_dir / GATE_FILE
    if gate_path.is_file():
        closing = archived or closing_started(tasks)

        def exists(path):
            return (Path(repo_root) / path).exists()

        errors += [f"{name}/{GATE_FILE}: {problem}" for problem in gate_problems(read_text(gate_path), closing, exists)]


def check(repo_root):
    """Valida todas as mudanças ativas e arquivadas do OpenSpec."""
    errors = []
    changes_root = Path(repo_root) / CHANGES_DIR
    for change_dir in sorted(path for path in changes_root.iterdir() if path.is_dir()):
        if change_dir.name == ARCHIVE_DIR_NAME:
            for archived_dir in sorted(path for path in change_dir.iterdir() if path.is_dir()):
                _check_change(archived_dir, True, repo_root, errors)
            continue
        _check_change(change_dir, False, repo_root, errors)
    return CheckResult(errors, [])
