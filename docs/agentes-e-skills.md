# Agentes e skills: quem pode ajudar

O projeto tem **agentes especialistas** (subagentes que fazem uma tarefa inteira e devolvem um relatório) e
**skills** (manuais de um domínio que um agente carrega antes de trabalhar).
Os dois vivem em `.agents/`; `.claude/` só tem espelhos gerados (`python tools/sync_agent_mirrors.py`).

Para usar no Claude Code, peça pelo nome. Exemplos:
- "use o `python-senior-reviewer` para revisar o diff desta branch"
- "chame o `narrative-designer` para revisar as falas do capítulo 0"
- "carregue a skill `challenge-engine`"

Os agentes **não decidem sozinhos**: devolvem achados e perguntas com recomendação, e quem decide é o criador.

## Agentes (`.agents/agents/`)

| Agente | Chame quando… | Entrega |
|---|---|---|
| `python-senior-reviewer` | Terminou uma mudança em Python e vai commitar; quer uma varredura de qualidade em `game/engines/`, `tools/` ou `tests/` | Veredito + achados 🔴/🟡/⚪ com `arquivo:linha` e correção. Checa KISS, magic numbers/strings, funções, POO, god class, modularização, laços e condicionais legíveis, atributo x property x `Enum`, testes e Save-Safe |
| `narrative-designer` | Vai escrever ou revisar história, cenas, escolhas, Bond Events, falas do roteiro (`screenplay/`) ou um `.rpy` de capítulo | Revisão contra os Voice Cards e Anti-AI-Slop, ritmo, densidade de escolhas e perguntas de decisão |
| `light-novel-writer` | Quer falas com mais personalidade, humor e estranheza: diálogo, narração, romance, fim de episódio | Falas reescritas em antes/depois, com as apostas mais estranhas separadas para você vetar |
| `ui-ux-designer` | Vai criar ou ajustar uma tela: layout, paleta, legibilidade PT-BR/EN/JA, acessibilidade, feedback de desafio | Propostas por tela, mocks simples e achados por gravidade |
| `game-process-auditor` | Vai fechar um gate, fazer playtest ou publicar; ou quer saber "o que ainda falta?" | Lista fixa (MoSCoW, gates, level, história, telas, som, riscos, playtest, publicação) respondida item por item: OK, FALHA ou NÃO VERIFICADO, com prova. `tools/process_check.py --report` recusa relatório que pule item |
| `concept-artist` | Precisa ver algo antes de produzir: ficha de personagem, expressões, cenário, painel Guia Mangá, inventário "existe / placeholder / falta" | Concept sheets (SVG/HTML), inventário visual e briefs/prompts de produção |

## Skills (`.agents/skills/`)

| Skill | Domínio | Use antes de… |
|---|---|---|
| `challenge-engine` | Desafios do Notebook e micro-engine | Criar, mudar ou depurar desafio, motor, Session ou tela de desafio |
| `renpy-dev` | Ren'Py 8.x: arquitetura, telas, rollback, QA, empacotamento | Mexer em qualquer `.rpy` ou na integração com o Ren'Py |
| `level-design` | Curva de dificuldade, carga cognitiva, erros diagnósticos, dicas em 3 níveis, anti-exploit | Desenhar ou ajustar um desafio ou a ordem dos desafios |
| `narrative-design` | Arcos, escolhas, Tronco Comum + Bond Events, finais | Estruturar capítulo, arco ou escolha |
| `storytelling-dialogue` | Voice Cards, subtexto, timing cômico, caixas curtas, Anti-AI-Slop | Escrever ou polir falas |
| `game-design-gdd` | GDD vivo, Stage Gates, pilares, core loop, MoSCoW | Propor feature, mexer em escopo ou mudar de fase |
| `ui-ux-design` | Design system Mangá Moderno Colorido, contraste, estilos, zorder, acessibilidade | Desenhar ou estilizar tela |

## Qual usar em cada tarefa

| Tarefa | Sequência recomendada |
|---|---|
| Desafio novo | `level-design` (desenho) → `challenge-engine` (implementação) → `narrative-designer` (falas no roteiro) → `python-senior-reviewer` (código) |
| Ajustar falas de desafio | Editar `game/engines/screenplay/` ([roteiro.md](roteiro.md)) → `narrative-designer` |
| Capítulo novo | `narrative-design` + `game-design-gdd` (OpenSpec) → [capitulos.md](capitulos.md) → `light-novel-writer` (falas) → `narrative-designer` (revisão) → `python-senior-reviewer` |
| Tela nova ou redesign | `ui-ux-designer` → `renpy-dev` |
| Fechar gate, playtest ou release | `game-process-auditor` → especialista de cada falha → `game-process-auditor` de novo |
| Antes de qualquer commit com Python | `python-senior-reviewer` + `python tools/qa_gate.py` |

## Criar um agente ou uma skill

1. Fonte em `.agents/agents/<nome>.md` (frontmatter `name`, `description`, `tools`) ou
   `.agents/skills/<nome>/SKILL.md`.
2. `python tools/sync_agent_mirrors.py` gera o espelho em `.claude/`.
3. Acrescente uma linha nas tabelas deste guia, no `AGENTS.md` e no `CLAUDE.md`. O teste
   `tests/test_agent_mirrors.py` falha se um agente ou skill não aparecer aqui.
