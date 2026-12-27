# Tasks: Bootstrap do Projeto e Protótipo do Capítulo 0

## Fase 1 — Fechamento do Conceito (Gate 1) e GDD Enxuto do Prólogo
- [x] 1.0 Definir Pilares de Design, Público-Alvo, Viabilidade (PC-first, offline, placeholders primeiro) e Escopo MoSCoW em `openspec/specs/game-concept/spec.md`.
- [x] 1.1 Fechar identidade da startup de games: **PixelNeko Studios**, jogo carro-chefe **Starlight Chronicles** (RPG Gacha de fantasia) e tom de comédia/romance *slice-of-life*.
- [x] 1.2 Fechar fichas iniciais de personagens do Cap. 0: **Yara** (rabo de cavalo alto, fone no pescoço, jaqueta de startup, descolada/sarcástica que esnoba mas no fundo gosta) e **Lia** (mecha colorida, camisa xadrez aberta, notebook com adesivos, caótica e viciada em gambiarras em Python).
- [x] 1.3 Definir gancho cômico (Open House / Entrevista na PixelNeko) e 1º desafio prático (**Filtro de Mochila / Raridade** em blocos/regras clicáveis visuais: `"SELL"`, `"KEEP"`, `"LOCK_SSR"`).
- [x] 1.4 **Gate 1 Aprovado!** Protagonista masculino (nome editável), blocos visuais no Cap. 0 (Python digitado no Cap. 1+), identificadores técnicos em inglês simples (UI/diálogo PT-BR/EN/JA + vozes JA) e motores 100% Python puro (PC-first, portável para Web/Android).

## Fase 2A — Documentação de Pré-Produção (100% Design, Zero Código — Gate 2A)
- [x] 2A.0 Escrever a Ficha Completa em 4 Batidas do Capítulo 0 (`specs/chapter-0-prologue/beat-sheet.md`).
- [x] 2A.1 **Rodada 1:** Fechar *Voice Cards* (Yara, Lia, Protagonista) + tabela de clipes curtos de voz JP (`narrative-and-characters/spec.md`) e Sistema de Afinidade Ranks 1–5 / Toast `+N ♪` / Maestria `S/A/B` (`progression-and-affinity/spec.md`).
- [x] 2A.2 **Rodada 2:** Fechar Wireframes & Fluxo de Telas UI/UX (`ui-ux-wireframes/spec.md`) + Contrato Canônico dos 5 Datasets de *Starlight Chronicles* e Estrutura de Desafios Multi-Idioma (`in-game-tech-engines/spec.md`).
- [x] 2A.3 **Rodada 3:** Fechar Mini-Guia de Estilo Visual (Mangá Moderno Colorido + `M PLUS 1p` + pipeline de sprites por IA consistente) + Inventário Fechado de Assets do Cap. 0 (`manga-assets-pipeline/spec.md`) + **Game Design Review Completa (Gate 2A — APROVADO!)**.

## Fase 2B — Ambiente e Esqueleto do Projeto Ren'Py (Após Gate 2A) — GATE 2B APROVADO!
- [x] 2.1 Verificar/instalar o **Ren'Py SDK (8.6.2)** na máquina do criador e confirmar que o launcher abre o projeto `data-journey` + passa em `renpy lint` com 0 erros/avisos *(fontes `MPLUS1p-Regular/Bold.ttf` e `JetBrainsMono-Regular.ttf` instaladas em `game/fonts/` com `OFL-*.txt`)*.
- [x] 2.2 Criar a estrutura de diretórios `game/` conforme o `design.md` (`state/`, `chapters/`, `screens/`, `engines/`, `images/`, `audio/voice/`, `fonts/`, `tl/`) + `CREDITS.md` + `options.rpy`, `gui.rpy`, `screens.rpy`, `script.rpy` e `images/placeholders.rpy`.
- [x] 2.3 Configurar suporte à fonte CJK+Latin (`M PLUS 1p` com fallback seguro `DejaVuSans.ttf`), i18n (PT-BR, EN, JA em `game/tl/`), acessibilidade e `config.auto_voice` para vozes em japonês.
- [x] 2.4 Implementar `game/state/player_state.rpy` + `game/engines/progression.py` (com testes unitários de Ranks 0–5, Bond Events e anti-farm) conforme o contrato de `progression-and-affinity/spec.md`.

## Fase 3 — Sistemas Centrais Mínimos (MVP — Spec: `specs/ch00-ui-screens/spec.md`)
- [x] 3.1 Criar `game/screens/vn_hud.rpy` (HUD superior estilo RPG/Persona controlado por `show_vn_hud` + screen dedicada `affinity_toast` no canto superior direito) e `game/screens/name_badge.rpy` (Crachá de Visitante com confirmação por clique e tecla `Enter`).
- [x] 3.2 Criar `game/screens/manga_panel.rpy` conectado ao `MangaDeckSession` (`game/engines/glossary.py`, com modo `is_overlay=True` em `zorder 130` usando `Hide`) para exibir os 4 painéis explicativos estilo *Guia Mangá*.
- [x] 3.3 Implementar o motor `BackpackFilterEngine` + `BackpackFilterSession` (com rascunho Twist `SR`, `active_mentor_panel`, `should_shake_mentor`), `BaseChallengeEngine`, `ChallengeRegistry`, `GlossaryCatalog` (padrão conceitual anti-vazamento), `MangaDeckSession` e `ProgressionService` em Python puro + 25 testes unitários em `tests/`.
- [x] 3.4 Criar `game/screens/notebook_glossary.rpy` ("Caderno do Estagiário" em 3 abas) como sobreposição modal (`zorder 120`, `Show`/`Hide` e nunca `ShowMenu`) preservando 100% do rascunho quando aberto dentro de um desafio ou replay.
- [x] 3.5 Criar `game/screens/laptop_challenge.rpy` ("Notebook do Estagiário") conectado ao `BackpackFilterSession` (blocos clicáveis com `◀ ▶` e `▲ ▼`, coluna `Esperado` + `Saída` + `✓ PASS`/`✗ FAIL`, mini-retrato reativo com shake acessível, rótulo honesto de dica e modo seguro `is_replay` em `zorder 115`).
- [x] 3.6 Sincronizar novas strings `_("...")` das telas em `game/tl/english/common.rpy` e `game/tl/japanese/common.rpy` e validar no **Ren'Py Lint** com 0 erros/avisos *(21 telas, 57 falas, média de 15,1 palavras/bloco — 100% limpo!)*.

## Fase 4A — Capítulo 0 Jogável em PT-BR e QA Gate (Gate 3A — Specs: `ch00-prologue-script` + `ch00-qa-gate`)
- [x] 4.1 Placeholders padronizados criados em `game/images/placeholders.rpy` (2 cenários, 6 expressões Yara, 5 expressões Lia e 4 painéis Guia Mangá).
- [x] 4.2 Escrever o roteiro completo de `game/chapters/ch00_prologue.rpy` em PT-BR conforme `specs/ch00-prologue-script/spec.md` (4 batidas de `beat-sheet.md` + pausa navegável de encerramento + revisão obrigatória *Anti-AI-Slop* da skill `storytelling-dialogue`).
- [ ] 4.3 Executar QA Gate completo conforme `specs/ch00-qa-gate/spec.md`: `unittest` + `renpy lint` + checklist manual `QA-01` a `QA-10` no Ren'Py Launcher. (dono: agente (QA Gate) + criador (teste manual))
  - *Fix parcial:* `ch00_rank` tem um único `default` (ainda `"B"` em `game/chapters/ch00_prologue.rpy`; mover para `game/state/` com `RANK_B` em GAP-A6). Revalidar Save/Load e rollback em volta do desafio.
  - *Bloqueada por:* `openspec/changes/fix-ch00-session1-gaps/` (issues GAP-A1..E5 da auditoria da Sessão 1) e `openspec/changes/fix-ch00-gate-3a/` (auditoria do ciclo de vida de 2026-12-25: checklist QA-01..10 e `gate.md` único do Gate 3A).

## Fase 4B — Polimento de Demo Pública M1 (Gate 3B — Spec: `specs/ch00-m1-demo-release/spec.md`)
- [ ] 4.4a Adicionar BGM/SFX livres de direitos, registrados em `CREDITS.md`. (dono: criador)
  - Feito em 2026-12-26: 5 efeitos (`tools/make_sfx.py`), ligação de efeitos e música (`game/sound.rpy`) e checagem do `CREDITS.md` no QA Gate.
  - Músicas provisórias geradas por `tools/make_bgm.py` (loop sem emenda, −17 a −18 LUFS).
  - Falta: o criador aprovar músicas e efeitos de ouvido, ou trocar as faixas.
- [ ] 4.4b Rodar o playtest cego (5 iniciantes) com o kit de `playtest-log.md`, validando as métricas do *Fun Risk* (`game-concept/spec.md`). (dono: criador)
- [ ] 4.4c Nota da próxima release (editar a nota gerada pelo CI): saves da v0.1.0, v0.1.1 e v0.1.2-alpha carregam (testado em 2026-12-26: 4 pontos de save em cada versão, até o cartão final); a história pode voltar ao começo da cena ou do último desafio. *(veio de `add-training-challenges-menu`)* (dono: agente, com OK do criador)
- [ ] 4.4d Depois do playtest: escala `DJ_TEXT_*` / `DJ_SPACE_*` + regra em `repo_rules.py` (`G3A-D5`). *(veio de `fix-ch00-gate-3a`)* (dono: agente, com OK do criador)
- [ ] 4.5a Depois do playtest: *script freeze* em PT-BR, build empacotado jogado de ponta a ponta numa pasta limpa e **M1 no itch.io**. (dono: agente (QA Gate) + criador (teste manual))
- [ ] 4.5b Atualização depois do M1: traduzir `ch00_prologue.rpy` para EN e JA e adicionar clipes curtos de voz JP (VOICEVOX com créditos em `CREDITS.md`). (dono: agente, com OK do criador)
