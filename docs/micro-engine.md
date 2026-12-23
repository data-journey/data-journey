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
| `ChallengeDefinition` | Dados imutáveis do desafio. Campos-chave: `mode` (qual tela), `hints`, `walkthrough`, `reward_mentors`, `awards_affinity`, `max_failed_tests_for_s`, `sequence_index/total` ("Desafio 2/3") | `contracts.py` |
| `ChallengeResult` | Resposta de uma avaliação: `passed`, linhas da tabela, `error_code`, mentora e expressão, `feedback_message`, `mastery_rank` | `contracts.py` |
| `BaseChallengeEngine` | Contrato do motor: atributo `definition`, `default_submission()`, `evaluate(submission, max_hint_tier, language)` | `base.py` |
| `ChallengeRegistry` | Catálogo `challenge_id → motor` | `base.py` |
| `ChallengeSessionBase` | Fluxo comum: Testar → Entregar, dicas 1–3, edição pendente, payload final; `run_state` (`RunState`) diz onde o rascunho está | `session_base.py` |
| `Walkthrough` | O passo a passo da Lia: abre depois da dica 3 + 1 teste errado e nunca muda o rank | `walkthrough.py` |
| `MENTOR_*`, `EXPR_*` | Mentoras, expressões dos sprites, quem entrega cada dica | `mentors.py` |

## O ciclo de uma tentativa

1. A tela abre e cria a Session do desafio (ex.: `LoopSumSession(engine)`), já com o rascunho inicial
   (`default_submission`).
2. O jogador mexe nos blocos. Cada edição chama `self._mark_dirty()`, e o botão Entregar trava até testar de novo.
3. **Testar** → `session.run_tests()` → `engine.evaluate(...)` → `ChallengeResult`:
   - falhou: a mentora definida em `ERROR_MENTOR_DISPATCH` reage com a fala do roteiro para aquele `error_code`;
   - passou: reação `FEEDBACK_PASS_HIGH` (S/A) ou `FEEDBACK_PASS_B` (usou a cola).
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
  rules.py     vocabulário: SLOT_*, opções, ERR_*, prioridade dos erros, ERROR_MENTOR_DISPATCH, simulação pura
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
   acrescente o id em `TRAINING_CHALLENGE_IDS`.
4. Chame no capítulo: `call dj_run_challenge(MEU_ID, MENTOR)`.
5. Testes em `tests/`: caminho certo, cada erro, rascunho inicial falhando pelo motivo certo.

## Receita B: tipo de desafio novo (mecânica nova)

Só quando nenhum tipo existente serve. Antes, a mecânica precisa estar aprovada no OpenSpec.

1. Pasta `game/engines/challenges/<desafio>/` com `rules.py`, `content.py`, `engine.py`, `session.py`
   (mais `variant.py` se for ter variantes).
2. `rules.py`: constantes nomeadas para tudo (sem string ou número solto), um `ERR_*` por modo de falha,
   `ERROR_PRIORITY` (qual erro mostrar primeiro), `ERROR_MENTOR_DISPATCH` (quem reage e com que cara).
3. `engine.py`: `class MeuEngine(BaseChallengeEngine)` com o atributo `definition`, `default_submission()` e
   `evaluate()`. Só avaliação, determinística, Python puro.
4. `session.py`: `class MinhaSession(ChallengeSessionBase)` com `current_submission()`,
   `_restore_starter_draft()`, `hint_mentor()` e as ações de edição (sempre chamando `_mark_dirty()`).
5. Novo `MODE_*` em `core/contracts.py`, com a tela correspondente em `CHALLENGE_SCREEN_BY_MODE` (`registry.py`).
6. Tela `game/screens/laptop_<modo>_challenge.rpy` (1 por arquivo), com o mesmo esqueleto das outras:
   `use dj_challenge_header(...)`, `use dj_mentor_card(...)`, botões com `DJInvoke(session.metodo)`.
   **Nunca** use `Function(...)`: o retorno fecharia a tela.
7. Textos de interface em `_()` com tradução em `game/tl/`.
8. Testes: um arquivo em `tests/` que importe cada módulo novo. O `tools/repo_rules.py` reprova módulo sem teste.

## Atributo, property, `cached_property` ou `Enum`?

| O valor… | Use | Exemplo |
|---|---|---|
| nunca muda depois que o objeto nasce | **atributo** no `__init__` (ou de classe) | `engine.definition`, `engine.items` (tupla), `session.file_label` |
| é calculado uma vez de dados imutáveis | **`functools.cached_property`** | `LoopVariant.error_slot` |
| depende de estado que muda a cada clique | **`@property`** | `walkthrough.is_showing`, `session.passed_count` |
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
