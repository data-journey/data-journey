---
name: challenge-engine
description: >-
  Regras do Data Journey para criar ou mudar qualquer desafio de código do Notebook
  (Arcos 0–6): cada desafio ensina exatamente 1 conceito novo do currículo e é montado
  sobre a micro-engine existente (BaseChallengeEngine, ChallengeDefinition/Result,
  ChallengeRegistry, ChallengeSessionBase, ProgressionService, datasets canônicos,
  DJInvoke e dj_run_challenge), estendendo a peça compartilhada em vez de recriá-la.
  Use sempre que for desenhar, implementar, revisar ou depurar um desafio, motor,
  Session ou tela de desafio em game/engines/ ou game/screens/.
---

# Micro-Engine de Desafios — Ensinar 1 Coisa, Reaproveitar Tudo

Esta skill é específica do Data Journey. Ela complementa `level-design` (como desenhar o desafio) e `renpy-dev` (como escrever Ren'Py): aqui fica **o que já existe e precisa ser reutilizado**.

## 1. Contrato de aprendizado (antes de qualquer código)

Todo desafio DEVE responder, no spec da mudança em `openspec/changes/<change>/`:

1. **Qual conceito novo ele ensina?** Exatamente 1, tirado da linha do arco em `openspec/specs/learning-curriculum/spec.md`. Se o desafio pede 2 conceitos novos, divida em 2 desafios.
2. **O que o jogador já sabe ao entrar** (desafios anteriores) e **o que sai sabendo**.
3. **Qual erro típico do mundo real o rascunho inicial mostra** no 1º Testar (o rascunho sempre vem quebrado de um jeito que ensina).
4. **Dicas em 3 níveis** (conceito → andaime → quase a resposta) e **falas de erro diagnósticas**, uma por código de erro, em `pt_br`, `en` e `ja`.
5. **Dados:** só as 5 tabelas canônicas (`items`, `players`, `banners`, `summons`, `server_events`) via `game/engines/datasets.py`. Nunca crie um dataset paralelo; se faltar coluna ou linha, estenda o canônico e ajuste os testes dele.

Sem esses 5 itens aprovados pelo criador, não implemente.

**Exceção — treino:** um desafio que só aparece no menu "Desafios" (modo treino) pode **revisar** um conceito já ensinado, desde que traga uma variação (twist) e responda os itens 2–5. Desafio da história continua com exatamente 1 conceito novo.

## 2. O que já existe (use, não recrie)

| Precisa de… | Use | Onde |
|---|---|---|
| Interface do motor | `BaseChallengeEngine` (`definition`, `default_submission`, `evaluate`, `get_title/prompt/hint`) | `game/engines/base.py` |
| Metadados e resultado | `ChallengeDefinition`, `ChallengeResult` | `game/engines/contracts.py` |
| Texto em 3 idiomas | dicts `{LANG_PT_BR, LANG_EN, LANG_JA}` + `resolve_localized`, `normalize_language` | `game/engines/contracts.py` |
| Ler o payload de conclusão | `read_max_hint_tier`, `read_failed_attempts` e as chaves `PAYLOAD_*` | `game/engines/contracts.py` |
| Fluxo da tela (Testar → Entregar, dicas, edição pendente, painel da mentora, payload) | `ChallengeSessionBase` — a Session do desafio herda e só implementa o que é dele | `game/engines/session_base.py` |
| Registrar o desafio | 1 linha em `build_default_registry()` | `game/engines/registry.py` |
| Qual tela abre o desafio | mapa `mode → screen` + `screen_for_challenge(challenge_id)` | `game/engines/registry.py` |
| Maestria S/A/B e afinidade anti-farm | `ProgressionService` (`compute_mastery_rank`, `apply_challenge_mastery`, `distribute_challenge_affinity`, `combine_mastery_ranks`) | `game/engines/progression.py` |
| Desafio que não dá afinidade | `ChallengeDefinition(awards_affinity=False)` | `game/engines/contracts.py` |
| Rank S contra força bruta | `ChallengeDefinition(max_failed_tests_for_s=N)` (a Session e `record_challenge_completion` já aplicam) | `game/engines/contracts.py`, `game/engines/progression.py` |
| Passo a passo da Lia para quem não conseguiu | `ChallengeDefinition(walkthrough=...)` (4 passos com foco); a Session e o `dj_mentor_card` já fazem o resto | `game/engines/session_base.py`, `game/screens/dj_mentor_card.rpy` |
| Outro desafio do mesmo tipo (filtro ou laço) | 1 `FilterVariant` ou `LoopVariant` novo em arquivo próprio (conteúdo só), registrado com `BackpackFilterEngine(variant=...)` / `LoopSumEngine(variant=...)` | `game/engines/backpack_filter_engine.py`, `game/engines/loop_sum_engine.py` |
| Desafio no menu "Desafios" (treino) | 1 id em `TRAINING_CHALLENGE_IDS`; `TrainingService` grava em persistent e entrega 1 vez por save | `game/engines/registry.py`, `game/engines/training.py` |
| Desafio em sequência no capítulo | `ChallengeDefinition(sequence_index, sequence_total)` → chip "DESAFIO n DE m" | `game/engines/contracts.py` |
| Simular código sobre `items` | tokens de condição, posições no laço, `matches`, `items_by_ids`, erros/mentoras comuns | `game/engines/item_code.py` |
| Mostrar código ou fala com `[`/`{` | `escape_renpy_text`, `highlight_code_line`, `inline_code_markup` (na tela: `dj_code_markup`, `dj_message_markup`) | `game/engines/code_display.py`, `game/screens/dj_challenge_helpers.rpy` |
| Chamar o desafio no roteiro | `call dj_run_challenge(challenge_id)` | `game/screens/dj_screen_bridge.rpy` |
| Botão que chama método da Session | `DJInvoke(session.metodo, ...)` (nunca `Function`) | `game/screens/dj_screen_bridge.rpy` |
| Registrar conclusão / replay | `record_challenge_completion` | `game/state/player_state.rpy` |
| Visual da tela | `use dj_challenge_header(...)` + `use dj_mentor_card(...)`; helpers de status/moldura/ATL; estilos `dj_btn_*`, `DJ_*` | `game/screens/dj_challenge_header.rpy`, `dj_mentor_card.rpy`, `dj_challenge_helpers.rpy`, `game/gui.rpy` |
| Teoria antes do desafio | `call dj_run_manga_panel(note_id)` + `GlossaryCatalog` | `game/screens/dj_screen_bridge.rpy`, `game/engines/glossary.py` |

## 3. Receita para um desafio novo

1. Spec aprovado (seção 1) na mudança ativa.
2. Constantes nomeadas no topo do motor: `CHALLENGE_ID_*`, `MODE_*`, `ERR_*`, opções. Zero string ou número mágico.
3. Motor `XxxEngine(BaseChallengeEngine)` 100% Python puro em `game/engines/`: avaliação determinística, um código de erro por modo de falha, prioridade de erros em tupla, mentora/expressão por erro em dict de despacho.
4. Session `XxxSession(ChallengeSessionBase)`: só as ações de edição do desafio (ciclar, mover, escolher linha…) e o rascunho; marque edição com `self._mark_dirty()`.
5. Registro + modo → tela em `registry.py`.
6. Tela `game/screens/laptop_<modo>_challenge.rpy` (1 tela por arquivo), irmã visual da tela do desafio 1, recebendo `challenge_id` e `is_replay`.
7. Testes em `tests/` para motor e Session: caminho feliz, cada código de erro, entrada inválida, edição pendente bloqueia Entregar, Maestria por dica, payload.
8. `_()` em todo texto de tela + entradas em `game/tl/english/` e `game/tl/japanese/`.
9. `python tools/qa_gate.py` verde e Doc-Sync do OpenSpec.

## 4. Melhorar a engine em vez de copiar

- Se um desafio precisa de algo que **dois desafios** vão usar, isso vai para a peça compartilhada (`ChallengeSessionBase`, `contracts`, `progression`, `registry`, ponte `.rpy`), com teste, no mesmo commit. Nunca uma cópia local "só desta vez".
- Antes de escrever um helper, procure (`Grep`) por um equivalente em `game/engines/` e `game/screens/`.
- Mudou a engine compartilhada? Rode os testes de **todos** os desafios e registre a mudança em `openspec/specs/in-game-tech-engines/spec.md`.
- Atualize a tabela da seção 2 desta skill (e rode `python tools/sync_agent_mirrors.py`) sempre que uma peça nova entrar na engine.

## 5. Proibido

- Lógica de avaliação, Maestria ou afinidade dentro de `.rpy`.
- Uma segunda regra de Maestria, de afinidade ou de idioma.
- `Function(...)` em botão de desafio (vaza retorno para `call_screen`); use `DJInvoke`.
- Estado do desafio em `default` fora de `game/state/` ou objetos não-primitivos persistidos no save.
- Penalizar o jogador por testar: a maior dica usada define a Maestria; o único freio é `max_failed_tests_for_s` (tira só o S, nunca bloqueia nem dá Game Over).
- Desafio sem saída: sempre há dica 3 que chega perto da resposta e um botão de restaurar o rascunho.
