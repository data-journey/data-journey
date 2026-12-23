# Delta Spec: Etapa Fase 3 — Telas Interativas MVP do Capítulo 0 (`ch00-ui-screens`)

## Propósito

Especificar o contrato técnico, visual, de acessibilidade e de segurança de Rollback de cada uma das **5 telas interativas da Fase 3** (`3.1` → `3.6`) antes da implementação em Ren'Py Screen Language, garantindo 1 tela principal por arquivo, acoplamento exclusivo aos controllers Python puros de `game/engines/` e zero perda de rascunho.

---

## ADDED Requirements

### Requirement: Hierarquia Explícita de Camadas (`zorder`) e Regra Anti-Vazamento de `Return`

Para eliminar sobreposição quebrada e fechamento acidental de desafios, todas as telas da Fase 3 DEVEM obedecer à tabela oficial de `zorder` e à regra de fechamento por modo de abertura:

| Tela | `zorder` | Modo de Abertura | Ação de Fechamento Obrigatória |
| :--- | :---: | :--- | :--- |
| `vn_hud` | `50` | `config.overlay_screens` | Condicional (`show_vn_hud` e sem telas modais ativas) |
| `quick_menu` | `100` | Embutido em `say` | Controlado por `quick_menu` |
| `chapter_end_card` | `105` | `call screen` (fim do capítulo) | `Return(True)` apenas no botão explícito **Voltar ao Menu Principal** |
| `name_badge` | `110` | `call screen` | `Return(nome_sanitizado)` |
| `laptop_challenge` | `115` | `call screen` (história) ou `Show(..., is_replay=True)` | `Return(payload)` na história; **`Hide("laptop_challenge")`** no replay |
| `notebook_glossary` | `120` | `Show(...)` (`modal True`) | **`Hide("notebook_glossary")`** (nunca `Return`) |
| `manga_panel` | `130` | `call screen` (história) ou `Show(..., is_overlay=True)` | `Return(True)` na história; **`Hide("manga_panel")`** no overlay |
| `affinity_toast` | `140` | `Show("affinity_toast", ...)` | `Timer 2.5 -> Hide("affinity_toast")` |
| `notify` | `150` | `renpy.notify(...)` | `Timer 2.5 -> Hide("notify")` |
| `confirm` | `200` | Modal de confirmação | `yes_action` / `no_action` |

- **Regra crítica anti-vazamento:** telas abertas por `Show(...)` (sobreposições como `notebook_glossary`, `manga_panel(is_overlay=True)` e `laptop_challenge(is_replay=True)`) **NUNCA** podem executar `Return(...)`, sob risco de encerrar prematuramente um `call screen` que esteja ativo abaixo delas.

#### Scenario: Rever painéis do Guia Mangá pelo Caderno no meio de um desafio
- **GIVEN** que `call screen laptop_challenge` está ativo e o jogador abriu `notebook_glossary(in_challenge=True)`
- **WHEN** clica em `Rever Painéis` na Aba 1 (abrindo `manga_panel(note_id="algo_if_else", is_overlay=True)` no `zorder 130`) e fecha o painel
- **THEN** fechar `manga_panel` DEVE executar apenas `Hide("manga_panel")`, mantendo `notebook_glossary` e `laptop_challenge` intactos por baixo

---

### Requirement: HUD de Visual Novel (`vn_hud.rpy`) e Toast de Afinidade Dedicado (`affinity_toast`)

O jogo DEVE implementar `game/screens/vn_hud.rpy` contendo duas telas leves e independentes:
1. **`screen vn_hud()`** (`zorder 50`):
   - Exibida via `config.overlay_screens` apenas quando `show_vn_hud` for `True`, `not main_menu` e nenhuma tela modal (`name_badge`, `manga_panel`, `laptop_challenge`) estiver aberta; oculta-se automaticamente ao pressionar `H`.
   - Exibe à esquerda `current_chapter_label` e o cargo localizado (`get_player_role_display()`).
   - Exibe à direita apenas as mentoras presentes em `known_mentors` com seu Rank atual (`Yara ★1`, `Lia ★0`) — proibindo qualquer spoiler de mentoras futuras e mantendo todos os botões utilitários (`Caderno`, `Voltar`, `Histórico`, `Auto`, `Pular`, `Salvar`, `Carregar`, `Config`) unificados na barra inferior da caixa `say` (`quick_menu`, alinhada a `gui.dialogue_width`).
2. **`screen affinity_toast(message)`** (`zorder 140`):
   - Exibida no **canto superior direito** (`xalign 0.98`, `ypos 96`, `zorder 140`) por `2.5s` sem bloquear cliques nem conflitar com `renpy.notify(...)`, ficando visível inclusive acima do Caderno/Replay.
   - Respeita estritamente `persistent.show_affinity_toast`.

#### Scenario: Ocultação automática do HUD e exibição sem spoiler
- **GIVEN** que `known_mentors == ["yara"]` e `show_vn_hud == True`
- **WHEN** o jogador está em uma cena normal de diálogo
- **THEN** o HUD DEVE exibir apenas `Yara ★<rank>` (sem mostrar `Lia`, `DBA` ou `Analytics`)
- **AND** quando uma tela modal (`manga_panel` ou `laptop_challenge`) é aberta, o HUD NÃO DEVE sobrepor o cabeçalho modal

#### Scenario: Exibição de toast dedicado ao ganhar afinidade
- **GIVEN** que `persistent.show_affinity_toast == True`
- **WHEN** `add_affinity("yara", 2)` é chamado
- **THEN** `affinity_toast` DEVE exibir `"Yara +2 ♪"` no canto superior direito por ~2,5 segundos e desaparecer automaticamente sem interromper o diálogo

---

### Requirement: Tela de Crachá do Protagonista (`name_badge.rpy`)

O jogo DEVE implementar `game/screens/name_badge.rpy` estilizada como **Crachá de Visitante — Open House PixelNeko Studios** na paleta Mangá Moderno Colorido (`#FAF6EE` / `#1A233A` / `#F472B6`):
- Usa `ScreenVariableInputValue` com valor inicial `DEFAULT_PLAYER_NAME` (`"Ren"`) e limite visual de `MAX_PLAYER_NAME_LENGTH` (`16`) caracteres.
- Tanto clicar no botão **`Confirmar Crachá`** quanto pressionar **`Enter`** (`K_RETURN` / `K_KP_ENTER`) no teclado DEVEM sanitizar o nome com `sanitize_player_name(...)` (removendo espaços extras e voltando para `"Ren"` se ficar vazio) e retornar o nome limpo para o roteiro.

#### Scenario: Nome em branco ou com espaços extras no Crachá
- **GIVEN** que a tela `name_badge` está aberta no início do Capítulo 0
- **WHEN** o jogador limpa o campo (ou digita apenas espaços) e clica em **Confirmar Crachá**
- **THEN** a tela DEVE aplicar `sanitize_player_name(...)` e retornar `"Ren"`
- **AND** nomes maiores que 16 caracteres DEVEM ser truncados para no máximo 16 caracteres

---

### Requirement: Leitor de Painéis Estilo Guia Mangá (`manga_panel.rpy`)

O jogo DEVE implementar `game/screens/manga_panel.rpy` recebendo `(note_id, is_overlay=False)` como parâmetros explícitos e delegando toda a navegação para `MangaDeckSession(DEFAULT_GLOSSARY.get(note_id))`:
- Exibe cabeçalho com título localizado da lição e contador `Página X / Y`.
- Renderiza o `image_tag` do slide atual (ex.: `manga ch00_p1_input`), o mini-retrato expressivo da mentora (`yara` ou `lia`) e a legenda localizada no idioma ativo (`get_active_language()`).
- Botão **`◄ Anterior`** fica desabilitado na página 1 (`deck.is_first`); botão **`Próximo ►`** avança páginas e na última página (`deck.is_last`) vira **`Concluir Leitura ✓`** (quando `not is_overlay`, executando `Return(True)`) ou **`Fechar Painel`** (quando `is_overlay=True`, usando `zorder 130` e executando exclusivamente `Hide("manga_panel")`).

#### Scenario: Navegação completa dos 4 painéis do Capítulo 0
- **GIVEN** que o roteiro chama `call screen manga_panel(note_id="algo_if_else")`
- **WHEN** o jogador percorre as páginas 1 → 4 usando `Próximo ►` e testa `◄ Anterior`
- **THEN** a tela DEVE usar exclusivamente `MangaDeckSession` sem lógica duplicada em `.rpy`
- **AND** ao clicar em `Concluir Leitura ✓` na página 4, DEVE retornar `True` para o roteiro

---

### Requirement: Caderno do Estagiário Modal em 3 Abas (`notebook_glossary.rpy`)

O jogo DEVE implementar `game/screens/notebook_glossary.rpy` com parâmetros explícitos `(initial_tab="concepts", in_challenge=False)`:
- DEVE ser uma tela modal sobreposta (`modal True`, `zorder 120`) aberta via `Show("notebook_glossary", ...)` e fechada via `Hide("notebook_glossary")` — **NUNCA** via `ShowMenu(...)`, para preservar intacto o estado local de qualquer desafio em andamento.
- Organizada em **3 abas claras**:
  1. **Conceitos (*Guia Mangá*):** lista apenas entradas em `unlocked_notes` via `DEFAULT_GLOSSARY.list_unlocked(...)`, exibindo resumo, **padrão conceitual** em `DJ_MONO_FONT` (sem vazar a resposta literal da Dica Nível 3) e botão para rever os painéis visuais (`Show("manga_panel", note_id=..., is_overlay=True)`).
  2. **Vínculos & Perfil:** exibe `player_name`, cargo localizado (`get_player_role_display()`), cards apenas das mentoras em `known_mentors` com Rank `★0–★5`, título localizado (`get_mentor_rank_title`), pontos acumulados, pontos faltantes para o próximo Rank (`points_to_next_rank`) e status explícito dos *Bond Events* (ex.: *"Desbloqueado • disponível no Cap. 1"* para não parecer botão quebrado no Prólogo).
  3. **Desafios & Maestria:** lista desafios concluídos em `challenge_mastery` com melhor Rank (`S`, `A`, `B`) e botão **`Rejogar`** habilitado **somente quando `not in_challenge`**, executando `[Hide("notebook_glossary"), Show("laptop_challenge", challenge_id=..., is_replay=True)]` no `zorder 115` (permitindo abrir o Caderno `zorder 120` por cima do Replay sem soft-lock!).

#### Scenario: Consulta ao Caderno no meio do desafio preservando rascunho
- **GIVEN** que o jogador alterou regras no `laptop_challenge` sem concluir ainda
- **WHEN** clica em `[Caderno]` no topo do Notebook
- **THEN** `notebook_glossary(in_challenge=True)` DEVE abrir por cima (`zorder 120`) com o botão `Rejogar` oculto/desabilitado
- **AND** ao clicar em `Fechar`, todas as regras editadas, tentativas e nível de dica do `BackpackFilterSession` DEVEM permanecer intactos

---

### Requirement: Notebook do Estagiário (`laptop_challenge.rpy`)

O jogo DEVE implementar `game/screens/laptop_challenge.rpy` recebendo `(challenge_id="ch00_backpack_filter", is_replay=False)` e delegando 100% das ações de interação ao controller `BackpackFilterSession(DEFAULT_REGISTRY.get(challenge_id), is_replay=is_replay)`:
- **Superfície escura IDE/Terminal** (`#161B26` / `#1E2636`, texto `#F1F5F9`, fonte mono `DJ_MONO_FONT` para identificadores em inglês).
- **Barra superior:** título localizado, faixa curta de objetivo/contrato, botão `[Caderno]` (`Show("notebook_glossary", in_challenge=True)`), botão de dica com rótulo honesto indicando impacto de Maestria (`Dica 1/3`, `Dica 2/3`, `Dica 3/3 (Rank B)`, ou `Rever Dica 3/3` já em `3/3`) e botão `[Resetar]` (que nunca zera `max_hint_tier`).
- **Esquerda (Área de Solução):** 3 slots de regra (`IF` / `ELIF` / `ELSE`) com setas **`◀` / `▶`** para alternar condição (`cycle_condition(..., -1/+1)`) e ação (`cycle_action(..., -1/+1)`), setas de ordem (`▲` `move_up` / `▼` `move_down`) e botão principal **`▶ TESTAR REGRAS`**.
- **Direita Superior (Tabela em Tempo Real):** os 5 itens de *Starlight Chronicles* exibindo `item_name`, `rarity`, **`Esperado`** (`expected_action`), **`Saída`** (`actual_action`) e status acessível combinando faixa lateral/tint + cor + símbolo (**`✓ PASS`** verde `#4ADE80`, **`✗ FAIL`** vermelho `#F87171` ou **`• PENDING`** neutro) + contador `X/5 PASS`. Quando o jogador altera regras após testar (`session.has_untested_edits`), exibe badge explícito **`• REGRAS ALTERADAS — RETESTE`** para explicar visualmente o travamento de `Concluir ✓`. Quando ocorre `ERR_ELSE_BEFORE_IF`, destaca o slot `ELSE` fora de posição à esquerda e sinaliza erro de ordem na tabela.
- **Direita Inferior (Mentora Reativa):** consome `session.active_mentor_panel(get_active_language())` para garantir sincronia perfeita entre mini-retrato e fala nos 3 estados (convite pré-teste da Lia, dica ativa Lia/Yara ou feedback de `last_result`), aplicando shake ATL sutil no card da mentora quando `error_code == ERR_SSR_SOLD and not persistent.reduce_motion`. Inclui o botão **`Concluir ✓`** habilitado **estritamente** quando `session.can_complete == True` (inativado automaticamente se o jogador alterar qualquer regra após passar!).
- **Modo `is_replay=True` (`zorder 115`):** inclui botão **`Fechar Replay`** (`Hide("laptop_challenge")`) para sair a qualquer momento e, ao concluir, aplica `record_challenge_completion(...)` (anti-farm, disparando `affinity_toast` no `zorder 140` se houver diferença pendente) e fecha com **`Hide("laptop_challenge")`** (nunca `Return(...)`), sem interferir no roteiro principal.

#### Scenario: Alteração de regra após passar trava o botão Concluir
- **GIVEN** que o jogador acertou 5/5 no `laptop_challenge` e o botão `Concluir ✓` ficou habilitado
- **WHEN** clica em uma condição ou seta `▲/▼` alterando as regras sem testar novamente
- **THEN** `session.can_complete` DEVE retornar `False` imediatamente
- **AND** o botão `Concluir ✓` DEVE ser desabilitado até novo teste bem-sucedido

---

### Requirement: Sincronização de i18n de UI e Lint Limpo (`3.6`)

Toda string visível nas 5 novas telas DEVE estar encapsulada em `_("...")`, traduzida em `game/tl/english/common.rpy` e `game/tl/japanese/common.rpy`, e passar no **Ren'Py Lint** com `0` erros e `0` avisos.

#### Scenario: Verificação de i18n e Lint após criar as 5 telas
- **GIVEN** que as 5 telas da Fase 3 foram implementadas
- **WHEN** o criador executa `Checar Script (Lint)` e alterna idiomas no jogo
- **THEN** o Lint DEVE reportar zero erros e zero avisos
- **AND** todos os rótulos de botões e abas das 5 telas DEVEM traduzir corretamente entre PT-BR, EN e JA
