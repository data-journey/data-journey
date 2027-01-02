---
name: challenge-engine
description: >-
  Regras do Data Journey para criar ou mudar qualquer desafio de código do Notebook
  (Arcos 0–6): cada desafio ensina exatamente 1 conceito novo do currículo e é montado
  sobre a micro-engine existente (BaseChallengeEngine, ChallengeDefinition/Result,
  ChallengeRegistry, ChallengeSessionBase, MasteryService/BondService, datasets canônicos,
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
5. **Dados:** só as 5 tabelas canônicas (`items`, `players`, `banners`, `summons`, `server_events`) via `game/engines/data/datasets.py`. Nunca crie um dataset paralelo; se faltar coluna ou linha, estenda o canônico e ajuste os testes dele.

Sem esses 5 itens aprovados pelo criador, não implemente.

**Exceção — treino:** um desafio que só aparece no menu "Desafios" (modo treino) pode **revisar** um conceito já ensinado, desde que traga uma variação (twist) e responda os itens 2–5. Desafio da história continua com exatamente 1 conceito novo.

## 2. O que já existe (use, não recrie)

| Precisa de… | Use | Onde |
|---|---|---|
| Interface do motor | `BaseChallengeEngine` (atributos `definition`, `feedback_messages`, `error_mentors`, `pass_mentors`; `default_submission`, `pending_rows`, `evaluate`, `get_title/prompt/hint`; `_failure`/`_success` montam o resultado) | `game/engines/core/base.py` |
| Metadados e resultado | `ChallengeDefinition` (com `pretest_mentor` + `pretest_message`), `ChallengeResult`, linha base `ResultRow` (dataclass congelado; cada desafio herda com seus campos) | `game/engines/core/contracts.py` |
| Texto em 3 idiomas | dicts `{LANG_PT_BR, LANG_EN, LANG_JA}` + `resolve_localized`, `normalize_language` | `game/engines/core/contracts.py` |
| Ler o payload de conclusão | `read_max_hint_tier`, `read_failed_attempts` e as chaves `PAYLOAD_*` | `game/engines/core/contracts.py` |
| Fluxo da tela (Testar → Entregar, dicas, edição pendente, payload) | `ChallengeSessionBase` — a Session do desafio herda e só implementa `current_submission`, `_restore_starter_draft`, `_is_draft_valid` e as ações de edição | `game/engines/core/session_base.py`, `run_state.py` |
| Código editado linha a linha (seletor, cursor, linhas editadas) | `CodeEditorSession`: a Session implementa `code_lines`, `line_options` e `_apply_option`; na tela, `use dj_ide_window(...)` com as colunas do terminal no bloco | `game/engines/core/code_editor.py`, `game/screens/dj_ide_window.rpy` |
| Card da mentora (fala, tom, tremida, motivo do Entregar travado) | `session.mentor_panel` (`MentorPanel`: `content`, `tone`, `should_shake`, `completion_blocker`); erro que treme vai em `shake_error_codes` | `game/engines/core/mentor_panel.py` |
| Rodar Python digitado pelo jogador (Cap. 1 em diante) | `run_code(source)` → `RunOutcome` (`output`, `variables`, `error`); frase do erro nos 3 idiomas em `describe_error(error, language)`. Comando novo entra na lista de `syntax_rules.py`, com teste | `game/engines/python_runner/`, `game/engines/screenplay/python_errors.py` |
| Escrever um pedaço por linha, digitando ou com blocos (1.1 em diante) | motor herda `TypedPieceEngine` (`slots`, `given_lines`, `PieceSlot.lines_above` e `closing_lines` para linhas prontas, só de leitura, antes, entre e depois do trecho editável, `block_code`, `expected_rows`, `flagged_line_id`) e usa `tested_row` e `first_match`; Session herda `TypedEditorSession`; 1 linha em `SESSION_BY_CHALLENGE` (`registry.py`); tela `laptop_typed_challenge`. Exemplos: `challenges/greeting_label/` (2 linhas) e `welcome_message/` (1 linha dada + 1 editável), `clean_name/` (linhas dadas nas duas pontas) e `read_error/` (erro do Python na tela: `traceback_lines`). Se o mesmo arquivo roda com vários dados fixos, herde `FixedCasesEngine` (`cases`, `block_codes`, `expected_text` e `find_error`): `total_gems/` e `goal_check/`. Se um caso deve parar com um erro certo, use `reward_expected_error`: `first_assert/` e `skip_blank/`. Linha inteira em branco com recuo pronto (prefixo): `player_status/`. Recuo feito pelo jogador (1.7 em diante): `PieceSlot.max_indent` > 0, Tab/Shift+Tab e botões `→`/`←`, `session.indent_line`; exemplo `player_stack/` | `game/engines/core/typed_engine.py`, `fixed_cases.py`, `typed_editor.py`, `game/screens/dj_typed_lines.rpy` |
| Tabela de resultado (linhas, contador, animação) | `session.results` (`ResultTable`: `rows`, `passed_count`, `case_count`, `row_anim`) | `game/engines/core/result_table.py` |
| Rótulos curtos da tela ("dentro do for", nome do caso, motivo do bloqueio) | `POSITION_LABELS`, `ENTERED_LABELS`, `CASE_LABELS`, `BLOCKER_*` | `game/engines/screenplay/ui_labels.py` |
| Medidas do editor (altura da linha, onde o seletor abre) | `resolve_editor_metrics`, `resolve_picker_top` | `game/engines/core/editor_layout.py` |
| Registrar o desafio | 1 linha em `build_default_registry()` | `game/engines/registry.py` |
| Qual tela abre o desafio | mapa `mode → screen` + `screen_for_challenge(challenge_id)` | `game/engines/registry.py` |
| Maestria S/A/B, teto de pontos por desafio e rank do capítulo | `MasteryService` (`compute_mastery_rank`, `apply_challenge_mastery`, `max_challenge_affinity`, `combine_mastery_ranks`) | `game/engines/progression/services/mastery.py` |
| Tela final do capítulo (Rank por desafio, alvo do replay, dica) | `build_chapter_summary` + nome curto em `CHALLENGE_SHORT_NAMES` | `game/engines/progression/chapter_summary.py`, `game/engines/screenplay/ui_labels.py` |
| Repartir os pontos entre as mentoras | `AffinityRewardService.distribute_challenge_affinity` | `game/engines/progression/services/rewards.py` |
| Rank de vínculo 0–5, barra de progresso, Bond Events liberados | `BondService` | `game/engines/progression/services/bond.py` |
| Desafio que não dá afinidade | `ChallengeDefinition(awards_affinity=False)` | `game/engines/core/contracts.py` |
| Rank S contra força bruta | `ChallengeDefinition(max_failed_tests_for_s=N)` (a Session e `record_challenge_completion` já aplicam) | `game/engines/core/contracts.py`, `game/engines/progression/services/mastery.py` |
| Passo a passo da Lia para quem não conseguiu | `ChallengeDefinition(walkthrough=...)` (4 passos com foco); o `Walkthrough` (em `session.walkthrough`) e o `dj_mentor_card` já fazem o resto | `game/engines/core/walkthrough.py`, `game/screens/dj_mentor_card.rpy` |
| Outro desafio do mesmo tipo (filtro ou laço) | 1 `FilterVariant` ou `LoopVariant` novo em arquivo próprio (conteúdo só), registrado com `BackpackFilterEngine(variant=...)` / `LoopSumEngine(variant=...)` | `game/engines/challenges/backpack_filter/variant.py`, `game/engines/challenges/loop_sum/variant.py`; exemplos em `game/engines/challenges/training_extras/` |
| Desafio no menu "Desafios" (treino) | 1 id em `TRAINING_CHALLENGE_IDS`; `TrainingService` grava em persistent e entrega 1 vez por save | `game/engines/registry.py`, `game/engines/progression/services/training.py` |
| Mentoras, expressões, chaves de acerto, quem entrega cada dica e quem comemora | `MENTOR_*`, `EXPR_*`, `FEEDBACK_PASS_*`, `HINT_MENTOR_DISPATCH`, `PASS_MENTORS_YARA/LIA` | `game/engines/core/mentors.py` |
| Desafio em sequência no capítulo | `ChallengeDefinition(sequence_index, sequence_total)` → chip "DESAFIO n DE m" | `game/engines/core/contracts.py` |
| Simular código sobre `items` | tokens de condição, posições no laço, `matches`, `items_by_ids`, erros comuns | `game/engines/challenges/shared/item_code.py` |
| Mostrar código ou fala com `[`/`{` | `escape_renpy_text`, `highlight_code_line`, `inline_code_markup` (na tela: `dj_code_markup`, `dj_message_markup`) | `game/engines/challenges/shared/code_display.py`, `game/screens/dj_challenge_helpers.rpy` |
| Chamar o desafio no roteiro | `call dj_run_challenge(challenge_id) from after_<challenge_id>` | `game/screens/dj_screen_bridge.rpy` |
| Botão que chama método da Session | `DJInvoke(session.metodo, ...)` (nunca `Function`) | `game/screens/dj_screen_bridge.rpy` |
| Registrar conclusão / replay | `record_challenge_completion` (aplica no save o `CompletionOutcome` de `ChallengeCompletionService.settle`) | `game/state/player_state.rpy`, `game/engines/progression/services/completion.py` |
| Sair da tela (replay, treino, história) e confirmar antes | `resolve_exit_route`, `needs_exit_confirmation` | `game/engines/core/exit_route.py` |
| Visual da tela | `use dj_ide_window(...)` (já traz barra, projeto, editor, chat e rodapés); helpers de status/moldura/ATL; estilos `dj_btn_*`, `DJ_*` | `game/screens/dj_ide_window.rpy`, `dj_challenge_helpers.rpy`, `game/gui.rpy` |
| Fatos comuns do Cap. 0 (arco, tamanho da sequência, limite do S) | `ARC_INDEX_CH00`, `CH00_SEQUENCE_TOTAL`, `CH00_MAX_FAILED_TESTS_FOR_S` | `game/engines/challenges/shared/chapter_00.py` |
| Teoria antes do desafio | `call dj_run_manga_panel(note_id) from after_<note_id>` + `GlossaryCatalog`; a tela usa `MangaDeckSession` | `game/screens/dj_screen_bridge.rpy`, `game/engines/data/glossary.py` (catálogo), `glossary_model.py` (ids + tipos), `glossary_ch00.py` (verbetes do capítulo), `game/engines/manga_guide/deck_session.py` |

## 2.1 Onde cada coisa mora (organização de `game/engines/`)

```
game/engines/
  core/          contratos, BaseChallengeEngine, ChallengeSessionBase, RunState e as peças compostas
                 na Session (Walkthrough, MentorPanel, ResultTable), mentoras
  data/          datasets canônicos e glossário (catálogo)
  manga_guide/   ViewModel da tela do Guia Mangá (MangaDeckSession)
  python_runner/ executor seguro do Python digitado: syntax_rules (o que é permitido), instrument (freios no
                 código), limits, operations, errors e runner (`run_code`)
  progression/
    services/      1 serviço por responsabilidade: mastery.py (Rank S/A/B e teto), rewards.py (divisão
                   entre mentoras), bond.py (vínculo 0–5 e Bond Events), training.py (modo treino)
    roles.py       catálogo de cargos do jogador (dados, não serviço)
  challenges/
    shared/        tokens de código sobre `items`, destaque de sintaxe e fatos comuns de um capítulo (chapter_00.py)
    <desafio>/     1 pasta por tipo de desafio (ex.: backpack_filter, loop_sum, fix_functions)
    training_extras/  variantes só de conteúdo para o modo treino
  screenplay/    o roteiro: TODAS as falas dos desafios: chapter_00.py e training.py; do Cap. 1 em diante, 1 pasta por capítulo com 1 arquivo por episódio (chapter_01/ep1.py)
                 + lines.py (say/line/step/walkthrough/ChallengeLines) + ui_labels.py (rótulos curtos da tela)
  registry.py    só monta o catálogo (composição) e o mapa modo → tela
```

Cada pasta de desafio separa as responsabilidades em módulos pequenos, nesta ordem de dependência (nunca ao contrário):

| Módulo | Responsabilidade única |
|---|---|
| `rules.py` | vocabulário: ids de opção/slot/linha (opção é sempre um token semântico, nunca índice), códigos `ERR_*` (toda opção errada tem um), prioridade de erros, mentora por erro, dataclasses congelados das linhas que a tela lê, funções puras de simulação |
| `content.py` | monta o desafio: `ChallengeDefinition` (ids, mentora, Maestria) e variante padrão, plugando os textos do roteiro (`engines/screenplay/`); nenhum texto escrito aqui |
| `variant.py` | (se o tipo aceita variantes) o dataclass de conteúdo que o motor recebe |
| `engine.py` | `XxxEngine(BaseChallengeEngine)`: só avaliação e diagnóstico |
| `session.py` | `XxxSession(CodeEditorSession)` (ou `ChallengeSessionBase`, se não edita linhas de código): só as ações de edição da tela e o rascunho |

Regras: arquivo novo de desafio nunca vai solto na raiz de `game/engines/`; um módulo com motor **e** sessão **e** textos é uma god class em formação, então divida. Estado que tem regras próprias (ex.: o passo a passo) vira uma classe pequena em `core/` composta na Session, não mais métodos na base. Serviço também: um serviço por responsabilidade, dentro de uma pasta `services/` (ex.: `progression/services/` tem `MasteryService`, `AffinityRewardService`, `BondService`), nunca um serviço único que cresce com tudo. **Atributo x property:** valor fixo depois do `__init__` é atributo (`self.definition = ...`, `self.items = tuple(...)`), nunca `@property` que só devolve outro campo; valor calculado uma vez de dados imutáveis é `functools.cached_property`; `@property` só para valor derivado de estado que muda; vários booleanos sobre as mesmas variáveis viram um `Enum` com 1 property (ex.: `RunState` em `session.run_state`, lido por tabelas de despacho). **Falas só no roteiro:** todo texto mostrado ao jogador num desafio (título, enunciado, fala antes do 1º teste, dicas 1–3, passo a passo, reação por erro e de aprovação) vai num `ChallengeLines` em `game/engines/screenplay/<capitulo>/ep<n>.py`, na ordem da tela. Fala com dono usa `say(MENTOR_X, pt_br=..., en=..., ja=...)` (o nome não entra no texto: o painel já mostra); texto sem dono usa `line(...)`; o passo a passo é `walkthrough(step(foco, ...), ...)`, na ordem (o painel mostra "PASSO N/M"). Extra de treino reaproveita a fala do capítulo por referência (`LOOP_SUM.feedback[ERR_X]`), nunca por cópia. `tests/test_screenplay.py` barra idioma faltando e erro sem fala. O `tools/repo_rules.py` exige um teste importando cada módulo (caminho com pontos, ex.: `engines.core.walkthrough`). **Linhas e opções da tela são dataclasses congelados** (`row.status`, nunca `row["status"]`). **Save-safe:** Sessions e dataclasses vão para o save enquanto a tela está aberta; o caminho do módulo de cada um está fixado em `SAVED_CLASS_MODULES` (`tests/test_review_invariants.py`): mover ou renomear quebra saves antigos, então só com nota de incompatibilidade no release.

## 3. Receita para um desafio novo

1. Spec aprovado (seção 1) na mudança ativa.
2. Pasta `game/engines/challenges/<desafio>/` (seção 2.1). Constantes nomeadas em `rules.py` (`ERR_*`, opções) e `content.py` (`CHALLENGE_ID_*`); os textos vão no roteiro `game/engines/screenplay/<capitulo>/ep<n>.py`. Zero string ou número mágico.
3. Motor `XxxEngine(BaseChallengeEngine)` 100% Python puro em `engine.py`: avaliação determinística, um código de erro por modo de falha, prioridade de erros em tupla, mentora/expressão por erro em dict de despacho.
4. Session `XxxSession(CodeEditorSession)` em `session.py`: `code_lines`, `line_options`, `_apply_option` e o rascunho (desafio sem linhas de código herda `ChallengeSessionBase`); em ação própria, marque edição com `self._mark_dirty()`.
5. Registro + modo → tela em `game/engines/registry.py`.
6. Tela `game/screens/laptop_<modo>_challenge.rpy` (1 tela por arquivo), irmã visual da tela do desafio 1, recebendo `challenge_id` e `is_replay`.
7. Testes em `tests/` para motor e Session: caminho feliz, cada código de erro, entrada inválida, edição pendente bloqueia Entregar, Maestria por dica, payload.
8. `_()` em todo texto de tela + entradas em `game/tl/english/` e `game/tl/japanese/`.
9. `python tools/qa_gate.py` verde e Doc-Sync do OpenSpec.

## 4. Melhorar a engine em vez de copiar

- Se um desafio precisa de algo que **dois desafios** vão usar, isso vai para a peça compartilhada (`core/`, `progression/`, `challenges/shared/`, `registry.py`, ponte `.rpy`), com teste, no mesmo commit. Nunca uma cópia local "só desta vez".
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
