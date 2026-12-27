# Tasks: Correção dos Gaps da Sessão 1 (Capítulo 0)

Uma tarefa = uma issue = um commit. Critério de aceite e âncoras em `specs/ch00-gap-fixes/spec.md`. Toda tarefa segue a "QA obrigatória por issue" do spec.

Legenda de domínio: **[eng]** `game/engines/` + `tests/` · **[state]** `game/state/` · **[screen]** `game/screens*` · **[script]** `game/chapters/` · **[docs]** `openspec/`

## Grupo A — Bloqueia o playtest
- [x] A1 `GAP-A1` Fala de sucesso pelo histórico de tentativas **[eng][state][script]**
- [x] A2 `GAP-A2` Bloquear rollback no Notebook, no Guia Mangá e após `record_challenge_completion`; Caderno e confirmação completados em 2026-12-27 (`N14` de `fix-ch00-gate-3a`) **[screen]**
- [x] A3 `GAP-A3` Texto traduzível fora da fonte mono no Notebook **[screen]**
- [x] A4 `GAP-A4` Enter confirma o nome no Crachá **[screen]** (+ teste do sanitize se mudar)
- [x] A5 `GAP-A5` `current_chapter_label` com `_()` e `!t` + entradas em `tl/` **[script][screen]**
- [x] A6 `GAP-A6` Mover `ch00_rank` / `ch00_lobby_focus` para `game/state/` com constantes; `"B"` → `RANK_B` no Caderno **[state][script][screen]**

## Grupo B — Sistema e consistência
- [x] B1 `GAP-B1` Alinhamento real em `hbox`/`vbox` (HUD, Guia Mangá, Notebook, Crachá) **[screen]**
- [x] B2 `GAP-B2` Rodapé do Guia Mangá sem estouro **[screen]**
- [x] B3 `GAP-B3` Menu rápido ≥ 44 px, toggles com texto, toast respeita `reduce_motion` **[screen][state]**
- [x] B4 `GAP-B4` Barra de progresso de vínculo no Caderno **[eng][screen]**
- [x] B5 `GAP-B5` `key_syntax` em 3 idiomas + `gui.about` em `tl/` **[eng][screen]**
- [x] B6 `GAP-B6` Hex soltos → constantes `DJ_*` **[screen][state]**
- [x] B7 `GAP-B7` "/5" e "/2" vindos do motor **[eng][screen]**
- [x] B8 `GAP-B8` Doc-Sync (`design.md`, QA-05, duração alvo, emojis nos specs) **[docs]**

## Grupo C — Narrativa (usar o agente `narrative-designer` para revisar)
- [x] C1 `GAP-C1` Yara não repete o feedback da tela **[script]**
- [x] C2 `GAP-C2` Convergência para a sala de dados na Escolha 2 **[script]**
- [x] C3 `GAP-C3` Tirar tutorial de UI das falas **[script]**
- [x] C4 `GAP-C4` Yara na entrega do crachá **[script]**
- [x] C5 `GAP-C5` Lia na confissão **[script]**
- [x] C6 `GAP-C6` Falas com cara de IA / ordem didática **[script]**

## Grupo D — Decisões do criador (aprovadas em 2026-12-22 e implementadas)
- [x] D1 `GAP-D1` Equilíbrio de afinidade Yara x Lia — **(a) Escolha 3 sem afinidade + desafio dividido `+1 Yara / +1 Lia` via `distribute_challenge_affinity`** **[eng][script][docs]**
- [x] D2 `GAP-D2` Recompensa do Rank S — **(a) Fala exclusiva da Yara + selo dourado `★ SELO SSR` no Caderno** **[script][screen][docs]**
- [x] D3 `GAP-D3` Mega Evento + união dos incidentes do fórum — **(a) Prazo de 6 semanas + queda do gráfico ligada ao botão + callback `Viu? Nenhum giro grátis.`** **[script][docs]**
- [x] D4 `GAP-D4` Trauma da Yara reduzido a pista — **(a) Pista sutil `...Você apertou 'testar' antes de 'entregar'. Tem sênior que nunca aprendeu isso.`** (texto atual: "Quem promete é quem me dá medo.") **[script][docs]**
- [x] D5 `GAP-D5` Requisito e layout do Menu Principal — **(a) Key art real de Yara e Lia à direita + botão `Continuar` + seletor de idioma** **[docs][screen]**

## Grupo E — Polimento
- [x] E1 `GAP-E1` Confirmação do Resetar **[screen]**
- [x] E2 `GAP-E2` Data do save localizada **[screen]**
- [x] E3 `GAP-E3` Convite para Rank S só no encerramento **[script]**
- [x] E4 `GAP-E4` Resumo final em card **[screen][script]**
- [x] E5 `GAP-E5` Ajustes menores de roteiro **[script]**

## Estado em 22/12/2026
- Grupos A, B, C, D, E e G1 implementados e sincronizados no OpenSpec (`tools/qa_gate.py --fast` verde).
- **Aceite manual pendente no Launcher** (cenários do spec): A2 (rollback no Notebook/Guia Mangá), A3 (Notebook em JA), A4 (Enter no Crachá), B1/B2 (alinhamentos e rodapé), B3 (menu rápido x 3ª linha do diálogo), D1–D5 (toast dividido, `★ SELO SSR`, Menu com Continuar + Yara/Lia), E1 (confirmação do Resetar), E4 (card final), G1 (animação ATL das linhas + Reduzir Movimento).
- Escolhas de menu e falas do Cap. 0 continuam em PT-BR até o *script freeze* (tarefa 4.5).

## Backlog pós-grupo D (Could Have)
- [x] G1 Animação ATL de feedback ao Rodar Testes (itens → MANTER/VENDER, SSR na lixeira), com fallback de "Reduzir Movimento" **[eng][state][screen]** — ver `game-concept` (MoSCoW)

## Fechamento
- [ ] F1 Rodar QA Gate completo (`unittest` + `renpy lint` + QA-01..07) e marcar a tarefa 4.3 de `bootstrap-chapter-0-prototype`. (dono: agente (QA Gate) + criador (teste manual))
- [ ] F2 Arquivar esta mudança em `openspec/changes/archive/` e sincronizar as decisões D1–D5 nos specs vivos. (dono: agente, com OK do criador)
