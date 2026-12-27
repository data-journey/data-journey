# Proposta: Fechamento do Gate 3A do Capítulo 0 (auditoria do ciclo de vida)

## Por quê

Em 25/12/2026 duas direções sêniores (Game Design e UI/UX) auditaram o ciclo de vida do projeto. Diagnóstico:

- O projeto está declarado na **Fase 3 (Vertical Slice)**, mas o **Gate 3A nunca fechou** (tarefa 4.3 de `bootstrap-chapter-0-prototype` aberta) e o **Gate 3B tem zero sessões de playtest** (`playtest-log.md`).
- Mesmo assim, o pipeline já se comporta como lançamento: 3 tags alpha (`v0.1.0` a `v0.1.2-alpha`) e um job `itch` no CI que publica **qualquer** tag `v*` sem checar Stage Gate.
- O escopo do Cap. 0 cresceu (trio de desafios, 2 extras de treino, Cartão de Missão, menu Desafios, 12 painéis) sem reclassificação no MoSCoW, e o checklist QA-01..07 ainda testa só o Filtro de Mochila.
- Há 4 mudanças com aceite manual pendente ao mesmo tempo, nenhuma arquivada, código sem spec (`next_replay_target`, `remaining_chapter_affinity`) e divergências entre spec e telas (glifos, larguras de coluna, tela final pensada para 1 desafio).
- Pela ótica de UI/UX faltam máquina e contrato: sem escala tipográfica/espaçamento, sem QA visual, sem teste de glifos e de contraste, e com duas fontes da verdade para o dourado SSR.

Esta mudança transforma cada achado em uma **issue independente** (`G3A-xx`) com âncora, correção esperada e cenário de aceite, e reúne todos os aceites manuais pendentes num **único `gate.md`**, que vira a definição de pronto do Gate 3A.

## O que muda

- **Grupo P — Processo e Stage Gate:** `G3A-P1` a `G3A-P7` (trava de publicação no CI, checklist QA-01..10, gate unificado, MoSCoW, Doc-Sync do código sem spec, contradições de tarefa, arquivamento).
- **Grupo U — UI/UX:** `G3A-U1` a `G3A-U8` (ViewModel da tela final do trio, Doc-Sync de glifos/colunas, `dj_cell` + tuplas de colunas, glifos sem duplo sentido, atalho de fechar único, contraste, `alt` do Guia Mangá, botão de passo).
- **Grupo Q — Ferramentas de QA:** `G3A-Q1` a `G3A-Q3` (teste de glifos, sonda manual de screenshots, kit de playtest + log de tempo em debug).
- **Grupo A — Assets:** `G3A-A1` a `G3A-A2` (versionar painéis p5–p12 com origem coerente, compressão).
- **Grupo D — Decisões do criador:** `G3A-D1` a `G3A-D5`, **bloqueadas** até aprovação. Cada uma traz a opção recomendada; a aprovada é registrada aqui e no spec afetado (Doc-Sync).

Ordem recomendada: D (decidir) → P → U → Q → A → Fechamento. Uma issue = um commit.

## Fora de escopo

- **Congelamento de features (se D1 for aprovada):** nenhuma tela, desafio ou mecânica nova no Cap. 0 até o Gate 3B; só bugs, QA e Doc-Sync.
- Escala tipográfica completa `DJ_TEXT_*`/`DJ_SPACE_*` (vai para o Backlog, depois do playtest, para não mexer em layout sem dados).
- BGM/SFX, sprite `lia_blush`, tradução EN/JA das falas e voz JP (continuam na Fase 4B de `bootstrap-chapter-0-prototype`).
- Moldura PixelNeko OS (`add-notebook-os-frame`), estacionada nesta proposta e **retomada em 2026-12-25 a pedido do criador**: entra no M1.

## Capacidades impactadas

- **Nova (delta spec):** `ch00-gate-3a` — requisitos verificáveis de cada issue.
- **Doc-Sync em specs vivos:** `game-concept` (MoSCoW), `dev-workflow` (trava de release, gate obrigatório por mudança, teste de glifos/contraste), `ui-ux-wireframes` (tela final do trio, requisito "Tokens e Estilos"), `manga-assets-pipeline` (paleta, prompts, compressão), `progression-and-affinity` (resumo do capítulo, treino em save novo), `chapter-gameplay-loop` (tamanho do loop).
- **Doc-Sync em mudanças ativas:** `bootstrap-chapter-0-prototype` (`ch00-qa-gate`, tarefas 4.3/4.4), `add-ch00-challenge-trio` (spec e `ui-wireframes.md`), `add-challenge-mission-briefing`, `add-training-challenges-menu`, `fix-ch00-session1-gaps`.
- **Depende de:** nada. **Desbloqueia:** tarefa 4.3 (Gate 3A) de `bootstrap-chapter-0-prototype`, F1/F2 de `fix-ch00-session1-gaps` e o arquivamento de trio, briefing e treino.
