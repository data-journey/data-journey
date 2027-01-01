# HANDOFF — continuar daqui

**Atualizado em:** 2027-01-01 · **Branch:** `fix/cap2-review` (ainda sem PR) · **Fase:** Vertical Slice; Capítulos 1 e 2 com os 9 episódios montados cada

## Comece por aqui
Frase para abrir a próxima sessão: **"Leia o HANDOFF.md e comece o Capítulo 3."**

1. **Criador joga e aprova 1.1 a 2.9** na história principal ("Novo Jogo" ou "Continuar").
2. **Arte do Cap. 1:** `art/prompts-cap1.md`. **Caps. 2 a 7 e finais:** `art/prompts-cap2.md` a `art/prompts-cap7.md`, `art/prompts-finais.md`. **Mapa 8-bit:** `art/prompts-8bit.md`.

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
| 1.8 | função e `return`, escopo | `develop` | Montado, falta o criador aprovar |
| 1.9 | `assert`, revisão da semana | `develop` | Montado, falta o criador aprovar |
| 2.1 | `try/except`, `.get` | `develop` | Montado, falta o criador aprovar |
| 2.2 | `sorted`, `lambda` | `develop` | Montado, falta o criador aprovar |
| 2.3 | *comprehension*, `set` | `develop` | Montado, falta o criador aprovar |
| 2.4 | contar por grupo, cruzar por id | `develop` | Montado, falta o criador aprovar |
| 2.5 | `import`, datas | `develop` | Montado, falta o criador aprovar |
| 2.6 | CSV, JSON | `develop` | Montado, falta o criador aprovar |
| 2.7 | classe, método | `develop` | Montado, falta o criador aprovar |
| 2.8 | herança, `super()` | `develop` | Montado, falta o criador aprovar |
| 2.9 | `raise`, incidente da semana | `develop` | Montado, falta o criador aprovar |

- **Sistemas prontos:** editor digitado, executor seguro de Python, roda de perguntas, NekoSlack, save por episódio, mapa da cidade com o café, tempo livre com convite, "Onde eu parei".
- **Bond Events:** os de Rank 1 da Lia (convite a partir do 1.4) e da Yara (a partir do 1.9) e os de Rank 2 da Lia e da Yara (os dois no 2.9) estão no jogo.
- **Revisão de 2026-12-28:** `python-senior-reviewer` e `game-process-auditor` passaram por 1.1 a 1.6. Corrigido: código lento que congelava o jogo por até 4 s, 8 diagnósticos que acusavam o erro errado, Rank S por descer a lista de blocos (limite de 3 para 2 e posições variadas), relógio do 1.1, 4 falhas de continuidade, licença dos glossários e classes de save sem teste.
- **Testes:** todos passando, lint do Ren'Py limpo, cada episódio jogado por piloto automático. Não testado: teclado de verdade e o tempo de cada episódio com uma pessoa lendo.
- **Provisório:** o EN/JA das cenas (só desafios, guia e telas estão nos 3 idiomas).
- **Sprites (2026-12-30):** todas as 5 imagens-mestre prontas em `tools/masters/` (`yara`, `lia`, `dalva`, `iris`, `maya`) e **38/38 sprites no jogo**: Yara com fone (7/7), Yara sem fone (7/7, 2027-01-01, feitos com o Codex CLI), Lia (7/7), Dalva (4/4), Íris (6/6), Maya (6/6) e `visitor_back` (1/1). Todos os 38 caminhos já declarados em `game/images/placeholders.rpy`.
- **Mapa 8-bit (2026-12-31):** andável no jogo, com rua, casa, padaria e estúdio. Aprovado pelo criador.
- **Arte do Cap. 1 (`art/prompts-cap1.md`, 2026-12-31):** completa: 9/9 cenários, 2/2 ilustrações, 8/8 avatares do chat e 14/14 folhas do Guia Mangá (56 quadros).

- **Arte do Cap. 2 (`art/prompts-cap2.md`, 2027-01-01):** completa: 2 cenários, 2 ilustrações, 2 objetos e 17 folhas do Guia Mangá (68 quadros). Mais 4 cenários noturnos: quarto, corredor, copa e sala de reunião. Música da madrugada, chuva e elevador prontos, feitos por código.

- **Revisão do Cap. 2 (2027-01-01):** seis agentes revisaram 2.1 a 2.9; as correções estão em `openspec/changes/fix-ch02-review/`. Imagens refeitas pelo Codex CLI, música do incidente por código. `python tools/autopilot.py` joga 2.1 a 2.9 sozinho em 3 percursos.

- **Revisão do 1.7 (2026-12-30):** corrigidos o save antigo que quebrava no meio de um desafio digitado, o recuo que faltava em "Montar com blocos", o Rank S às cegas do 1.7 (e de 1.1 B e 1.3 A) e 3 diagnósticos.

## Com o criador
- [ ] Jogar 1.1 a 2.9 na história principal, marcar o tempo e aprovar
- [ ] Aprovar as imagens refeitas do Cap. 2 (lista em `art/prompts-cap2.md`)
- [ ] Conferir os termos comerciais dos geradores de imagem
- [ ] Ler o texto dos Bond Events: `bond-lia-1.md`, `bond-yara-1.md`, `bond-lia-2.md` e `bond-yara-2.md`, em `openspec/specs/story-script/dialogue/`
- [x] Gerar as imagens do Cap. 1 com `art/prompts-cap1.md`
- [x] Gerar as folhas do Guia Mangá dos Caps. 2 a 7: 73 folhas conferidas em `art/raw/manga_panels/` (2027-01-01). Cada folha é cortada em 4 e entra no jogo com o seu episódio
- [ ] Gerar cenários, ilustrações e finais (`art/prompts-finais.md`) só depois das falas
- [ ] Testar já o Cap. 0 e o desafio 1.1 A com 2 iniciantes (decidido em 2026-12-29), depois o Cap. 0 com 5
- [ ] Confirmar P4 (a Lia conduz a Semana 1), G1b, G5b e G5c
- [ ] Aprovar as imagens-mestre e expressões geradas de Dalva (`dalva_master.jpg`), Íris (`iris_master.jpg`) e Maya (`maya_master.jpg`)

## Perguntas abertas para o criador
P4, G1b, G5b e G5c (acima). Já decididas em 2026-12-29 (P6 a P8 em `plan-python-chapters/tasks.md`): roteiro do Cap. 1 com 1 arquivo por episódio, 5 a 7 escolhas de fala por episódio, teste já com 2 iniciantes.

## Com o agente
1. Juntar os ajudantes repetidos dos testes de desafio (`typed`, `DiagnosisCase`).
2. Mapa 8-bit andável: feito; ajustar o que o criador apontar ao jogar.
3. Revisão-relâmpago da Lia (D5), e então pôr a cena dela em 1.2, 1.4 e 1.5.
4. EN e JA das cenas, depois que o PT-BR fechar.
5. D1, D4, D6, D7 e D8. Lista completa: `openspec/changes/plan-python-chapters/tasks.md`.

## Como montar um episódio
Siga o último como molde: `openspec/changes/add-ch02-ep7-to-ep9/`, `game/chapters/ch02_ep9.rpy` e `game/engines/challenges/{stop_report,same_second}/`. A receita dos desafios está na skill `challenge-engine`. Todo desafio diz a hora da cena em `clock`, e o dia novo entra em `tests/test_scene_clock.py`.

## Regras combinadas
- Commit local e decisão claramente recomendada não precisam de OK. Push, PR, merge e versão alpha precisam.
- Nada de escopo é cortado, e não há alpha novo até o criador jogar o Cap. 2 e a página do jogo dizer "Alpha" (`plan-python-chapters/gate.md`). A próxima versão é `0.3.0-alpha`.
- Nunca direto em `main` ou `develop`.
- Decisões vêm em texto, não em caixa de perguntas.
- Subagente só quando o criador pedir. Falas passam pelo `light-novel-writer`.
- Antes de commitar: `python tools/qa_gate.py --fast` (o gancho de commit já roda).
