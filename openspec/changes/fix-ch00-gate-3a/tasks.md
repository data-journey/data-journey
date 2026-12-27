# Tasks: Fechamento do Gate 3A do Capítulo 0

Uma tarefa = uma issue = um commit. Critério de aceite e âncoras em `specs/ch00-gate-3a/spec.md`. Toda tarefa segue a "QA obrigatória por issue" do spec.

Legenda de domínio: **[eng]** `game/engines/` + `tests/` · **[state]** `game/state/` · **[screen]** `game/screens*` · **[ci]** `.github/` + `tools/` · **[art]** `game/images/` · **[docs]** `openspec/` / `docs/` / `AGENTS.md`

## Grupo D — Decisões do criador (D1–D4 aprovadas em 2026-12-25, D5 em 2026-12-27)
- [x] D1 `G3A-D1` Escopo do Cap. 0 congelado até o Gate 3B — (a), registrado em `game-concept` (Log de Decisões) **[docs]**
- [x] D2 `G3A-D2` Releases antes do Gate 3B — (a) rótulo Alpha + trava, registrado em `ch00-m1-demo-release`; a trava no CI é a P1 **[docs]**
- [ ] D2.1 Marcar a página do itch.io como "Alpha Playtest / Protótipo Técnico" (ação manual do criador) **[docs]** (dono: criador)
- [x] D3 `G3A-D3` Dourado SSR `#F5B82E` (escuro) / `#A16207` (papel) — `AGENTS.md`, `openspec/config.yaml`, `.agents/agents/ui-ux-designer.md` + espelhos **[docs]**
- [x] D4 `G3A-D4` Pontos do treino só em saves que terminaram o Prólogo — decisão registrada em `training-challenges` **[docs]**
- [x] D4.1 Implementar G3A-D4: `TrainingService` só entrega após o Prólogo + teste "Novo Jogo depois de treinar" **[eng][state]**
- [x] D5 `G3A-D5` Requisito "Tokens e Estilos" agora, escala tipográfica depois — (a), aprovada pelo criador em 2026-12-27 **[docs]**

## Grupo P — Processo e Stage Gate
- [x] P1 `G3A-P1` Trava do job `itch` pelo Stage Gate (`gate_closed` em `tools/openspec_check.py` + teste) **[ci]**
- [x] P2 `G3A-P2` Checklist QA-01..10 (novos QA-08 trio, QA-09 cartão, QA-10 treino; JA no QA-07) em `ch00-qa-gate/spec.md` **[docs]**
- [x] P3 `G3A-P3` Gate 3A unificado neste `gate.md` + regra "toda mudança ativa tem `gate.md`" no `openspec_check` **[ci][docs]**
- [x] P4 `G3A-P4` MoSCoW (`game-concept`) e loop padrão (`chapter-gameplay-loop`) com o escopo real **[docs]**
- [x] P5 `G3A-P5` Spec + testes de borda de `next_replay_target` e `remaining_chapter_affinity` **[eng][docs]**
- [x] P6 `G3A-P6` Dividir a tarefa 4.4 do bootstrap; trocar evidência `rpytest` por algo reproduzível **[docs]**

## Grupo U — UI/UX
- [x] U1 `G3A-U1` `ChapterSummary` testado + card final com 3 Ranks e botão de replay nomeado **[eng][screen][docs]**
- [x] U2 `G3A-U2` Spec/wireframe do trio e `ui-ux-wireframes` sincronizados (glifos, colunas, enunciado, tela final) **[docs]**
- [x] U3 `G3A-U3` `style dj_cell` + `DJ_*_TABLE_COLUMNS` com total derivado **[screen]**
- [x] U4 `G3A-U4` Glifo distinto para "opção atual" + tabela de glifos **[screen][docs]**
- [x] U5 `G3A-U5` `key "game_menu"` em todas as modais fecháveis **[screen]**
- [x] U6 `G3A-U6` Corrigir os 3 pares de contraste + teste de contraste dos tokens **[screen][eng]**
- [x] U7 `G3A-U7` `alt` por slide do Guia Mangá em PT-BR/EN/JA **[eng][screen]**
- [x] U8 `G3A-U8` Botões sem sobrescrita solta (`dj_btn_primary_compact`; os botões de passo saíram com a tela do NekoCode) **[screen]**

## Grupo Q — Ferramentas de QA
- [x] Q1 `G3A-Q1` Teste de cobertura de glifos com `fonttools` (dev) **[eng][ci]**
- [x] Q2 `G3A-Q2` `tools/ui_snapshots.py` manual (telas × estados × 3 idiomas) **[ci]**
- [x] Q3 `G3A-Q3` Kit de playtest no `playtest-log.md` + log de tempo em debug **[eng][docs]**

## Grupo A — Assets
- [x] A1 `G3A-A1` Versionar p5–p12; prompts em `prompts.md` e ferramenta coerente em `CREDITS.md` **[art][docs]**
- [x] A2 `G3A-A2` Comprimir painéis para ≤ 700 KB e registrar o orçamento **[art][docs]**

## Achado durante a correção
- [x] N1 "Sair do treino" usava `Return(None)`, que o Ren'Py transforma em `True`: sair contaria como Rank S. Agora devolve `DJ_TRAINING_LEFT`, com regra em `tools/repo_rules.py` **[screen][ci]**
- [x] N2 Título do desafio 1 encurtado para "Filtro de Mochila" (o antigo quebrava em 2 linhas no painel do chat; "Nunca Venda Seu SSR!" continua sendo o título do capítulo) **[eng]**
- [x] N3 Salvar no meio do desafio e carregar zerava rascunho e dicas (e permitia Rank S com cola): a Session da história vive em `dj_active_session` **[state][screen]**
- [x] N4 Rank e pontos do replay no card final e o Cartão de Missão lido sobrevivem ao load (`retain_after_load` logo após um checkpoint). Limite aceito: replay pelo Caderno no meio de uma cena só fica garantido no save depois de avançar a fala **[screen]**
- [x] N5 Pedir dica depois de passar não rebaixa mais o Rank **[eng]**
- [x] N6 Textos com erro objetivo achados na revisão de narrativa (enunciado do desafio 2, botões, valores do treino, glosas de raridade, `==`, `return`) **[eng]**
- [x] N7 "はい/いいえ" virava quadradinhos no Cartão de Missão em japonês **[screen]**
- [x] N8 Revisão de 2026-12-26 por 5 agentes (código, telas, história, arte, game/level design), corrigida a pedido do criador **[eng][screen][docs]**:
  - Texto: a história não promete mais "sem Python"; exemplos e dicas do desafio 1 no formato da tela; `assert` trocado por esperado/obtido; "coluna Obtido"; falas sem o nome da mentora repetido; Caderno do laço com exemplo neutro.
  - Tela: `==`/`!=` sem ligadura; retrato e resultado esperado cabem no Cartão de Missão; moldura de foco nos botões da IDE; `alt` distintos no treino, em "Rejogar" e nas linhas do código; `SKIPPED` neutro; o seletor segura o clique.
  - Código: treino e replay listam só o arquivo aberto; `editor_layout.py` testado; `ui_snapshots` falha com 0 imagens; `find_change_dir` só aceita o nome exato; estilos, tokens e traduções sem uso removidos.
- [x] N9 Segunda revisão de level design, com todas as respostas possíveis dos desafios e do treino simuladas **[eng][docs]**: no desafio 3 o `return` dentro do laço é diagnosticado antes da condição; dicas 2 e 3 e passo 4 mandam voltar as linhas certas à versão original; no desafio 1 a linha só mostra FAIL quando Obtido difere de Esperado; fala do `else` vale também para o meio; Faxina Pré-Evento começa com o SSR no topo. Falta: playtest com pessoas.

- [x] N10 Auditoria do ciclo de vida de 2026-12-26 (produção, arte/som, história, game/level, UI/UX, código), corrigida a pedido do criador **[eng][screen][docs][ci]**:
  - Desafios: o 1 abre com o `else` no meio; opções dos desafios 2 e do estoque SR sem posição fixa que resolva; erro próprio para "vendeu o que era para guardar"; Guias 2 e 3 sem a resposta no exemplo; `def`, `==`, `in` e `[]` explicados
  - Telas: "Menu", "Rever dica" e aviso antes de perder o desafio; barras das Preferências estavam **invisíveis**; "Testar som", "Silenciar tudo"; colchetes duplicados no Cartão de Missão
  - História: gancho da "outra metade"; retornos só aparecem para quem fez a escolha; música para na gafe
  - Treino: só os 2 extras pagam; volumes dos efeitos aproximados; sem música, o jogo fica em silêncio
  - Processo: agente `game-process-auditor` com lista fixa e `tools/process_check.py` no QA Gate

- [x] N11 Primeira auditoria do `game-process-auditor` (42 itens: 27 OK, 12 falhas, 3 não verificados), corrigida **[eng][screen][docs][ci]**: Cartão do desafio 2 não entrega mais a dica 2; placar do desafio 3 some ao editar; silêncio da gafe sobrevive ao load; Lia com a própria voz no treino em japonês; retornos das escolhas 2 e 3; QA-02, donos das tarefas, situação dos riscos e da arte e campos do playtest atualizados. Seguem abertas: músicas e playtest real

- [x] N12 Segunda auditoria (33 OK, 5 falhas, 4 não verificados): Caderno e cartão do extra SR não entregam mais a dica 2; testes para o placar do desafio 3 e o silêncio no load; estado dos assets cobrado pelo QA Gate **[eng][screen][docs][ci]**
- [x] N13 Falhas que dava para fechar sem o criador **[eng][screen][docs][ci]**:
  - Música: 2 trilhas provisórias por síntese (`tools/make_bgm.py`, `tests/test_make_bgm.py`)
  - Saves entre versões: `from after_<id>` em todo Guia/desafio da história + `dj_resume_old_save` para saves antigos (`tests/test_save_labels.py`). Antes, sair do Guia ou do desafio com um save de outra versão quebrava o jogo
  - Save, fechar e carregar em processos separados: 5 pontos na mesma versão e 4 em cada versão antiga, todos até o cartão final e com os pontos certos
  - Leitor de tela: 504 controles em 57 telas × 3 idiomas têm nome falado; corrigido "músicabarra" e "silenciar principal". Falta ouvir com a voz real (QA manual)

- [x] N14 Auditoria de 2026-12-27 por 4 agentes (processo, código, telas, história), corrigida a pedido do criador **[eng][state][screen][docs][ci]**:
  - **Bloqueador:** com o Caderno aberto no desafio, a roda do mouse / PageUp voltava a história e zerava rascunho, dicas e tentativas. `rollback` e `rollforward` bloqueados em toda tela modal (Caderno, confirmação, crachá, treino), com regra em `tools/repo_rules.py`
  - Save no meio do desafio: textos e respostas vêm da versão atual, e rascunho com opção que não existe mais volta ao inicial, sem perder dicas (`rebind_engine`, `tests/test_saved_session_rebind.py`)
  - Regras que estavam em `.rpy` foram para os motores com teste: nome do crachá, resultado do desafio concluído e saída da tela (`tests/test_completion_and_exit.py`)
  - Log do playtest continua depois de fechar e carregar; motor do desafio 1 diagnostica envio que não é lista; literais trocados por constantes
  - História: motivação do protagonista legível, NekoSlack explicado como sessão de visitante, crachá sem "estágio", falas repetidas e incoerências do elevador e do botão
  - Telas: contraste dos arquivos futuros, título "Sobre" em JA numa linha só
  - Roteiro QA-01..10 com os nomes atuais dos botões e o que é proposital

- [x] N15 Escolha da Lia antes do desafio 3 (`ch00_lia_reply`, 3 respostas, 0 afinidade, retorno depois do desafio), exceção ao congelamento pedida pelo criador em 2026-12-27 **[state][script][docs]**

## Fechamento
- [ ] F1 Sessão única de QA manual (QA-01..10 + aceites pendentes de gaps, trio, briefing e treino) registrada em `gate.md`; marcar a tarefa 4.3 de `bootstrap-chapter-0-prototype`. (dono: criador)
- [ ] F2 `G3A-P7` Sincronizar as delta specs em `openspec/specs/` e arquivar `fix-ch00-session1-gaps`, `add-ch00-challenge-trio`, `add-challenge-mission-briefing`, `add-training-challenges-menu`, `add-notebook-os-frame` e esta mudança. (dono: agente, com OK do criador)
