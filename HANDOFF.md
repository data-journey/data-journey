# HANDOFF — continuar daqui

**Atualizado em:** 2026-12-28 · **Branch:** `develop` (a `feat/editor-digitado` entrou por PR) · **Fase:** Vertical Slice; Capítulo 1 com 6 dos 9 episódios montados

## Comece por aqui
Frase para abrir a próxima sessão: **"Leia o HANDOFF.md e continue o Capítulo 1."**

1. **Criar uma branch nova** a partir de `develop` atualizada (`feat/cap1-ep7`).
2. **Dividir `screenplay/chapter_01.py` por episódio** (tem mais de 2.800 linhas), se o criador concordar com a pergunta 1 abaixo.
3. **Episódio 1.7.** Texto em `openspec/specs/story-script/dialogue/ch01-ep7.md`. Tem a manhã de quinta no café (`ch01_cafe_thursday`), e é nele que o jogador passa a cuidar do recuo das linhas.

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
- **Revisão de 2026-12-28:** `python-senior-reviewer` e `game-process-auditor` passaram por 1.1 a 1.6. Corrigido: código lento que congelava o jogo por até 4 s, 8 diagnósticos que acusavam o erro errado, Rank S por descer a lista de blocos (limite de 3 para 2 e posições variadas), relógio do 1.1, 4 falhas de continuidade, licença dos glossários e classes de save sem teste.
- **Testes:** todos passando, lint do Ren'Py limpo, cada episódio jogado por piloto automático. Não testado: teclado de verdade e o tempo de cada episódio com uma pessoa lendo.
- **Provisório:** cenários/painéis do Cap. 1, 16 expressões restantes de sprite (ver abaixo) e o EN/JA das cenas (só desafios, guia e telas estão nos 3 idiomas).
- **Sprites (2026-12-29):** todas as 5 imagens-mestre prontas em `tools/masters/` (`yara`, `lia`, `dalva`, `iris`, `maya`) + 11 sprites novos no jogo (`dalva_neutral/grin/stern`, `iris_neutral/happy/sad`, `maya_neutral`, `lia_blush/sad`, `yara_sad`, `visitor_back`) e todos os 27 caminhos declarados em `game/images/placeholders.rpy`. Faltam 16 expressões (pausadas por cota de imagem): `dalva_quiet`; `iris_explaining`, `iris_panic`, `iris_blush`; `maya_explaining`, `maya_happy`, `maya_shock`, `maya_blush`, `maya_sad`; e o conjunto `yara_nophones_*` (7).

## Com o criador
- [ ] Jogar 1.1 a 1.6 pelo menu "Protótipos", marcar o tempo e aprovar
- [ ] Ler o texto do Bond Event da Lia: `openspec/specs/story-script/dialogue/bond-lia-1.md`
- [ ] Testar o Cap. 0 com 5 iniciantes, e o desafio 1.1 A com 2
- [ ] Confirmar P4 (a Lia conduz a Semana 1), G1b, G5b e G5c
- [ ] Aprovar as imagens-mestre geradas da Dalva (`tools/masters/dalva_master.jpg`), Íris (`tools/masters/iris_master.jpg`) e Maya (`tools/masters/maya_master.jpg`) e gerar as 16 expressões restantes quando a cota de imagem zerar

## Perguntas abertas para o criador
1. Dividir `screenplay/chapter_01.py` por episódio antes do 1.7? Recomendo sim. Muda a regra "1 arquivo por capítulo" do `AGENTS.md`.
2. Escolhas por episódio: o `AGENTS.md` diz 3 a 4, o roteiro diz 5 a 7 e os episódios têm de 5 a 7. Recomendo valer 5 a 7.
3. Testar já com 2 iniciantes, no Cap. 0 e no 1.1? Recomendo sim: nenhum jogador real testou os 12 desafios, e é o maior risco do projeto.

## Com o agente
1. Juntar os ajudantes repetidos dos testes de desafio (`typed`, `DiagnosisCase`).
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
