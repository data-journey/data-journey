# HANDOFF — continuar daqui

**Atualizado em:** 2026-12-30 · **Branch:** `feat/cap1-ep8` · **Fase:** Vertical Slice; Capítulo 1 com os 9 episódios montados

## Comece por aqui
Frase para abrir a próxima sessão: **"Leia o HANDOFF.md e continue o Capítulo 1."**

1. **Criador joga e aprova 1.1 a 1.9** pelo menu "Protótipos".
2. **Arte do Cap. 1:** `art/prompts-cap1.md`. **Mapa 8-bit:** `art/prompts-8bit.md`.

## Onde estamos
| Episódio | Conceitos | Commit | Situação |
| :-- | :--- | :--- | :--- |
| 1.1 | variável, f-string | `5cd21a0` | Montado, falta o criador aprovar |
| 1.2 | métodos de texto, ler o erro | `7c5fb86` | Montado, falta o criador aprovar |
| 1.3 | `int()`, comparação | `d96044f` | Montado, falta o criador aprovar |
| 1.4 | `if/elif`, `and/or/not` | `ae69054` | Montado, falta o criador aprovar |
| 1.5 | lista e índice, fatia | `37a7624` | Montado, falta o criador aprovar |
| 1.6 | `for` somando, `append` | `eb3a18f` | Montado, falta o criador aprovar |
| 1.7 | dicionário, lista de dicionários | `develop` | Montado, falta o criador aprovar |
| 1.8 | função e `return`, escopo | branch `feat/cap1-ep8` | Montado, falta o criador aprovar |
| 1.9 | `assert`, revisão da semana | branch `feat/cap1-ep8` | Montado, falta o criador aprovar |

- **Sistemas prontos:** editor digitado, executor seguro de Python, roda de perguntas, NekoSlack, save por episódio, mapa da cidade com o café, tempo livre com convite, "Onde eu parei".
- **Bond Events:** os de Rank 1 da Lia (convite a partir do 1.4) e da Yara (a partir do 1.9) estão no jogo.
- **Revisão de 2026-12-28:** `python-senior-reviewer` e `game-process-auditor` passaram por 1.1 a 1.6. Corrigido: código lento que congelava o jogo por até 4 s, 8 diagnósticos que acusavam o erro errado, Rank S por descer a lista de blocos (limite de 3 para 2 e posições variadas), relógio do 1.1, 4 falhas de continuidade, licença dos glossários e classes de save sem teste.
- **Testes:** todos passando, lint do Ren'Py limpo, cada episódio jogado por piloto automático. Não testado: teclado de verdade e o tempo de cada episódio com uma pessoa lendo.
- **Provisório:** cenários/painéis do Cap. 1, as 7 edições `yara_nophones_*` (Cap. 6.6+) e o EN/JA das cenas (só desafios, guia e telas estão nos 3 idiomas).
- **Sprites (2026-12-30):** todas as 5 imagens-mestre prontas em `tools/masters/` (`yara`, `lia`, `dalva`, `iris`, `maya`) e **31/38 sprites no jogo**: Yara com fone (7/7), Lia (7/7), Dalva (4/4), Íris (6/6), Maya (6/6) e `visitor_back` (1/1). Todos os 38 caminhos já declarados em `game/images/placeholders.rpy`. Faltam apenas as **7 edições da Yara sem fone** (`yara_nophones_*`, Cap. 6.6+, pausadas por cota de imagem).
- **Mapa 8-bit (`art/prompts-8bit.md`, 2026-12-31):** **4/4 do protótipo prontos** em `art/raw/map/` (`player_sheet.png`, `dalva_sheet.png`, `street.png` e `bakery_interior.png`); `#5` a `#8` aguardam aprovação do protótipo.
- **Arte do Cap. 1 (`art/prompts-cap1.md`, 2026-12-31):** **9/9 cenários no disco** (`pixelneko_break_room.png` marcado para refazer com geladeira alta, pia e torneira filtrada), **2/2 ilustrações**, **8/8 avatares do chat** e **1/14 folhas do Guia Mangá** (`ch01_p1_jars`..`ch01_p4_swap`) prontos; faltam refazer `pixelneko_break_room.png` e gerar as `13` folhas restantes do Guia Mangá (`ch01_p5`..`ch01_p56`).

- **Revisão do 1.7 (2026-12-30):** corrigidos o save antigo que quebrava no meio de um desafio digitado, o recuo que faltava em "Montar com blocos", o Rank S às cegas do 1.7 (e de 1.1 B e 1.3 A) e 3 diagnósticos.

## Com o criador
- [ ] Jogar 1.1 a 1.9 pelo menu "Protótipos", marcar o tempo e aprovar
- [ ] Ler o texto dos Bond Events: `bond-lia-1.md` e `bond-yara-1.md`, em `openspec/specs/story-script/dialogue/`
- [ ] Gerar as imagens que faltam do Cap. 1 com `art/prompts-cap1.md`
- [ ] Testar já o Cap. 0 e o desafio 1.1 A com 2 iniciantes (decidido em 2026-12-29), depois o Cap. 0 com 5
- [ ] Confirmar P4 (a Lia conduz a Semana 1), G1b, G5b e G5c
- [ ] Aprovar as imagens-mestre e expressões geradas de Dalva (`dalva_master.jpg`), Íris (`iris_master.jpg`) e Maya (`maya_master.jpg`), e gerar as 7 edições `yara_nophones_*` (Cap. 6.6+) + cenários quando a cota de imagem zerar

## Perguntas abertas para o criador
Nenhuma. Decididas em 2026-12-29 (P6 a P8 em `plan-python-chapters/tasks.md`): roteiro do Cap. 1 com 1 arquivo por episódio, 5 a 7 escolhas de fala por episódio, teste já com 2 iniciantes.

## Com o agente
1. Juntar os ajudantes repetidos dos testes de desafio (`typed`, `DiagnosisCase`).
2. Mapa 8-bit andável, quando as imagens de `art/prompts-8bit.md` estiverem prontas.
3. Revisão-relâmpago da Lia (D5), e então pôr a cena dela em 1.2, 1.4 e 1.5.
4. EN e JA das cenas, depois que o PT-BR fechar.
5. D1, D4, D6, D7 e D8. Lista completa: `openspec/changes/plan-python-chapters/tasks.md`.

## Como montar um episódio
Siga o último como molde: `openspec/changes/add-ch01-ep9/`, `game/chapters/ch01_ep9.rpy` e `game/engines/challenges/{first_assert,weekly_report}/`. A receita dos desafios está na skill `challenge-engine`. Todo desafio diz a hora da cena em `clock`, e o dia novo entra em `tests/test_scene_clock.py`.

## Regras combinadas
- Commit local e decisão claramente recomendada não precisam de OK. Push, PR, merge e versão alpha precisam.
- Nada de escopo é cortado, e não há alpha novo até o Cap. 1 ficar pronto.
- Nunca direto em `main` ou `develop`.
- Decisões vêm em texto, não em caixa de perguntas.
- Subagente só quando o criador pedir. Falas passam pelo `light-novel-writer`.
- Antes de commitar: `python tools/qa_gate.py --fast` (o gancho de commit já roda).
