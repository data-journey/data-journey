# HANDOFF — continuar daqui

**Atualizado em:** 2026-12-28 · **Branch:** `feat/editor-digitado` (só local, sem push) · **Fase:** Vertical Slice; Capítulo 1 com 6 dos 9 episódios montados

## Comece por aqui
Frase para abrir a próxima sessão: **"Leia o HANDOFF.md e continue o Capítulo 1."**

1. **Relatórios em andamento:** o criador pediu `python-senior-reviewer` e `game-process-auditor` sobre os episódios 1.1 a 1.6. Ainda sem resultado. Conferir cada achado antes de corrigir; se a sessão caiu, rodar os dois de novo.
2. **Depois, o episódio 1.7.** Texto em `openspec/specs/story-script/dialogue/ch01-ep7.md`. Tem a manhã de quinta no café (`ch01_cafe_thursday`), e é nele que o jogador passa a cuidar do recuo das linhas.

## Onde estamos
| Episódio | Conceitos | Commit | Situação |
| :-- | :--- | :--- | :--- |
| 1.1 | variável, f-string | `5cd21a0` | Montado, falta o criador aprovar |
| 1.2 | métodos de texto, ler o erro | `7c5fb86` | Montado, falta o criador aprovar |
| 1.3 | `int()`, comparação | `d96044f` | Montado, falta o criador aprovar |
| 1.4 | `if/elif`, `and/or/not` | `ae69054` | Montado, falta o criador aprovar |
| 1.5 | lista e índice, fatia | `37a7624` | Montado, falta o criador aprovar |
| 1.6 | `for` somando, `append` | `eb3a18f` | Montado, falta o criador aprovar |
| 1.7 a 1.9 | — | — | Só o texto |

- **Sistemas prontos:** editor digitado, executor seguro de Python, roda de perguntas, NekoSlack, save por episódio, mapa da cidade com o café, tempo livre com convite, "Onde eu parei".
- **Bond Events:** o da Lia (Rank 1) está no jogo. Falta o da Yara, com convite a partir do 1.9.
- **Testes:** 582 passando, lint do Ren'Py limpo, cada episódio jogado por piloto automático. Não testado: teclado de verdade e o tempo de cada episódio com uma pessoa lendo.
- **Provisório:** quase toda a arte do Cap. 1, e o EN/JA das cenas (só desafios, guia e telas estão nos 3 idiomas).

## Com o criador
- [ ] Jogar 1.1 a 1.6 pelo menu "Protótipos", marcar o tempo e aprovar
- [ ] Ler o texto do Bond Event da Lia: `openspec/specs/story-script/dialogue/bond-lia-1.md`
- [ ] Testar o Cap. 0 com 5 iniciantes, e o desafio 1.1 A com 2
- [ ] Confirmar P4 (a Lia conduz a Semana 1), G1b, G5b e G5c
- [ ] Aprovar a primeira imagem da Íris e da Maya
- [ ] Autorizar push e PR desta branch para `develop`

## Com o agente
1. Tratar os dois relatórios.
2. Episódios 1.7, 1.8 (manhã de sexta no café) e 1.9; depois o Bond Event 1 da Yara.
3. Revisão-relâmpago da Lia (D5), e então pôr a cena dela em 1.2, 1.4 e 1.5.
4. EN e JA das cenas, depois que o PT-BR fechar.
5. D1, D4, D6, D7 e D8. Lista completa: `openspec/changes/plan-python-chapters/tasks.md`.

## Como montar um episódio
Siga o último como molde: `openspec/changes/add-ch01-ep6/`, `game/chapters/ch01_ep6.rpy` e `game/engines/challenges/{hourly_total,party_list}/`. A receita dos desafios está na skill `challenge-engine`. Todo desafio diz a hora da cena em `clock`, e o dia novo entra em `tests/test_scene_clock.py`.

## Regras combinadas
- Commit local e decisão claramente recomendada não precisam de OK. Push, PR, merge e versão alpha precisam.
- Nada de escopo é cortado, e não há alpha novo até o Cap. 1 ficar pronto.
- Nunca direto em `main` ou `develop`.
- Decisões vêm em texto, não em caixa de perguntas.
- Subagente só quando o criador pedir. Falas passam pelo `light-novel-writer`.
- Antes de commitar: `python tools/qa_gate.py --fast` (o gancho de commit já roda).
