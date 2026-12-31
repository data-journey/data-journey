# Delta Spec: Fechamento do Gate 3A (`ch00-gate-3a`)

## Propósito

Contrato verificável de cada issue da auditoria do ciclo de vida de 25/12/2026. Cada requisito tem um **ID estável** (`G3A-xx`), a **âncora** no código ou spec (trecho para buscar, pois números de linha mudam), a **correção esperada** e um **cenário de aceite**. Uma issue só fecha quando o cenário passa e a "QA obrigatória por issue" do fim deste arquivo é cumprida.

---

## ADDED Requirements

## Grupo P — Processo e Stage Gate

### Requirement: G3A-P1 — Publicação no itch.io travada pelo Stage Gate

**Âncora:** `.github/workflows/ci.yml` → job `itch` (`if: startsWith(github.ref, 'refs/tags/v')`).

O job `itch` NÃO DEVE enviar **versão final** (tag sem sufixo) enquanto o Gate 3B não estiver fechado. A trava DEVE ser verificável por máquina, reaproveitando `tools/openspec_check.py` (ex.: uma função `gate_closed(change_dir)` que o CI chama antes do `butler push`). Tags com sufixo (`-alpha`, `-beta`, `-rc`) saem na GitHub Release como pré-release e vão ao itch.io nos mesmos canais, conforme `G3A-D2` revisto em 2026-12-31.

#### Scenario: Tag alpha antes do Gate 3B
- **GIVEN** que `bootstrap-chapter-0-prototype` ainda tem o Gate 3B aberto
- **WHEN** o criador cria a tag `v0.1.3-alpha` na `main`
- **THEN** a GitHub Release é criada como pré-release e o job `itch` envia os pacotes, com a versão `-alpha` visível na página

#### Scenario: Versão final antes do Gate 3B
- **GIVEN** que o Gate 3B está aberto
- **WHEN** o criador cria uma tag sem sufixo, como `v0.2.0`
- **THEN** o job `itch` pula o envio e o log explica o motivo

#### Scenario: Gate fechado
- **GIVEN** que o `gate.md` do Gate 3B tem todos os critérios marcados com evidência
- **WHEN** uma tag `v*` é criada
- **THEN** o job `itch` publica normalmente

---

### Requirement: G3A-P2 — Checklist manual do Gate 3A cobre o escopo real

**Âncora:** `openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-qa-gate/spec.md` → tabela `QA-01` a `QA-07`.

O checklist DEVE cobrir tudo o que o Cap. 0 entrega hoje. Além de QA-01..07 (revisados), DEVE existir:

| # | Caso | Comportamento obrigatório |
| :--- | :--- | :--- |
| **QA-08** | Trio de desafios | Concluir os 3 desafios em sequência; Save/Load e rollback entre cada um sem recriar sessão nem duplicar afinidade; card final mostra o Rank de cada desafio. |
| **QA-09** | Cartão de Missão | 1ª entrada abre o cartão completo; 2ª entrada (replay/treino) respeita a regra de exibição do spec `add-challenge-mission-briefing`; Esc e clique direito fecham. |
| **QA-10** | Menu Desafios / treino | Extras de treino abrem pelo menu, mostram toast correto e **nunca** pagam afinidade de novo (anti-farm); comportamento em Novo Jogo conforme `G3A-D4`. |

O QA-07 DEVE incluir a troca para **JA** (não só PT-BR ↔ EN), verificando a UI do Notebook e da fonte mono em japonês.

#### Scenario: Checklist alinhado ao jogo
- **GIVEN** a versão atual do Cap. 0 com trio, cartão e treino
- **WHEN** o criador executa QA-01 a QA-10
- **THEN** toda tela e fluxo jogável do capítulo é exercitado por pelo menos um caso

---

### Requirement: G3A-P3 — Gate 3A unificado num único `gate.md`

**Âncora:** aceites manuais pendentes em `fix-ch00-session1-gaps/gate.md`, `add-ch00-challenge-trio/tasks.md` (1.5/1.8), `add-challenge-mission-briefing/tasks.md` (1.4), `add-training-challenges-menu/tasks.md` (0.2 e aceite).

Os aceites manuais DEVEM ser executados numa única sessão de QA e registrados em `openspec/changes/fix-ch00-gate-3a/gate.md`. As demais mudanças DEVEM apontar para esse arquivo como evidência em vez de manter aceites próprios. Toda mudança ativa DEVE ter um `gate.md` (regra nova em `tools/openspec_check.py`), mesmo que curto, para que o Fechamento seja travado por máquina em todas elas.

#### Scenario: Uma sessão, um registro
- **GIVEN** que QA-01..10 passaram no Launcher
- **WHEN** o criador marca os critérios em `fix-ch00-gate-3a/gate.md` com evidência
- **THEN** as tarefas de aceite das outras mudanças podem ser marcadas citando esse `gate.md`, e `tools/openspec_check.py` continua verde

#### Scenario: Mudança sem gate
- **GIVEN** uma mudança ativa sem `gate.md`
- **WHEN** `tools/qa_gate.py` roda
- **THEN** o check de OpenSpec falha nomeando a mudança

---

### Requirement: G3A-P4 — MoSCoW e loop padrão refletem o escopo real

**Âncora:** `openspec/specs/game-concept/spec.md` → tabela MoSCoW ("1 desafio prático real", "3–5 painéis"); `openspec/specs/chapter-gameplay-loop/spec.md` → limite de 3–5 telas.

O MoSCoW DEVE listar: trio de desafios (**Must**), 12 painéis do Guia Mangá em 3 notas × 4 (**Must**), Cartão de Missão (**Should**), menu Desafios + extras de treino (**Should/Could**, conforme o criador), e registrar que o menu Desafios não duplica fluxo como a tela "Capítulos" (motivo explícito). O loop padrão DEVE aceitar o tamanho real do Cap. 0 ou justificar a exceção.

#### Scenario: Leitura do MoSCoW
- **GIVEN** um leitor novo que só lê `game-concept/spec.md`
- **WHEN** ele compara o MoSCoW com o Cap. 0 jogável
- **THEN** toda feature jogável aparece com prioridade e nenhuma linha contradiz o jogo

---

### Requirement: G3A-P5 — Código de progressão com spec e testes

**Âncora:** `game/engines/progression/services/mastery.py` → `next_replay_target`, `remaining_chapter_affinity`.

Os dois métodos DEVEM ter requisito e cenário em `openspec/specs/progression-and-affinity/spec.md` e testes de borda em `tests/test_progression.py` (capítulo sem desafio, todos em Rank S, desafio sem `awards_affinity`, id desconhecido).

#### Scenario: Doc-Sync do replay
- **GIVEN** que todos os desafios do capítulo estão em Rank S
- **WHEN** `next_replay_target` é chamado
- **THEN** retorna `None` e o comportamento está descrito no spec

---

### Requirement: G3A-P6 — Tarefas sem contradição nem evidência irreprodutível

**Âncoras:** `bootstrap-chapter-0-prototype/tasks.md` 4.4 ("Instalar fonte `M PLUS 1p`", já feita em 2.1); `add-ch00-challenge-trio/tasks.md` 1.8 ("`rpytest` + screenshots").

A tarefa 4.4 DEVE ser dividida em "áudio BGM/SFX" e "playtest cego", sem repetir a instalação de fonte. Toda evidência de tarefa marcada DEVE citar algo reproduzível no repositório (arquivo, comando de `tools/` ou registro no `gate.md`); citações a ferramentas inexistentes DEVEM ser trocadas por `tools/ui_snapshots.py` (`G3A-Q2`) ou pelo `gate.md`.

#### Scenario: Evidência reproduzível
- **GIVEN** uma tarefa marcada `[x]`
- **WHEN** alguém tenta reproduzir a evidência
- **THEN** o comando ou arquivo citado existe no repositório

---

### Requirement: G3A-P7 — Arquivamento das mudanças concluídas

**Âncora:** `openspec/changes/archive/` vazio.

Depois do Gate 3A, `fix-ch00-session1-gaps`, `add-ch00-challenge-trio`, `add-challenge-mission-briefing`, `add-training-challenges-menu`, `add-notebook-os-frame` e esta mudança DEVEM ter as delta specs sincronizadas em `openspec/specs/` e ser movidas para `openspec/changes/archive/`. Fica ativa apenas `bootstrap-chapter-0-prototype` (Fase 4B), que recebe as tarefas que só fecham depois do playtest ou na release.

#### Scenario: Fonte da verdade consolidada
- **GIVEN** o Gate 3A aprovado
- **WHEN** o arquivamento termina
- **THEN** `openspec/changes/` tem só `bootstrap-chapter-0-prototype` ativa e `tools/openspec_check.py` não acusa tarefa aberta em mudança arquivada

---

## Grupo U — UI/UX

### Requirement: G3A-U1 — Tela final do trio guiada por um ViewModel testado

**Âncoras:** `game/screens/chapter_end_card.rpy` → `$ replay_target = ... or "ch00_backpack_filter"`, `$ affinity_ids = tuple(cid for cid in chapter_challenge_ids if ...)`, dicas "Primeiro bug superado!"; `game/screens/notebook_glossary.rpy` → `c_awards_affinity`.

Um `ChapterSummary` (`dataclass(frozen=True)`) em `game/engines/progression/` DEVE calcular, a partir de `challenge_mastery` e do registro: as linhas `(challenge_id, título, rank)` de cada desafio, os ids que dão afinidade, o alvo do replay e a dica do capítulo. A tela DEVE apenas ler esse objeto (sem comprehension nem fallback de id literal). O `notebook_glossary` DEVE reutilizar a mesma checagem de `awards_affinity`. As dicas DEVEM falar do capítulo inteiro, não só do desafio 1.

O card de Maestria DEVE mostrar 3 mini-linhas (desafio, Rank) e o botão de replay DEVE nomear o alvo (ex.: `► Rejogar: O Código das 3 da Manhã`; `►` porque `▶` vira emoji na M PLUS 1p), com o texto em `screenplay/ui_labels.py` e nos 3 idiomas.

#### Scenario: Replay honesto
- **GIVEN** desafio 1 em S, desafio 2 em B, desafio 3 em A
- **WHEN** o card final aparece
- **THEN** mostra os 3 Ranks e o botão nomeia o desafio 2 como alvo do replay

#### Scenario: Tudo em Rank S
- **GIVEN** os 3 desafios em Rank S
- **WHEN** o card final aparece
- **THEN** o botão de replay não aparece e não há fallback para um id fixo

---

### Requirement: G3A-U2 — Spec e wireframe do trio sincronizados com as telas

**Âncoras:** `openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/spec.md` e `ui-wireframes.md` (glifos `✎`/`▾`, colunas 250/80/130 do desafio 2); `openspec/specs/ui-ux-wireframes/spec.md` → tela final com `Show("laptop_challenge")` e "+1 restante".

Os glifos (`►`/`▼`), as larguras de coluna (vindas das tuplas de `G3A-U3`), o enunciado do desafio 2 (igual a `game/engines/screenplay/chapter_00.py`) e a tela final do trio (`G3A-U1`) DEVEM estar idênticos entre spec e código.

#### Scenario: Leitura cruzada
- **GIVEN** o wireframe do desafio 2
- **WHEN** comparado com `laptop_loop_challenge.rpy`
- **THEN** glifos, larguras e textos batem

---

### Requirement: G3A-U3 — Estilo `dj_cell` e tuplas de colunas nomeadas

**Âncoras:** blocos `frame: xsize N / background None / padding (0, 0)` em `laptop_loop_challenge.rpy`, `laptop_debug_challenge.rpy` e `dj_mission_card.rpy`; larguras soltas em `dj_training_menu.rpy` (590/140/84).

DEVE existir `style dj_cell` (sem fundo, sem padding) e tuplas `DJ_LOOP_TABLE_COLUMNS` / `DJ_DEBUG_TABLE_COLUMNS` / `DJ_TRAINING_LIST_COLUMNS` em `game/gui.rpy` (seguindo o padrão `DJ_MISSION_TABLE_*`). Cabeçalho, linhas e total DEVEM ler as mesmas tuplas; a largura total DEVE ser derivada da soma, nunca digitada.

#### Scenario: Mudar uma coluna
- **GIVEN** que a coluna "Esperado" do desafio 2 passa de 76 para 90
- **WHEN** só a tupla é alterada
- **THEN** cabeçalho, linhas e total continuam alinhados

---

### Requirement: G3A-U4 — Um glifo, um significado

**Âncoras:** `laptop_debug_challenge.rpy` (`►` como "linha clicável" e como "opção atual"); `laptop_loop_challenge.rpy` (`▶` como "próximo" e "executar").

Cada glifo de UI DEVE ter um único significado documentado na tabela de glifos do requisito "Tokens e Estilos" (`G3A-D5`): `►` = linha/ação clicável, `●` (ou `✓`) = opção atual, `▶` = executar. Todo glifo usado DEVE existir na fonte em que é renderizado (`G3A-Q1`).

#### Scenario: Seletor do desafio 3
- **GIVEN** o seletor de correção do desafio 3
- **WHEN** o jogador vê a opção atual e as linhas clicáveis
- **THEN** os dois usam glifos diferentes

---

### Requirement: G3A-U5 — Atalho de fechar padronizado

**Âncoras:** `key "game_menu"` em `dj_mission_card.rpy` e `dj_training_menu.rpy`; `K_ESCAPE` em `laptop_*.rpy`, `manga_panel.rpy` e `notebook_glossary.rpy`.

Todas as telas modais fecháveis DEVEM usar `key "game_menu"` (Esc e clique direito), respeitando a remapeação do jogador. Telas que não podem fechar (desafio em andamento no modo história) DEVEM declarar isso explicitamente com `DJ_OPEN_GAME_MENU`, que abre o menu do jogo.

> **Ajuste em 2026-12-25:** o texto original pedia `NullAction()`. Isso tiraria Salvar, Preferências e Sair do jogador durante o trio inteiro (~10 min). **Confirmado pelo criador em 2026-12-27.**

#### Scenario: Clique direito
- **GIVEN** o Caderno aberto
- **WHEN** o jogador clica com o botão direito
- **THEN** o Caderno fecha, como no Cartão de Missão

---

### Requirement: G3A-U6 — Contraste AA garantido por teste

**Âncoras:** `DJ_MUTED_ON_DARK` sobre `DJ_DARK_HOVER` (4,00, número da linha no hover em `laptop_debug_challenge.rpy`); `DJ_PINK_DEEP` sobre `DJ_PAPER_SHADE` (4,45, `manga_panel.rpy`); `DJ_GOLD_DEEP` sobre `DJ_GOLD_PALE` (4,42, `chapter_end_card.rpy`).

Todo par texto/fundo usado em texto corrido DEVE ter contraste ≥ 4,5:1; pares abaixo disso só são aceitos para texto ≥ 24 px em negrito (≥ 3:1) e DEVEM estar marcados como tal. Um teste em `tests/` DEVE ler os tokens de `game/gui.rpy` e validar a lista declarada de pares usados.

#### Scenario: Hover do desafio 3
- **GIVEN** o número da linha em hover
- **WHEN** o teste de contraste roda
- **THEN** o par passa de 4,5:1 (token clareado ou texto em `DJ_SOFT_ON_DARK`)

---

### Requirement: G3A-U7 — Painéis do Guia Mangá com `alt` nos 3 idiomas

**Âncora:** `game/screens/manga_panel.rpy` → `add` da ilustração sem `alt`.

Cada slide do glossário DEVE ter um campo `alt` (PT-BR/EN/JA) e a tela DEVE passá-lo à imagem, para o Self-Voicing descrever o painel.

#### Scenario: Self-Voicing
- **GIVEN** o Self-Voicing ligado (tecla `v`)
- **WHEN** um painel do Guia Mangá aparece
- **THEN** a descrição do painel é lida no idioma ativo

---

### Requirement: G3A-U8 — Botão de passo sem sobrescrita solta

**Âncora:** `laptop_loop_challenge.rpy` → `xsize 48` sobre `dj_btn_step` (52 em `game/screens.rpy`).

O tamanho DEVE vir do estilo (uma variante nomeada; os botões de passo saíram com a tela do NekoCode), não de propriedade avulsa na tela. O mesmo vale para `padding`/`text_size` sobre `dj_btn_primary` em `dj_training_menu.rpy`.

#### Scenario: Ajuste global
- **GIVEN** que o botão de passo precisa crescer para 56
- **WHEN** só o estilo é alterado
- **THEN** todas as telas acompanham

---

## Grupo Q — Ferramentas de QA

### Requirement: G3A-Q1 — Teste de cobertura de glifos

Um teste em `tests/` DEVE cruzar os caracteres de `game/screens/`, `game/engines/screenplay/` e `game/tl/` com o `cmap` das fontes em `game/fonts/`, separando texto renderizado em M PLUS 1p e em JetBrains Mono. `fonttools` DEVE entrar em `requirements-dev.txt`; se ausente, o teste DEVE ser pulado com aviso (o QA Gate continua rodando).

#### Scenario: Glifo novo sem cobertura
- **GIVEN** que alguém adiciona `✎` num texto em fonte mono
- **WHEN** o QA Gate roda
- **THEN** o teste falha nomeando o arquivo, o caractere e a fonte

---

### Requirement: G3A-Q2 — Sonda manual de screenshots

`tools/ui_snapshots.py` DEVE capturar as telas do Cap. 0 (desafios 1–3 nos estados pendente, erro e sucesso; Cartão de Missão; Caderno; Guia Mangá; card final) nos 3 idiomas, salvando em pasta ignorada pelo git. Roda manualmente a cada Gate (não entra no CI). O `gate.md` DEVE citar a execução como evidência do QA visual.

#### Scenario: Antes do gate
- **GIVEN** o SDK em `RENPY_SDK`
- **WHEN** o criador roda `python tools/ui_snapshots.py`
- **THEN** obtém as capturas por tela × estado × idioma para revisão visual

---

### Requirement: G3A-Q3 — Kit de playtest e log de tempo

`openspec/changes/bootstrap-chapter-0-prototype/playtest-log.md` DEVE ganhar roteiro do facilitador, questionário pós-sessão (diversão, clareza, vontade de continuar) e critério de recrutamento (iniciante zero em programação). Um log opcional, ativo só com `config.developer` e fora do bundle, DEVE registrar o tempo por batida, dicas usadas e falhas por desafio, em `game/engines/` puro e testado.

#### Scenario: Sessão medida
- **GIVEN** um playtest com o log de debug ativo
- **WHEN** a sessão termina
- **THEN** o facilitador tem o tempo por batida e por desafio sem cronometrar à mão

---

## Grupo A — Assets

### Requirement: G3A-A1 — Painéis p5–p12 versionados com origem coerente

**Âncoras:** `game/images/manga_panels/ch00_p5_loop.png` a `ch00_p12_minimal_fix.png` (fora do git); `openspec/specs/manga-assets-pipeline/prompts.md` (só p1–p4); `CREDITS.md`.

Os 8 painéis DEVEM ser versionados. `prompts.md` DEVE ter o prompt de cada painel e `CREDITS.md` DEVE citar a mesma ferramenta de geração, para a declaração de conteúdo gerado por IA ficar inequívoca.

#### Scenario: Auditoria de origem
- **GIVEN** qualquer painel do Cap. 0
- **WHEN** alguém procura de onde ele veio
- **THEN** encontra o prompt em `prompts.md` e a ferramenta em `CREDITS.md`, sem contradição

---

### Requirement: G3A-A2 — Orçamento de tamanho dos painéis

Cada painel 1280×720 DEVE ter ≤ 700 KB (PNG quantizado ou WebP, sem perda visível), e o orçamento DEVE constar em `manga-assets-pipeline/spec.md`. Uma checagem em `tools/repo_rules.py` PODE acusar painel acima do limite.

#### Scenario: Bundle enxuto
- **GIVEN** os 12 painéis do Cap. 0
- **WHEN** o bundle é gerado
- **THEN** eles somam ≤ ~8,4 MB (hoje ~20 MB)

---

## Grupo D — Decisões do criador

D1–D4 aprovadas pelo criador em 2026-12-25, todas na opção (a). D5 aprovada pelo criador em 2026-12-27, também na opção (a).

### Requirement: G3A-D1 — Congelar o escopo do Cap. 0 até o Gate 3B
**Aprovado (a) em 2026-12-25:** nenhuma feature nova no Cap. 0 até o Gate 3B; só bugs, QA e Doc-Sync. Motivo: o escopo já é o triplo do MoSCoW original e o *Fun Risk* não tem nenhum dado. Alternativa (b): permitir features **Should** com aprovação caso a caso.

### Requirement: G3A-D2 — Releases no itch.io antes do Gate 3B
**Aprovado (a) em 2026-12-25:** página marcada "Alpha Playtest / Protótipo Técnico" (restrita ou com aviso) e trava de `G3A-P1` no canal público. O rótulo já é previsto em `ch00-m1-demo-release/spec.md`. Alternativa (b): despublicar as alphas até o Gate 3B.

**Revisto pelo criador em 2026-12-31:** as versões de teste continuam indo à página pública do itch.io a cada tag; a trava vale só para a versão final. A página segue precisando do rótulo "Alpha Playtest / Protótipo Técnico" (tarefa `D2.1`).

### Requirement: G3A-D3 — Dourado SSR oficial
**Aprovado (a) em 2026-12-25:** `#F5B82E` (já implementado em `game/gui.rpy`, combina com a arte, 8,75:1 sobre a tinta) com `#A16207` sobre papel. Corrigir `AGENTS.md`, `openspec/config.yaml` e `.agents/agents/ui-ux-designer.md` (+ `python tools/sync_agent_mirrors.py`). Alternativa (b): voltar a `#FACC15` no código.

### Requirement: G3A-D4 — Pontos do treino em saves novos
**Aprovado (a) em 2026-12-25:** os pontos de treino guardados em `persistent` só entram em saves que já passaram do Prólogo; Novo Jogo começa com afinidade zerada. Preserva o equilíbrio Yara/Lia decidido em `GAP-D1`. Alternativa (b): treino não paga afinidade nenhuma, só Maestria.

#### Scenario: Novo Jogo depois de treinar (se (a))
- **GIVEN** que o jogador fez extras de treino num save antigo
- **WHEN** ele começa um Novo Jogo
- **THEN** a afinidade inicial com Yara e Lia é 0 e os pontos são aplicados só ao terminar o Prólogo

### Requirement: G3A-D5 — Requisito "Tokens e Estilos" e momento da escala tipográfica
**Aprovado (a) em 2026-12-27:** criar agora em `ui-ux-wireframes/spec.md` o requisito "Tokens e Estilos" (paleta, tabela de glifos, `dj_cell`, tuplas de colunas, tabela de `zorder`, atalho de fechar) e deixar a escala `DJ_TEXT_{CAPTION,BODY,LABEL,TITLE,DISPLAY}` + `DJ_SPACE_*` com regra em `repo_rules.py` para depois do playtest. Alternativa (b): escala completa já, antes do Gate 3A.

---

## QA obrigatória por issue

1. `python tools/qa_gate.py` verde (inclui `unittest`, ruff, espelhos, tradução, OpenSpec e `renpy lint` com SDK).
2. Issue de tela: abrir a tela no Launcher em PT-BR e JA; Save/Load e rollback em volta dela quando for modal.
3. Issue de motor: teste com entrada inválida e caso de borda em `tests/`.
4. Doc-Sync no mesmo commit (spec vivo, delta spec afetado e `tasks.md`).
