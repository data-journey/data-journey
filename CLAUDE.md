# CLAUDE.md — Data Journey

As regras permanentes do projeto vivem em `AGENTS.md` (fonte única, compartilhada com outros agentes) e são importadas integralmente abaixo. **Não duplique regras aqui:** edite o `AGENTS.md`.

@AGENTS.md

---

## Mapeamento para o Claude Code

### Fonte única + espelhos
Skills **e** subagentes vivem só em `.agents/` (fonte única, compartilhada com outros agentes). `.claude/` contém apenas **espelhos gerados**, com o frontmatter copiado da fonte e um corpo que manda ler a fonte.

- Para editar, mexa em `.agents/skills/<nome>/SKILL.md` ou `.agents/agents/<nome>.md` e rode `python tools/sync_agent_mirrors.py`.
- **Nunca** edite `.claude/skills/` nem `.claude/agents/` à mão: o teste `tests/test_agent_mirrors.py` falha se algum espelho divergir, faltar ou ficar sem fonte.

### Skills (`.agents/skills/` → `.claude/skills/`)
| Domínio | Skill (invocar via `Skill`) |
|---|---|
| Game Design / GDD / Stage Gates | `game-design-gdd` |
| Level Design / desafios / dicas | `level-design` |
| Arquitetura narrativa / arcos / escolhas / Bond Events | `narrative-design` |
| Diálogos / Voice Cards / Anti-AI-Slop | `storytelling-dialogue` |
| UI/UX / design system / acessibilidade | `ui-ux-design` |
| Desafios de código / motores / Sessions / telas de desafio | `challenge-engine` |
| Ren'Py 8.x / arquitetura / QA | `renpy-dev` |

- Carregue a skill do domínio **antes** de atuar nele (seção 3 do `AGENTS.md`).

### Subagentes (`.agents/agents/` → `.claude/agents/`)
| Agente | Quando usar | Skills que carrega |
|---|---|---|
| `narrative-designer` | História, arcos, cenas, diálogos, Voice Cards, Bond Events, revisão de `game/chapters/` | `narrative-design`, `storytelling-dialogue`, `game-design-gdd` (+ `level-design`) |
| `light-novel-writer` | Escrever ou reescrever falas, narração e piadas com escola de light novel, mangá e anime | `storytelling-dialogue` |
| `ui-ux-designer` | Estilização e fluxo das telas, paleta/tipografia, legibilidade PT-BR/EN/JA, acessibilidade | `ui-ux-design`, `renpy-dev` (+ `level-design`) |
| `game-process-auditor` | Antes de fechar gate, playtest ou release, ou para "o que ainda falta?": percorre uma lista fixa (MoSCoW, gates, level, narrativa, UI, arte, som, riscos, publicação) e responde OK / FALHA / NÃO VERIFICADO | `game-design-gdd`, `level-design` |
| `concept-artist` | Concept sheets (SVG/HTML), inventário visual de escopo, briefs/prompts de produção | `game-design-gdd` |
| `python-senior-reviewer` | Revisar código Python antes de commitar ou numa varredura: KISS, magic numbers/strings, funções, POO, god class, modularização, laços e condicionais legíveis, atributo x property x `Enum` | `challenge-engine`, `renpy-dev` |

- Os agentes não decidem sozinhos: devolvem perguntas com recomendação, que o agente principal leva ao criador.
- Só editam `openspec/`/`game/` quando o pedido disser que a decisão foi aprovada (com Doc-Sync).

### OpenSpec
- Antes de propor ou implementar: ler `openspec/config.yaml`, os specs relevantes em `openspec/specs/` e a mudança ativa em `openspec/changes/<change>/`.
- Doc-Sync no mesmo turno: toda decisão aprovada atualiza `openspec/` (e `tasks.md` da mudança ativa).

### Postura e decisões
- Atuar como Diretor Sênior: decisões em blocos curtos de 3–4 perguntas, cada uma com recomendação justificada (usar `AskUserQuestion` quando a decisão for do criador).
- Proteger o escopo contra *feature creep* e respeitar os *Stage Gates*.

### QA Gate, git e bundle (comandos)
- QA Gate completo: `python tools/qa_gate.py` (o SDK vem de `RENPY_SDK`, definido em `.claude/settings.local.json`); rápido sem lint: `--fast`.
- Ruff (lint + complexidade) roda dentro do QA Gate; sozinho: `python -m ruff check .` (instalar: `python -m pip install -r requirements-dev.txt`).
- Bundle: `python tools/build_bundle.py [--package pc|mac|...]` → `dist/`. Release: tag `v<config.version>` na `main` → CI publica a GitHub Release com os zips.
- Um hook `PreToolUse` (`.claude/settings.json` → `tools/claude_commit_gate.py`) roda o QA Gate antes de qualquer commit e bloqueia envio para `main`/`develop`.
- Fluxo de git (seção 6 do `AGENTS.md`): branch `feat|fix|chore|docs/<descricao>` a partir de `develop`, commits Conventional Commits só com esses tipos.
- Não marcar tarefa técnica como concluída sem passar o QA Gate da seção 5 do `AGENTS.md`.
