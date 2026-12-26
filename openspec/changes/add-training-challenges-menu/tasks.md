# Tasks: Menu "Desafios" (modo treino)

Pedido do criador em 2026-12-23. Requisitos em `specs/training-challenges/spec.md`.

Legenda de domínio: **[eng]** `game/engines/` + `tests/` · **[state]** `game/state/` · **[screen]** `game/screens*` · **[docs]** `openspec/`

## Desenho
- [x] 0.1 Decisões do criador registradas (menu principal, teto por desafio, mentora por desafio, Cap. 0 + 2 extras) **[docs]**
- [x] 0.2 Criador confirma o destino dos pontos (aprovado em 2026-12-24: persistent → entra 1 vez por save via toast ao continuar/iniciar jogo) **[docs]**

## Implementação
- [x] 1.1 `TrainingService` (lista, registro, entrega por save) + testes **[eng]** — `game/engines/training.py`, `tests/test_training.py`
- [x] 1.2 Estado e entrega dos pontos **[state]** — `persistent.dj_training_*`, `training_delivered`, `record_training_completion`, `sync_training_points`
- [x] 1.3 Tela `dj_training_menu` + botão "Desafios" + "Sair do treino" + traduções **[screen]**
- [x] 1.5 Reorganização de `game/engines/` em pastas (`core`, `data`, `progression`, `challenges/<desafio>/rules·content·variant·engine·session`) + `Walkthrough` fora da `ChallengeSessionBase` + `repo_rules` recursivo **[eng]** — `tests/test_engine_core_pieces.py`
- [x] 1.6 Roteiro por capítulo: falas dos desafios saem dos `content.py` para `game/engines/screenplay/` (`chapter_00.py`, `training.py`, peças em `lines.py`); tag de quem fala e numeração do passo a passo gerados; textos idênticos aos de antes **[eng]** — `tests/test_screenplay.py`
- [x] 1.7 Properties revisadas: valores fixos viram atributos, `error_slot` vira `cached_property`, ciclo testar/editar vira `RunState` (Enum) com tabelas de tom e bloqueio **[eng]** — `tests/test_session_base.py`
- [x] 1.8 Revisão do `python-senior-reviewer` (lotes 1 e 2): `MentorPanel`/`ResultTable` compostos na Session, `_failure`/`_success`/`pending_rows` no motor, `pretest_*` na `ChallengeDefinition`, linhas e opções como dataclasses congelados, opções por token no desafio de correção, `screenplay/ui_labels.py`, `MangaDeckSession` em `manga_guide/deck_session.py`, constantes no lugar de literais nas telas **[eng][screen]** — `tests/test_review_invariants.py`
- [x] 1.4 2 desafios extras (Yara `IF/ELSE`, Lia `for`) **[eng][screen]** — `FilterVariant`/`LoopVariant`, `extra_event_filter.py`, `extra_sr_stock.py`, `CH00_EVENT_BACKPACK_ITEMS`, linhas compactas nas tabelas com 6+ itens, `tests/test_training_extras.py`

## Fechamento
- [ ] 2.1 QA Gate + teste manual: jogar treino no menu, continuar um save e ver o toast; repetir e confirmar que não paga de novo (manual: QA-10 em `fix-ch00-gate-3a/gate.md`) (dono: agente (QA Gate) + criador (teste manual))
- [ ] 2.2 Nota da próxima release (editar a nota gerada pelo CI): saves da v0.1.0, v0.1.1 e v0.1.2-alpha carregam (testado em 2026-12-26: 4 pontos de save em cada versão, até o cartão final); a história pode voltar ao começo da cena ou do último desafio (dono: agente, com OK do criador)
