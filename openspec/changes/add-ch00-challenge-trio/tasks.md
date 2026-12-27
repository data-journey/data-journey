# Tasks: Trio de Desafios do Notebook (Capítulo 0)

Implementação liberada pelo criador em 2026-12-23 (antes do Gate 3A). Requisitos em `specs/ch00-challenge-trio/spec.md`.

Legenda de domínio: **[eng]** `game/engines/` + `tests/` · **[state]** `game/state/` · **[screen]** `game/screens*` · **[script]** `game/chapters/` · **[docs]** `openspec/`

## Desenho
- [x] 0.1 Decisões do criador registradas (trio visual, conserto de funções por clique, Testar antes de Entregar nos 3, ~20 min, depois do Gate 3A) **[docs]**
- [x] 0.2 Fechar conteúdo dos desafios 2 e 3 (itens, bugs, opções, falas de erro, dicas) com `level-design` **[docs]** — contratos de nível, códigos de erro, falas pt_br/en/ja, pontes e orçamento de tempo em `specs/ch00-challenge-trio/spec.md`
- [x] 0.3 Criador aprova o conteúdo dos desafios 2 e 3 (Rank S ≤ 5 testes reprovados, ✗ só no desafio 2, realce só de palavras-chave, `None` mantido) **[docs]**

## Implementação
- [x] 1.1 Motor do laço `for` + Session + testes **[eng]** — `challenges/loop_sum/`, `tests/test_ch00_trio_engines.py`
- [x] 1.2 Motor de conserto de funções + Session + testes **[eng]** — `challenges/fix_functions/`; peças comuns em `item_code.py` e `code_display.py`
- [x] 1.3 Rank do capítulo com 3 Maestrias, sem farm de afinidade **[eng][state]** — `combine_chapter_mastery`, `awards_affinity=False` nos desafios 2 e 3, limite do Rank S passado por `record_challenge_completion`
- [x] 1.4 Telas dos desafios 2 e 3 (1 tela por arquivo) + traduções de UI **[screen]** — `laptop_loop_challenge.rpy`, `laptop_debug_challenge.rpy`; cabeçalho e card extraídos (`dj_challenge_header`, `dj_mentor_card`, `dj_challenge_helpers`)
- [x] 1.5 Pontes de diálogo entre desafios, revisadas pelo `narrative-designer` **[script]** — revisadas contra Voice Cards e Anti-AI-Slop em 2026-12-24 (`ch00_prologue.rpy`: transição para `CH00_NOTE_TESTING` na fala da Yara, `play_voice_tag("lia", "blush")` + `{cps=32}` na fala tímida da Lia; segue com `lia neutral` até existir `lia_blush.png`)
- [x] 1.6 Doc-Sync da duração (~20 min) e do Arco 1 com POO nos specs vivos **[docs]**
- [x] 1.7 Passo a passo da Lia (depois da Dica 3 + 1 teste reprovado) nos 3 desafios **[eng][screen]** — `ChallengeSessionBase` (`can_open_walkthrough`, `open/next/previous/close_walkthrough`), `ChallengeDefinition.walkthrough`, botões no `dj_mentor_card`, testes em `TestLiaWalkthrough`
- [x] 1.8 Tela do desafio 3 trava no primeiro desenho (achado numa sonda de screenshots) **[screen]** — investigado e corrigido no Ren'Py 8.6.2 (reproduzir: `python tools/ui_snapshots.py`): corrigido crash `NameError` em `alt` com `[var]` local nas telas do trio (`dj_challenge_header`, `laptop_loop_challenge`, `laptop_debug_challenge` + regra estática em `repo_rules.py`), trocados glifos ausentes na `M PLUS 1p` (`✎`/`▾` → `►`/`▼`), alinhadas colunas das tabelas em `frame` e corrigida regressão `DJ_MONO_FONT` em JA (`passaram`)

## Fechamento
- [ ] 2.1 QA Gate completo + Save/Load e rollback entre os 3 desafios — QA Gate APROVADO (com `renpy lint`); falta o teste manual de Save/Load e rollback (manual: QA-08 em `fix-ch00-gate-3a/gate.md`) (dono: agente (QA Gate) + criador (teste manual))
- [ ] 2.2 Aprovação do criador (o playtest com tempo medido é do Gate 3B, tarefa 4.4b de `bootstrap-chapter-0-prototype`) (dono: criador)
