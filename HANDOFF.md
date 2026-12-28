# HANDOFF — continuar daqui

**Atualizado em:** 2026-12-28 · **Branch:** `docs/planejamento-python` · **Fase:** GDD fechado; agora é o protótipo do editor do Cap. 1 e o playtest do Cap. 0

## Comece por aqui
Frase para abrir a próxima sessão: **"Leia o HANDOFF.md e comece o protótipo do editor digitado (D2)."**

O GDD está fechado nos 5 blocos. A ordem combinada é: protótipo do editor e, em paralelo, playtest do Cap. 0 com 5 iniciantes, pelo Launcher. Nenhuma versão alpha nova até o Cap. 1 ficar pronto.

## Onde estamos
| Bloco do GDD | Situação | Arquivo |
| :-- | :-- | :--- |
| 1. História e finais | Fechado | `openspec/specs/story-script/` |
| 2. Personagens e romance | Fechado | `openspec/changes/plan-python-chapters/gdd-bloco2.md` |
| 3. Currículo | Fechado | `openspec/changes/plan-python-chapters/gdd-bloco3.md` |
| 4. Sistemas e telas | Fechado, com a Dalva aprovada | `openspec/changes/plan-python-chapters/gdd-bloco4.md` |
| 5. Produção e lançamento | Fechado | `openspec/changes/plan-python-chapters/gdd-bloco5.md` |

- **Roteiro:** Caps. 1 a 7 e finais escritos na versão 1, com prompts de arte por capítulo. Falta o criador ler e ajustar.
- **Código do jogo:** só o Cap. 0. Nada dos Caps. 1 a 7 foi programado.

## Com o criador
- [ ] Ler o episódio 1.1 em voz alta: `openspec/specs/story-script/dialogue/ch01-ep1.md`
- [ ] Testar o Cap. 0 com 5 iniciantes (é o que mais pode mudar o plano)
- [ ] Confirmar P4: a Lia conduz a Semana 1 e a Yara contracena em todo episódio
- [ ] Aprovar o roteiro resumido (G1b) e a primeira imagem da Íris e da Maya

## Depois do GDD
1. Protótipo do editor digitado (D2). É a maior dúvida técnica do Cap. 1.
2. Playtest do Cap. 0 pelo Launcher, sem gerar versão.
3. Telas e episódio 1.1, medindo o custo real antes de prometer data.
4. Motor de SQL (D6), só antes do Cap. 3. Rascunho em `openspec/changes/plan-python-chapters/sql-proof/`.

A produção do Cap. 1 espera o Gate 3B. Lista completa: `openspec/changes/plan-python-chapters/tasks.md`.

## Regras combinadas
- Decisões vêm em texto, não em caixa de perguntas.
- Subagente só quando o criador pedir. Falas passam pelo `light-novel-writer`.
- Commit só com OK; push é do criador. Nunca direto em `main` ou `develop`.
- Antes de commitar: `python tools/qa_gate.py --fast`.
