"""Processo de game dev que a máquina consegue cobrar: MoSCoW, riscos e a lista fixa do agente auditor.

Regras:
1. MoSCoW (`game-concept`): toda linha tem situação válida; "Entregue" cita um caminho que existe;
   Must/Should pendente vira aviso no QA Gate, para nunca sumir da vista.
2. Riscos (`game-concept`): todo risco tem dono, momento de checagem e situação.
3. Assets (`manga-assets-pipeline`): todo item diz se é Final, Placeholder ou Falta.
4. Agente `game-process-auditor`: os ids da lista são únicos e cobrem todas as áreas obrigatórias.

Uso direto (confere o relatório do auditor): `python tools/process_check.py --report <arquivo.md>`
sai com 0 só se todo id da lista foi respondido com OK, FALHA ou NÃO VERIFICADO, e com evidência.
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from qa_common import REPO_ROOT, CheckResult, read_text

CONCEPT_FILE = "openspec/specs/game-concept/spec.md"
AUDITOR_FILE = ".agents/agents/game-process-auditor.md"
MOSCOW_HEADER = "| Feature / Elemento |"
ART_FILE = "openspec/specs/manga-assets-pipeline/spec.md"
ART_HEADER = "| Categoria | Arquivo Final"
ART_STATE_COLUMN = "Estado"
VALID_ART_STATES = ("Final", "Placeholder", "Falta")
RISK_HEADER = "| Risco Identificado |"
PRIORITY_COLUMN = "Prioridade"
STATUS_COLUMN = "Situação"
RISK_OWNER_COLUMNS = ("Dono", "Quando checar", "Situação")

STATUS_DELIVERED = "Entregue"
STATUS_PENDING = "Pendente"
STATUS_OUT = "Fora do marco"
VALID_STATUSES = (STATUS_DELIVERED, STATUS_PENDING, STATUS_OUT)
WATCHED_PRIORITIES = ("Must Have", "Should Have")

REQUIRED_AREAS = ("CON", "MOS", "GAT", "NIV", "NAR", "UIX", "ART", "SOM", "COD", "RIS", "PLA", "PUB")
VERDICTS = ("OK", "FALHA", "NÃO VERIFICADO")
EXIT_OK = 0
EXIT_FAILED = 1

ITEM_PATTERN = re.compile(r"^\| ([A-Z]{3}-\d{2}) \|", re.M)
PATH_PATTERN = re.compile(r"`([^`\s]+/[^`\s]*)`")


def table_rows(text, header_start):
    """Linhas de uma tabela Markdown como dicts {coluna: célula}; lista vazia se ela não existe."""
    lines = text.splitlines()
    start = next((index for index, line in enumerate(lines) if line.startswith(header_start)), None)
    if start is None:
        return []
    columns = split_cells(lines[start])
    rows = []
    for line in lines[start + 2 :]:
        if not line.startswith("|"):
            break
        cells = split_cells(line)
        rows.append(dict(zip(columns, cells + [""] * (len(columns) - len(cells)), strict=False)))
    return rows


def split_cells(line):
    """Células de uma linha de tabela, sem espaços nas pontas."""
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def moscow_problems(rows, path_exists):
    """(erros, avisos) da tabela MoSCoW."""
    if not rows:
        return ["tabela MoSCoW não encontrada"], []
    errors, warnings = [], []
    for row in rows:
        feature = next(iter(row.values()))
        status = row.get(STATUS_COLUMN, "")
        if not status.startswith(VALID_STATUSES):
            errors.append(f"MoSCoW sem situação válida ({', '.join(VALID_STATUSES)}): {feature}")
            continue
        if status.startswith(STATUS_DELIVERED):
            paths = PATH_PATTERN.findall(status)
            if not paths:
                errors.append(f"MoSCoW entregue sem caminho de prova: {feature}")
            errors += [f"MoSCoW aponta para caminho inexistente: {path}" for path in paths if not path_exists(path)]
        elif status.startswith(STATUS_PENDING) and any(name in row[PRIORITY_COLUMN] for name in WATCHED_PRIORITIES):
            warnings.append(f"MoSCoW pendente ({row[PRIORITY_COLUMN].strip('*')}): {feature}")
    return errors, warnings


def risk_problems(rows):
    """Riscos sem dono ou sem momento de checagem."""
    if not rows:
        return ["registro de riscos não encontrado"]
    return [
        f"risco sem '{column}': {next(iter(row.values()))}"
        for row in rows
        for column in RISK_OWNER_COLUMNS
        if not row.get(column)
    ]


def art_problems(rows):
    """Itens do inventário de arte e som sem estado válido."""
    if not rows:
        return ["inventário de assets não encontrado"]
    return [
        f"asset sem estado válido ({', '.join(VALID_ART_STATES)}): {next(iter(row.values()))}"
        for row in rows
        if not row.get(ART_STATE_COLUMN, "").startswith(VALID_ART_STATES)
    ]


def checklist_ids(auditor_text):
    """Ids da lista fixa do auditor, na ordem do arquivo."""
    return ITEM_PATTERN.findall(auditor_text)


def checklist_problems(ids):
    """Ids repetidos e áreas obrigatórias sem nenhum item."""
    repeated = [f"id repetido na lista do auditor: {item}" for item, count in Counter(ids).items() if count > 1]
    covered = {item.split("-")[0] for item in ids}
    return repeated + [f"lista do auditor sem a área {area}" for area in REQUIRED_AREAS if area not in covered]


def report_problems(report_text, ids):
    """O que falta no relatório do auditor: id sem resposta, veredito inválido ou resposta sem evidência."""
    answers = {}
    for line in report_text.splitlines():
        if ITEM_PATTERN.match(line):
            item, verdict, evidence = [*split_cells(line), "", ""][:3]
            answers[item] = (verdict.strip("*"), evidence)
    problems = [f"{item}: sem resposta" for item in ids if item not in answers]
    problems += [f"{item}: não está na lista do auditor" for item in answers if item not in ids]
    for item, (verdict, evidence) in answers.items():
        if verdict not in VERDICTS:
            problems.append(f"{item}: veredito inválido '{verdict}' (use {', '.join(VERDICTS)})")
        if not evidence:
            problems.append(f"{item}: sem evidência ou motivo")
    return problems


def check(repo_root):
    """Aplica as regras de processo ao repositório."""
    root = Path(repo_root)
    concept = read_text(root / CONCEPT_FILE)
    errors, warnings = moscow_problems(table_rows(concept, MOSCOW_HEADER), lambda path: (root / path).exists())
    errors += risk_problems(table_rows(concept, RISK_HEADER))
    errors += art_problems(table_rows(read_text(root / ART_FILE), ART_HEADER))
    errors += checklist_problems(checklist_ids(read_text(root / AUDITOR_FILE)))
    return CheckResult(errors, warnings)


def main(arguments=None):
    """Confere se um relatório do auditor respondeu a lista inteira."""
    parser = argparse.ArgumentParser(description="Confere o relatório do agente game-process-auditor.")
    parser.add_argument("--report", metavar="ARQUIVO", required=True, help="relatório em Markdown")
    report = parser.parse_args(arguments).report
    ids = checklist_ids(read_text(REPO_ROOT / AUDITOR_FILE))
    problems = report_problems(read_text(report), ids)
    for problem in problems:
        print(f"  - {problem}")
    print(f"Relatório {'INCOMPLETO' if problems else 'completo'}: {len(ids)} itens na lista")
    return EXIT_FAILED if problems else EXIT_OK


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
