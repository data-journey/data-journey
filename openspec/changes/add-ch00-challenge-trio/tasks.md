# Tasks: Trio de Desafios do Notebook (Capítulo 0)

Implementação liberada pelo criador em 2026-12-23 (antes do Gate 3A). Requisitos em `specs/ch00-challenge-trio/spec.md`.

Legenda de domínio: **[eng]** `game/engines/` + `tests/` · **[state]** `game/state/` · **[screen]** `game/screens*` · **[script]** `game/chapters/` · **[docs]** `openspec/`

## Desenho
- [x] 0.1 Decisões do criador registradas (trio visual, conserto de funções por clique, Testar antes de Entregar nos 3, ~20 min, depois do Gate 3A) **[docs]**
- [x] 0.2 Fechar conteúdo dos desafios 2 e 3 (itens, bugs, opções, falas de erro, dicas) com `level-design` **[docs]** — contratos de nível, códigos de erro, falas pt_br/en/ja, pontes e orçamento de tempo em `specs/ch00-challenge-trio/spec.md`
- [x] 0.3 Criador aprova o conteúdo dos desafios 2 e 3 (Rank S ≤ 5 testes reprovados, ✗ só no desafio 2, realce só de palavras-chave, `None` mantido) **[docs]**

## Implementação
- [x] 1.1 Motor do laço `for` + Session + testes **[eng]** — `loop_sum_engine.py`, `tests/test_ch00_trio_engines.py`
- [x] 1.2 Motor de conserto de funções + Session + testes **[eng]** — `fix_functions_engine.py`; peças comuns em `item_code.py` e `code_display.py`
- [x] 1.3 Rank do capítulo com 3 Maestrias, sem farm de afinidade **[eng][state]** — `combine_chapter_mastery`, `awards_affinity=False` nos desafios 2 e 3, limite do Rank S passado por `record_challenge_completion`
- [x] 1.4 Telas dos desafios 2 e 3 (1 tela por arquivo) + traduções de UI **[screen]** — `laptop_loop_challenge.rpy`, `laptop_debug_challenge.rpy`; cabeçalho e card extraídos (`dj_challenge_header`, `dj_mentor_card`, `dj_challenge_helpers`)
- [ ] 1.5 Pontes de diálogo entre desafios, revisadas pelo `narrative-designer` **[script]** — pontes do rascunho já no `ch00_prologue.rpy` (Lia sem sprite `blush`: usa `neutral`); falta a revisão do `narrative-designer`
- [x] 1.6 Doc-Sync da duração (~20 min) e do Arco 1 com POO nos specs vivos **[docs]**
- [x] 1.7 Passo a passo da Lia (depois da Dica 3 + 1 teste reprovado) nos 3 desafios **[eng][screen]** — `ChallengeSessionBase` (`can_open_walkthrough`, `open/next/previous/close_walkthrough`), `ChallengeDefinition.walkthrough`, botões no `dj_mentor_card`, testes em `TestLiaWalkthrough`
- [ ] 1.8 Tela do desafio 3 trava no primeiro desenho (achado na sonda de screenshots) **[screen]** — investigar `laptop_debug_challenge.rpy`

## Fechamento
- [ ] 2.1 QA Gate completo + Save/Load e rollback entre os 3 desafios — QA Gate APROVADO (com `renpy lint`); falta o teste manual de Save/Load e rollback
- [ ] 2.2 Playtest com tempo medido e aprovação do criador
