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
- [x] 2.1 Verificar/instalar o **Ren'Py SDK (8.6.2)** na máquina do criador e confirmar que o launcher abre o projeto `data-journey` + passa em `renpy lint` com 0 erros/avisos *(pendente apenas baixar `MPLUS1p-Regular.ttf`/`Bold.ttf` para `game/fonts/` para exibir kanji/kana de `JA`)*.
- [x] 2.2 Criar a estrutura de diretórios `game/` conforme o `design.md` (`state/`, `chapters/`, `screens/`, `engines/`, `images/`, `audio/voice/`, `fonts/`, `tl/`) + `CREDITS.md` + `options.rpy`, `gui.rpy`, `screens.rpy`, `script.rpy` e `images/placeholders.rpy`.
- [x] 2.3 Configurar suporte à fonte CJK+Latin (`M PLUS 1p` com fallback seguro `DejaVuSans.ttf`), i18n (PT-BR, EN, JA em `game/tl/`), acessibilidade e `config.auto_voice` para vozes em japonês.
- [x] 2.4 Implementar `game/state/player_state.rpy` + `game/engines/progression.py` (com testes unitários de Ranks 0–5, Bond Events e anti-farm) conforme o contrato de `progression-and-affinity/spec.md`.

## Fase 3 — Sistemas Centrais Mínimos (MVP)
- [ ] 3.1 Criar a tela `game/screens/manga_panel.rpy` para exibir painéis explicativos estilo *Guia Mangá*.
- [ ] 3.2 Criar a tela `game/screens/notebook_glossary.rpy` ("Caderno do Estagiário") acessível durante o jogo e nos desafios.
- [x] 3.3 Implementar o motor inicial `game/engines/backpack_filter_engine.py` em Python puro (contrato `ChallengeDefinition`/`ChallengeResult`, validação das regras clicáveis, feedback localizado PT-BR/EN/JA e 3 níveis de dica) e testes unitários em `tests/` (15/15 passando).
- [ ] 3.4 Criar a tela `game/screens/laptop_challenge.rpy` ("Notebook do Estagiário") com montador visual de regras clicáveis integrado ao motor e às dicas progressivas em 3 níveis.

## Fase 4 — Capítulo 0 Jogável e Placeholders
- [ ] 4.1 Adicionar placeholders padronizados para cenários, sprites da Sênior e painel estilo mangá do Prólogo.
- [ ] 4.2 Escrever o roteiro completo de `game/chapters/ch00_prologue.rpy` seguindo o loop em 4 batidas (Perrengue -> Explicação -> Desafio -> Recompensa/Afinidade).
- [ ] 4.3 Jogar o Capítulo 0 de ponta a ponta no Ren'Py, testar erros/dicas/save-load e registrar ajustes para o Arco 1 (Python).
