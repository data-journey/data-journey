"""Gera os espelhos do Claude Code a partir da fonte única em `.agents/`.

Fonte da verdade (editar só aqui):
    .agents/skills/<nome>/SKILL.md   -> espelho .claude/skills/<nome>/SKILL.md
    .agents/agents/<nome>.md         -> espelho .claude/agents/<nome>.md

Cada espelho copia o frontmatter da fonte byte a byte (name, description, tools...)
e tem um corpo fixo que manda ler a fonte. Assim o texto existe em um só lugar.

Uso:
    python tools/sync_agent_mirrors.py           # regrava os espelhos
    python tools/sync_agent_mirrors.py --check   # só verifica (exit 1 se divergir)
"""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_ROOT = REPO_ROOT / ".agents"
MIRROR_ROOT = REPO_ROOT / ".claude"
SKILLS_DIR = "skills"
AGENTS_DIR = "agents"
SKILL_FILE = "SKILL.md"
FRONTMATTER_FENCE = "---"
CHECK_FLAG = "--check"
EXIT_OK = 0
EXIT_OUT_OF_SYNC = 1

SKILL_MIRROR_BODY = """
# {name} (espelho gerado — não edite)

Esta skill vive em `.agents/skills/{name}/` (fonte única, compartilhada com outros agentes).

1. Leia agora `.agents/skills/{name}/SKILL.md` por completo e siga-o como se fosse este arquivo.
2. Os links relativos `./references/...` dele apontam para `.agents/skills/{name}/references/`.
3. Para mudar esta skill, edite a fonte e rode `python tools/sync_agent_mirrors.py`.
"""

AGENT_MIRROR_BODY = """
<!-- Espelho gerado por tools/sync_agent_mirrors.py — não edite. Fonte: .agents/agents/{name}.md -->

As suas instruções completas vivem em `.agents/agents/{name}.md` (fonte única, compartilhada com outros agentes).

1. Antes de qualquer outra ação, leia `.agents/agents/{name}.md` por completo (ferramenta `Read`).
2. Siga o corpo daquele arquivo (tudo após o frontmatter) como se fosse este prompt.
3. Se o arquivo não puder ser lido, pare e informe isso ao agente principal em vez de improvisar.
"""


def read_frontmatter(markdown_path):
    """Devolve o bloco de frontmatter (com as cercas `---`) de um arquivo Markdown.

    Levanta ValueError se o arquivo não começar com um frontmatter fechado.
    """
    lines = markdown_path.read_text(encoding="utf-8").splitlines(keepends=True)
    if not lines or lines[0].strip() != FRONTMATTER_FENCE:
        raise ValueError(f"{markdown_path}: sem frontmatter")
    for index in range(1, len(lines)):
        if lines[index].strip() == FRONTMATTER_FENCE:
            return "".join(lines[: index + 1])
    raise ValueError(f"{markdown_path}: frontmatter não fechado")


def build_expected_mirrors():
    """Mapeia cada caminho de espelho para o conteúdo que ele deve ter."""
    expected = {}
    for skill_dir in sorted((SOURCE_ROOT / SKILLS_DIR).iterdir()):
        source_file = skill_dir / SKILL_FILE
        if not source_file.is_file():
            continue
        mirror_file = MIRROR_ROOT / SKILLS_DIR / skill_dir.name / SKILL_FILE
        expected[mirror_file] = read_frontmatter(source_file) + SKILL_MIRROR_BODY.format(name=skill_dir.name)
    for agent_file in sorted((SOURCE_ROOT / AGENTS_DIR).glob("*.md")):
        mirror_file = MIRROR_ROOT / AGENTS_DIR / agent_file.name
        expected[mirror_file] = read_frontmatter(agent_file) + AGENT_MIRROR_BODY.format(name=agent_file.stem)
    return expected


def find_orphan_mirrors(expected):
    """Espelhos em `.claude/` que não têm mais fonte em `.agents/`."""
    existing = set((MIRROR_ROOT / SKILLS_DIR).glob(f"*/{SKILL_FILE}"))
    existing |= set((MIRROR_ROOT / AGENTS_DIR).glob("*.md"))
    return sorted(existing - set(expected))


def find_out_of_sync(expected):
    """Espelhos ausentes ou com conteúdo diferente do esperado."""
    return [
        path for path, content in expected.items() if not path.is_file() or path.read_text(encoding="utf-8") != content
    ]


def write_mirrors(expected, orphans):
    """Regrava todos os espelhos e apaga os órfãos."""
    for path, content in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    for orphan in orphans:
        orphan.unlink()


def main(arguments):
    expected = build_expected_mirrors()
    orphans = find_orphan_mirrors(expected)
    if CHECK_FLAG not in arguments:
        write_mirrors(expected, orphans)
        print(f"{len(expected)} espelhos gerados, {len(orphans)} órfãos removidos.")
        return EXIT_OK
    problems = find_out_of_sync(expected) + orphans
    for path in problems:
        print(f"fora de sincronia: {path.relative_to(REPO_ROOT)}")
    return EXIT_OUT_OF_SYNC if problems else EXIT_OK


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
