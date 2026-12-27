# Micro-engine de desafios

Todo desafio do Notebook roda na mesma máquina: **Definition → Engine → Session → Tela**.
Um desafio novo só escreve o que é dele: regra, conteúdo e falas. O resto vem pronto.

```
ChallengeDefinition  o "cartão" do desafio: id, capítulo, mentora, modo, textos, regras de Maestria
        │
BaseChallengeEngine  avalia uma tentativa e devolve ChallengeResult (passou? qual erro? quem reage?)
        │
ChallengeSessionBase o estado da tela: rascunho, testar, dicas, passo a passo, entregar
        │
laptop_*.rpy         a tela: só mostra a Session e chama métodos dela com DJInvoke
```

## As peças compartilhadas (`game/engines/core/`)

| Peça | O que faz | Arquivo |
|---|---|---|
| `ChallengeDefinition` | Dados imutáveis do desafio. Campos-chave: `mode` (qual tela), `hints`, `pretest_mentor` + `pretest_message` (a fala antes do 1º teste), `walkthrough`, `reward_mentors`, `awards_affinity`, `max_failed_tests_for_s`, `sequence_index/total` ("Desafio 2/3") | `contracts.py` |
| `ChallengeResult` | Resposta de uma avaliação: `passed`, linhas da tabela (`rows_preview`, dataclasses congelados filhos de `ResultRow`), `error_code`, mentora e expressão, `feedback_message`, `mastery_rank` | `contracts.py` |
| `BaseChallengeEngine` | Contrato do motor: atributos `definition`, `feedback_messages`, `error_mentors`, `pass_mentors`; `default_submission()`, `pending_rows()` (a tabela antes do 1º teste), `evaluate(...)`. Os helpers `_failure(error_code, rows, language)` e `_success(rows, max_hint_tier, language)` montam o `ChallengeResult` com a mentora e a fala certas | `base.py` |
| `ChallengeRegistry` | Catálogo `challenge_id → motor` | `base.py` |
| `ChallengeSessionBase` | Fluxo comum: Testar → Entregar, dicas 1–3, edição pendente, payload final; `run_state` (`RunState`) diz onde o rascunho está | `session_base.py`, `run_state.py` |
| `CodeEditorSession` | A Session de todo desafio com código na tela: implemente `code_lines()`, `line_options()` e `_apply_option()`; abrir, escolher e fechar versões já vem pronto | `code_editor.py` |
| `MentorPanel` (`session.mentor_panel`) | O card da mentora: `content(language)`, `tone`, `should_shake`, `completion_blocker(language)` | `mentor_panel.py` |
| `ResultTable` (`session.results`) | A tabela de resultado: `rows()`, `passed_count`, `case_count`, `row_anim(row)` | `result_table.py` |
| `Walkthrough` (`session.walkthrough`) | O passo a passo da Lia: abre depois da dica 3 + 1 teste errado e nunca muda o rank | `walkthrough.py` |
| `MENTOR_*`, `EXPR_*`, `PASS_MENTORS_*` | Mentoras, expressões dos sprites, quem entrega cada dica e quem comemora o acerto | `mentors.py` |

`MentorPanel`, `ResultTable` e `Walkthrough` são peças **compostas** dentro da Session (não métodos na
classe base): cada uma tem uma regra só e lê o estado da Session.

As linhas da tabela, as linhas de código e as opções que a tela mostra são **dataclasses congelados**
(`FilterRow`, `LoopRow`, `CaseRow`, `EditorLine`, `LineOption`…), lidos na tela como atributo
(`row.status`), nunca como `row["status"]`. Opções são identificadas por **token semântico**
(ex.: `POSITION_AFTER_LOOP`), nunca pela posição na lista.

## O ciclo de uma tentativa

1. A tela abre e cria a Session do desafio (ex.: `LoopSumSession(engine)`), já com o rascunho inicial
   (`default_submission`).
2. O jogador clica numa linha ► e escolhe outra versão. Cada edição chama `self._mark_dirty()`, e o botão Entregar trava até testar de novo.
3. **Testar** → `session.run_tests()` → `engine.evaluate(...)` → `ChallengeResult`:
   - falhou: `_failure` usa a mentora de `ERROR_MENTOR_DISPATCH` e a fala do roteiro para aquele `error_code`;
   - passou: `_success` usa `pass_mentors` com a reação `FEEDBACK_PASS_HIGH` (S/A) ou `FEEDBACK_PASS_B` (usou a cola).
4. **Dica** → `session.request_hint()` sobe o nível (nunca desce, nem ao restaurar o código).
5. Depois da dica 3 e de mais um teste errado, aparece o botão do passo a passo (`session.open_walkthrough()`).
6. **Entregar** → `session.build_completion_payload()` devolve um `dict` simples (seguro para save e rollback)
   para o `dj_run_challenge`, que calcula o rank e paga a afinidade.

## Maestria e afinidade (`game/engines/progression/services/`)

| Serviço | Responsabilidade |
|---|---|
| `MasteryService` (`mastery.py`) | Rank: sem dica = S, dica 1–2 = A, dica 3 = B; teto de pontos por rank; rank do capítulo = o pior dos desafios |
| `AffinityRewardService` (`rewards.py`) | Divide os pontos entre as mentoras do desafio (`reward_mentors`) |
| `BondService` (`bond.py`) | Vínculo 0–5, barra de progresso, Bond Events liberados |
| `TrainingService` (`training.py`) | Modo treino: lista, registro e entrega de pontos 1 vez por save |

Repetir um desafio só paga a **diferença** até o teto do melhor rank. Por isso não existe farm.

## A pasta de um tipo de desafio

```
game/engines/challenges/loop_sum/
  rules.py     vocabulário: SLOT_*, opções, ERR_* (em ordem de prioridade), ERROR_MENTOR_DISPATCH, dataclasses das linhas, simulação pura
  content.py   monta a ChallengeDefinition e a variante padrão, plugando as falas do roteiro
  variant.py   LoopVariant: o "cartucho" de conteúdo que o motor recebe
  engine.py    LoopSumEngine: só avalia e diagnostica
  session.py   LoopSumSession: só as ações de edição (ciclar opção, restaurar…)
```

A dependência só vai num sentido: `rules → content → variant → engine → session`. As falas vêm de
`engines/screenplay/` (ver [roteiro.md](roteiro.md)).

### Variantes: o mesmo motor, outro conteúdo

Os tipos que aceitam variante (`FilterVariant`, `LoopVariant`) recebem todo o conteúdo por um dataclass:
itens, opções, rascunho inicial, resposta certa, erros, mentoras e falas. Um desafio novo do mesmo tipo
**não cria motor nem tela**, só uma variante:

```python
EXTRA_SR_STOCK_VARIANT = LoopVariant(definition=..., items=..., slot_options=..., correct_draft=..., ...)

def build_extra_sr_stock_engine() -> LoopSumEngine:
    return LoopSumEngine(variant=EXTRA_SR_STOCK_VARIANT)
```

Os extras do treino (`challenges/training_extras/`) são exatamente isso.

## Receita A: desafio novo de um tipo que já existe

1. Escreva as falas no roteiro (`screenplay/<capitulo>.py`), como em [roteiro.md](roteiro.md).
2. Crie a variante (`FilterVariant` ou `LoopVariant`) com a `ChallengeDefinition` e os dados.
3. Registre em `game/engines/registry.py`: `registry.register(build_meu_engine())`. Se ele entra no modo treino,
   acrescente o id em `TRAINING_CHALLENGE_IDS`; se também paga pontos (só os extras pagam), em `TRAINING_PAID_CHALLENGE_IDS`.
4. Chame no capítulo: `call dj_run_challenge(MEU_ID, MENTOR) from after_<meu_id>`.
5. Testes em `tests/`: caminho certo, cada erro, rascunho inicial falhando pelo motivo certo.
   `tests/test_challenge_fairness.py` já reprova rascunho que nasce certo e posição fixa de opção que resolve tudo.

## Receita B: tipo de desafio novo (mecânica nova)

Só quando nenhum tipo existente serve. Antes, a mecânica precisa estar aprovada no OpenSpec.

1. Pasta `game/engines/challenges/<desafio>/` com `rules.py`, `content.py`, `engine.py`, `session.py`
   (mais `variant.py` se for ter variantes).
2. `rules.py`: constantes nomeadas para tudo (sem string ou número solto), um `ERR_*` por modo de falha
   (toda opção errada tem o seu; `tests/test_review_invariants.py` cobra), a ordem de prioridade dos erros,
   `ERROR_MENTOR_DISPATCH` (quem reage e com que cara) e a linha da tabela como `@dataclass(frozen=True, kw_only=True)`
   filha de `ResultRow`.
3. `engine.py`: `class MeuEngine(BaseChallengeEngine)` com os atributos `definition`, `feedback_messages`,
   `error_mentors`, `pass_mentors`; `default_submission()`, `pending_rows()` e `evaluate()` (que termina em
   `self._failure(...)` ou `self._success(...)`). Só avaliação, determinística, Python puro.
4. `session.py`: `class MinhaSession(CodeEditorSession)` (se o jogador edita linhas de código; senão, `ChallengeSessionBase`) com `current_submission()`,
   `_restore_starter_draft()`, `_is_draft_valid()` (o rascunho de um save antigo ainda só tem opções que existem?) e as ações de edição (sempre chamando `_mark_dirty()`). Rótulos curtos da tela
   ("dentro do for", nome do caso de teste) ficam em `screenplay/ui_labels.py`. Se um erro deve tremer o card,
   ponha o código em `shake_error_codes`.
5. Novo `MODE_*` em `core/contracts.py`, com a tela correspondente em `CHALLENGE_SCREEN_BY_MODE` e a Session em
   `SESSION_BY_MODE` (`registry.py`). A tela abre com `resume_or_create_session(...)`, que preserva o rascunho no load
   e troca o motor gravado no save pelo da versão atual.
6. Tela `game/screens/laptop_<modo>_challenge.rpy` (1 por arquivo), com o mesmo esqueleto das outras:
   `use dj_ide_window(...)` (a janela inteira do NekoCode) com as colunas do terminal no bloco, botões com `DJInvoke(session.metodo)`.
   **Nunca** use `Function(...)`: o retorno fecharia a tela.
7. Textos de interface em `_()` com tradução em `game/tl/`.
8. Testes: um arquivo em `tests/` que importe cada módulo novo. O `tools/repo_rules.py` reprova módulo sem teste.
9. Classe que vai para o save (Session, dataclass de linha) entra em `SAVED_CLASS_MODULES` de
   `tests/test_review_invariants.py`: mudar o caminho dela quebra saves antigos.

## Atributo, property, `cached_property` ou `Enum`?

| O valor… | Use | Exemplo |
|---|---|---|
| nunca muda depois que o objeto nasce | **atributo** no `__init__` (ou de classe) | `engine.definition`, `engine.items` (tupla), `session.file_label` |
| é calculado uma vez de dados imutáveis | **`functools.cached_property`** | `LoopVariant.error_slot` |
| depende de estado que muda a cada clique | **`@property`** | `walkthrough.is_showing`, `session.results.passed_count` |
| é um "modo" com várias faces (vários booleanos sobre as mesmas variáveis) | **`Enum` + 1 property** | `session.run_state` (`RunState.UNTESTED/STALE/FAILED/PASSED`) |

`ChallengeSessionBase.run_state` é a fonte única do ciclo testar/editar. `can_complete`,
`has_untested_edits`, `should_animate_results`, o tom do card e o motivo de "Entregar" travado só leem
dele, por tabelas (`PANEL_TONE_BY_RUN_STATE`, `BLOCKER_BY_RUN_STATE`). Ele é derivado de `last_result`
e `_dirty`, então o save continua guardando só esses campos.

## Regras que o QA Gate cobra

- Nenhum módulo solto na raiz de `game/engines/`.
- `ruff`: complexidade ≤ 8 por função, até 5 argumentos, linha ≤ 120, sem número mágico em comparação.
- Nenhum `renpy.*` dentro de `game/engines/`.
- Todo módulo de `engines/` importado por algum teste.

Referência completa para agentes: `.agents/skills/challenge-engine/SKILL.md`.
