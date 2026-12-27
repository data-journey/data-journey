# Tasks: Enunciado claro + Cartão de Missão + Guia Mangá dos desafios 2 e 3

Pedido do criador em 2026-12-23. Desenho e rascunhos em `design.md`.

Legenda: **[eng]** `game/engines/` + `tests/` · **[state]** `game/state/` · **[screen]** `game/screens/` · **[story]** `game/chapters/` · **[docs]** `openspec/`

## Desenho
- [x] 0.1 Decisões do criador registradas (3 linhas, resultado explícito, Cartão de Missão, conteúdo do cartão, Guia Mangá D2/D3, 5 desafios × 3 idiomas) **[docs]**
- [x] 0.2 Criador aprova os rascunhos PT-BR de `design.md` (enunciados, cartões, 8 painéis) **[docs]**

## Implementação
- [x] 1.1 Enunciados de 3 linhas nos 5 desafios (PT-BR/EN/JA) **[eng]**
- [x] 1.2 `BriefingLines` + `MissionBriefing` + `mission_briefing()` na Session, com testes **[eng]**
- [x] 1.3 Tela `dj_mission_card` + botão "Missão" + abertura na 1ª entrada (`mission_seen` / `persistent.dj_mission_seen`) **[screen][state]**
- [x] 1.4 Notas `NOTE_LOOP_ACCUMULATOR` e `NOTE_TESTING` (4 slides cada) + 8 painéis definitivos `ch00_p5..p12` (1280×720, gerados via Nano Banana e processados por `tools/process_assets.py` em 2026-12-24) + chamadas nas pontes do Cap. 0 **[eng][story]**
- [x] 1.5 Traduções de UI em `game/tl/english` e `game/tl/japanese` **[screen]**
- [x] 1.6 Atualizar `docs/` (receita de desafio: o que vai no `briefing`) **[docs]**

## Fechamento
- [ ] 2.1 QA Gate (✓ 2026-12-23, aprovado) + teste manual: 1ª entrada abre o cartão, a 2ª não abre; "Missão" reabre; Save/Load com o cartão aberto; rollback depois do Guia Mangá (manual: QA-09 em `fix-ch00-gate-3a/gate.md`) (dono: agente (QA Gate) + criador (teste manual))

## Junto nesta branch (aprovado pelo criador em 2026-12-23)
- [x] 3.1 Padronização de idioma: textos internos do Ren'Py em PT-BR/JA (`tl/None`, `tl/japanese/renpy_common.rpy`), nomes das mentoras numa fonte só (`get_mentor_display_name`), contadores "passaram", reação da mentora no idioma atual (`feedback_texts`) e `tests/test_localization_coverage.py` **[screen][eng]**
- [x] 3.2 Visual do cartão como DM do NekoSlack, decidido junto com a moldura PixelNeko OS (`add-notebook-os-frame`) **[screen]**
- [x] 3.3 Revisão do `python-senior-reviewer` (2026-12-23) aplicada: `persistent` gravado com lista nova (`with_seen`, testado), um gancho só para a coluna do cartão (`briefing_column`), cartão guardado por idioma na Session, assinatura da função como fonte do `def`, glossário dividido em `glossary_model` / `glossary_ch00` / `glossary`, constantes no lugar de strings soltas na tela e nos testes **[eng][screen]**
