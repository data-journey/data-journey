# Especificação: Wireframes e Fluxo de Telas (UI/UX)

## Propósito

Documentar a arquitetura visual e o fluxo de navegação de todas as telas customizadas de **Data Journey** (em resolução base `1920x1080`) antes da implementação em Ren'Py Screen Language, eliminando retrabalho de layout.

---

## Requisitos

> **Glifos:** ver a tabela em "Tokens e Estilos". Só símbolos cobertos pela `M PLUS 1p`; nada de emoji. **Exceção (aprovada em 2026-12-28):** mensagens do NekoSlack podem usar esta lista fechada, desenhada pela fonte de emoji do Ren'Py: ⏳ 🌇 🌟 🌱 🌳 🌴 🌷 🍿 🎁 🎂 🎈 🎉 🏆 🏊 🐱 👀 👋 👏 💛 💪 💾 📅 📈 📞 🖊 😄 😅 😱 🙂 🚀 🥳 🥹 🦉 🦵 🧼 🪑. Emoji novo entra aqui e no teste de glifos antes de ir para o roteiro; nome, botão e narração continuam sem emoji. `JetBrains Mono` só para identificadores técnicos em inglês (não tem kana/kanji nem ★ ♪).

### Requirement: Tokens e Estilos (`G3A-D5`)

Cor, coluna, glifo e atalho têm uma fonte só. A escala tipográfica (`DJ_TEXT_*` / `DJ_SPACE_*`) fica para depois do playtest.

- **Cores:** só constantes `DJ_*` de `game/gui.rpy`. Par texto/fundo ≥ 4,5:1 (≥ 3:1 só para negrito ≥ 24 px, marcado como tal), conferido por `tests/test_contrast.py`; par novo entra na lista do teste.
- **Telas de desafio (NekoCode):** cores `DJ_IDE_*` (tema One Dark) e botões `dj_btn_ide*`, sem moldura; só Testar e Entregar são cheios. Layout em `openspec/changes/add-notebook-os-frame/proposal.md`.
- **Tabelas:** célula com `style "dj_cell"` e larguras nas tuplas `DJ_FILTER_TABLE_COLUMNS`, `DJ_LOOP_TABLE_COLUMNS`, `DJ_DEBUG_TABLE_COLUMNS` e `DJ_TRAINING_LIST_COLUMNS`. Cabeçalho, linhas e total leem a mesma tupla; largura total é somada, nunca digitada.
- **Botões:** tamanho vem do estilo (`dj_btn_primary`, `dj_btn_primary_compact`, `dj_btn_ide*`), não de propriedade avulsa.
- **Fechar:** toda tela `modal` declara `key "game_menu"` (Esc e clique direito), nunca `K_ESCAPE`; `tools/repo_rules.py` barra. Tela que o jogador não pode fechar (crachá, desafio e Guia Mangá da história, card final) usa `DJ_OPEN_GAME_MENU`, para Salvar e Preferências continuarem à mão.
- **Roda do mouse / PageUp:** toda tela `modal` declara também `key "rollback"` e `key "rollforward"` com `NullAction()` (as de desafio herdam de `dj_ide_window`). A tela de cima não herda o bloqueio da de baixo: sem isso, rolar no Caderno voltava a história e apagava o desafio. `tools/repo_rules.py` barra.

| Glifo | Único significado |
| :--- | :--- |
| `►` / `◄` | ação clicável, avançar / voltar |
| `▶` | executar os testes |
| `●` | opção atual |
| `▼` / `▲` | lista aberta; mover regra para baixo / cima |
| `✓` / `✗` | passou, confirmado ou pergunta já feita / falhou |
| `✕` | fechar |
| `★` / `♪` | Rank, selo SSR e Bond Event disponível / afinidade |
| `•` | separador, pendente |
| `·` | espaço, só no resultado de teste que falhou (Cap. 1 em diante; entra no teste de glifos com a tela) |

`▶` só sai como texto porque `style default` usa `prefer_emoji False`. `tests/test_glyph_coverage.py` confere se cada caractere existe na fonte que o desenha.

| `zorder` | Tela |
| :--- | :--- |
| 40 / 41 | chat do NekoSlack / resposta no chat |
| 50 / 100 | HUD / menu rápido |
| 105 | card final |
| 110 | crachá, menu Desafios |
| 115 / 118 | desafio / Cartão de Missão |
| 120 / 130 | Caderno / Guia Mangá |
| 140 / 150 / 200 | toast de afinidade / aviso e "Onde parei" / confirmação |

#### Scenario: Tela modal nova
- **GIVEN** uma tela nova com `modal True` e sem `key "game_menu"`, `key "rollback"` ou `key "rollforward"`
- **WHEN** o QA Gate roda
- **THEN** ele reprova, apontando o arquivo e a linha.

---

### Requirement: HUD Estilo "RPG / Persona" Durante a Visual Novel

Durante as cenas normais de diálogo, o jogo DEVE exibir uma barra superior no **Modo Editorial Claro** puramente informativa (`#FAF6EE` translúcido + contorno inferior tinta `#1A233A` de 3px, harmonizando com a caixa de diálogo e a luz quente do lobby), sem duplicar botões do menu rápido inferior:
- **Esquerda:** Indicador de **Dia / Capítulo** (ex.: `CAP. 0 • OPEN HOUSE`) e **Cargo Atual** do protagonista (ex.: `Aspirante Zero`);
- **Direita:** Badges apenas das mentoras **já apresentadas na história** com seu Rank atual (`Yara ★1`, `Lia ★0`) — sem dar spoiler de personagens ainda não conhecidas;
- **Barra Inferior Unificada (`quick_menu`, dentro da caixa `say`):** concentra todos os controles clicáveis alinhados ao grid do texto (`xsize gui.dialogue_width`) — **`[Caderno]`** à esquerda e `Voltar | Histórico | Auto | Pular | Salvar | Carregar | Config` à direita, com alvo `>= 44 px` e zero vazamento lateral.

```text
+-------------------------------------------------------------------------+
| [CAP. 0 • OPEN HOUSE]  [Cargo: Aspirante Zero]   [Yara ★1] [Lia ★0] [Caderno]|
+-------------------------------------------------------------------------+
|                                                                         |
|                      (Cenário + Sprites das Mentoras)                   |
|                                                         [Yara +2 ♪]     |
|                                                                         |
+-------------------------------------------------------------------------+
|  Yara                                                                   |
|  "Você veio pra Engenharia de Dados ou pro campeonato de cosplay?"      |
|                           [Histórico] [Auto] [Skip] [Save] [Load] [Cfg] |
+-------------------------------------------------------------------------+
```

- O HUD DEVE ser ocultado automaticamente durante telas modais (Painel *Guia Mangá*, Notebook do Estagiário, menus) e quando o jogador pressiona `H` (ocultar interface do Ren'Py).

#### Scenario: Exibição progressiva de mentoras no HUD sem spoiler
- **GIVEN** que o protagonista acabou de iniciar o Capítulo 0 e ainda não conheceu a Íris (Cap. 3) nem a Maya (Cap. 4)
- **WHEN** o HUD superior é renderizado
- **THEN** o HUD DEVE exibir apenas `Yara` e `Lia` (após cada uma entrar em cena)
- **AND** não DEVE exibir silhuetas ou nomes de personagens ainda não apresentadas

---

### Requirement: Tela do "Notebook do Estagiário" (Layout Dividido de Desafios)

> **Moldura em vigor (2026-12-25):** o Notebook é uma janela do NekoCode em tela cheia: barra de título, aba do arquivo + ferramentas, README (enunciado), editor à esquerda, terminal de testes e chat da mentora à direita, barra do PixelNeko OS embaixo. Medidas em `DJ_IDE_*`. O desenho abaixo registra só a divisão de conteúdo. Nada que pareça clicável pode ser enfeite.

A tela modal `laptop_challenge` DEVE seguir um layout dividido padronizado que se adapta do Capítulo 0 (blocos clicáveis) até o Arco 6 (PySpark), preservando sempre o **Mini-Retrato Reativo da Mentora** no quadrante inferior direito:

```text
+-------------------------------------------------------------------------+
| [NOTEBOOK DO ESTAGIÁRIO — Cap. 0: Filtro de Mochila] [Caderno] [Dica 1/3] |
+------------------------------------+------------------------------------+
|  ÁREA DE SOLUÇÃO (Esquerda)        |  TESTE EM TEMPO REAL (Direita)     |
|  * Cap. 0: Blocos IF/ELIF/ELSE     |  item_name            rarity  Ação |
|    clicáveis + setas [▲][▼]        |  Broken Wooden Stick  C      SELL  |
|  * Cap. 1+: Editor Python / SQL /  |  Slime Jelly          C      SELL  |
|    API / Construtor de DAG / Spark |  Silver Knight Shield R      KEEP  |
|                                    |  Moonlight Bow        SR     KEEP  |
|  1. IF   [rarity == "SSR"]         |  Astral Dragon Blade  SSR  LOCK_SSR|
|     ->   ["LOCK_SSR"]      [▲][▼]  |  Status: 5/5 PASS                  |
|  2. ELIF [rarity in R/SR]          +------------------------------------+
|     ->   ["KEEP"]          [▲][▼]  | [Mini-Retrato Yara/Lia (expressivo)|
|  3. ELSE                           |  Fala reativa cômica em tempo real |
|     ->   ["SELL"]          [▲][▼]  |  ou texto da Dica Nível 1 / 2 / 3] |
|                                    |                                    |
|  [ ▶ TESTAR REGRAS ]               |  [ Concluir (habilita no 5/5) ]    |
+------------------------------------+------------------------------------+
```

#### Scenario: Abertura do Caderno sem perder o rascunho do desafio
- **GIVEN** que o jogador já configurou regras (ou digitou código) na área esquerda do Notebook do Estagiário
- **WHEN** clica no botão `[Caderno]` no topo da tela
- **THEN** o Caderno do Estagiário DEVE abrir como sobreposição modal
- **AND** ao fechar o Caderno, todas as regras/código em edição no Notebook DEVEM permanecer intactos

---

### Requirement: Tela de Explicação Estilo *Guia Mangá* (`manga_panel`)

A tela de mentoria visual DEVE exibir os quadros explicativos de 3 a 5 páginas curtas sem sobrecarregar o jogador. Cada quadro tem uma descrição (`alt`) nos 3 idiomas, lida pelo Self-Voicing:

```text
+-------------------------------------------------------------------------+
|  [GUIA MANGÁ • ALGORITMOS]                                 [Página 2/4] |
+-------------------------------------------------------------------------+
|                                                                         |
|              +-------------------------------------------+              |
|              |    Painel / Diagrama Estilo Mangá         |              |
|              |    (Ex.: Guarda-costas checando `rarity`) |              |
|              +-------------------------------------------+              |
|                                                                         |
+-------------------------------------------------------------------------+
| [Mini-Retrato Yara/Lia] "Cada item chega com a etiqueta `rarity`..."    |
| [ ◄ Anterior ]                                           [ Próximo ► ]  |
+-------------------------------------------------------------------------+
```

---

### Requirement: Saves entre Capítulos e "Onde eu Parei"
Aprovado em 2026-12-28, para o Cap. 1 em diante.
- **Mesmo save:** o card final de cada capítulo DEVE ter "Continuar para o Capítulo N" quando o próximo existir. Save parado no card do Cap. 0 também entra no Cap. 1. Quem não tem save joga o Cap. 0.
- **Save por episódio:** o jogo DEVE salvar sozinho no começo de cada episódio, em página própria, com os 10 últimos. O nome mostra o episódio e o protagonista.
- **Regras do save por episódio (aprovadas em 2026-12-28):** repetir um episódio na mesma partida troca o save dele; os 10 lugares valem para todas as partidas; o Cap. 0 não tem save de episódio; em "Episódios" e "Auto" só se carrega ou apaga. As duas páginas mostram os 10 saves, com rolagem.
- Se o disco recusar a gravação, a história DEVE seguir, e o cartão DEVE avisar.
- A roda de perguntas NÃO DEVE gerar save automático.
- **Abertura:** todo episódio DEVE começar com um cartão de semana, dia e título.
- **Resumo:** ao voltar depois de 3 dias ou mais, o jogo DEVE mostrar 3 linhas: o que aconteceu, o que ele quer agora e se há convite esperando. O mesmo resumo fica no Caderno, na aba "Onde eu parei". Os 3 dias contam da última vez que ele jogou, e não da data do save escolhido.

#### Scenario: Volta depois de uma semana
- **GIVEN** um save do episódio 1.4 feito há 7 dias
- **WHEN** o jogador clica em Continuar
- **THEN** o resumo do 1.4 DEVE aparecer antes da cena
- **AND** fechar o resumo DEVE levar ao ponto exato do save

#### Scenario: Roda com muitas perguntas
- **GIVEN** que o jogador abre uma roda de perguntas
- **WHEN** ele faz todas
- **THEN** nenhum save automático antigo DEVE ser apagado por causa dela

---

### Requirement: Roda de Perguntas e Histórico Completo
Aprovado em 2026-12-28, para o Cap. 1 em diante.
- **Roda:** a lista DEVE voltar depois de cada resposta. Pergunta feita ganha `✓` e pode ser repetida; pergunta nova entra logo abaixo da que a abriu.
- A saída DEVE ser sempre o último botão, com outra cor. São no máximo 6 botões na tela, contando a saída. Se não couber tudo, a pergunta já feita cede o lugar, e as últimas da lista esperam uma vaga.
- A lista fica à direita, e quem responde, à esquerda.
- As perguntas feitas DEVEM ficar no save.
- **Histórico:** DEVE guardar também a opção escolhida, a pergunta feita e as mensagens do NekoSlack, na ordem em que apareceram.

#### Scenario: Pergunta que abre outra
- **GIVEN** uma roda com 3 perguntas e a saída
- **WHEN** o jogador faz a primeira e ela abre uma nova
- **THEN** a lista DEVE voltar com `✓` na primeira e a nova logo abaixo dela
- **AND** o histórico DEVE mostrar a pergunta antes da resposta

---

### Requirement: Tela do "Caderno do Estagiário" (`notebook_glossary`)

Acessível pelo HUD ou dentro de qualquer desafio, o Caderno DEVE organizar o progresso em **3 abas claras**:
1. **Conceitos (*Guia Mangá*):** lista de conceitos desbloqueados agrupados por Arco, permitindo rever resumos e painéis visuais;
2. **Vínculos & Perfil:** cargo atual do protagonista + cards das mentoras conhecidas com Rank `★0–★5`, barra para o próximo Rank e status dos *Bond Events*;
3. **Desafios & Maestria:** histórico de desafios concluídos com o melhor Rank (`S`, `A`, `B`) e botão para rejogar qualquer desafio em busca de Rank S.

---

### Requirement: Tela "Capítulos" no Menu Principal (Should Have — marco do Cap. 1)

Fora do escopo do Vertical Slice do Cap. 0. Quando o Cap. 1 existir, o Menu Principal DEVE ganhar o botão **Capítulos**, com:
1. Lista de capítulos em ordem; os ainda não alcançados aparecem bloqueados (cadeado), sem spoiler de título além do número;
2. Por capítulo concluído: título, melhor Rank de Maestria (`S`, `A`, `B`) e vínculos obtidos;
3. **Modo Revisitar:** reabre o capítulo a partir de um estado isolado, sem alterar o save atual. Afinidade e *Bond Events* NÃO são creditados (anti-farm), mesma regra do rejogo de desafios no Caderno;
4. Fonte de dados: `persistent.*` (capítulos concluídos e melhor Rank), pois a tela fica fora de um playthrough.

#### Scenario: Revisitar capítulo concluído sem farm de afinidade
- **GIVEN** que o jogador concluiu o Cap. 0 com Rank A e afinidade Yara ★1
- **WHEN** ele abre **Capítulos** no Menu Principal e revisita o Cap. 0
- **THEN** ele joga o capítulo inteiro e pode melhorar o Rank exibido na lista
- **AND** nenhum ponto de afinidade é somado ao seu save principal.

---

### Requirement: Tela Inicial de Nome do Protagonista

Ao clicar em **Novo Jogo**, o jogo DEVE exibir uma tela estilizada como "Crachá de Visitante — Open House PixelNeko Studios" onde o jogador digita o nome do protagonista (padrão pré-preenchido/sugerido: `Ren`, máximo ~16 caracteres, removendo espaços vazios extras).

### Requisito: Apagar Saves nas Telas Salvar/Carregar
Cada slot ocupado (Auto, Rápido e páginas 1–5) DEVE mostrar um botão **"Apagar"** no canto inferior direito; a tecla `Delete` sobre o slot faz o mesmo. Toda exclusão passa pela confirmação traduzida "Apagar este save? Esta ação não pode ser desfeita." e remove **só aquele arquivo**: desbloqueios e preferências (`persistent.*`) nunca são apagados por esta tela.

#### Cenário: Apagar um save sem perder desbloqueios
- **GIVEN** o jogador tem saves no slot 1 e preferências salvas
- **WHEN** clica em "Apagar" no slot 1 e confirma com "Sim"
- **THEN** o slot 1 passa a mostrar "Slot vazio"
- **AND** os outros slots, o idioma e os toggles de acessibilidade permanecem iguais
- **AND** "Não" fecha a confirmação sem apagar nada.

---

### Requirement: Menu Principal com Key Art, Continuar e Idioma (GAP-D5 / Refino Visual)

O Menu Principal (`main_menu`) DEVE seguir a identidade editorial Mangá Moderno Colorido com composição assimétrica sobre o cenário real do estúdio:
1. **Coluna esquerda (Editorial Claro):** painel `#FAF6EE` com contorno tinta `#1A233A` e barra de acento, contendo título estilizado, tag de versão, menu vertical com **Continuar** (ação nativa `Continue()`, com estado `insensitive` claro quando não há save), **Novo Jogo** (CTA primário), **Carregar**, **Preferências**, **Sobre** e **Sair** + seletor rápido de idioma (`PT-BR` / `EN` / `日本語`).
2. **Coluna direita (Vitrine Lobby + Mentoras):** cenário `pixelneko_lobby.png` com vinheta quente suave, exibindo `yara smug` e `lia excited` ancoradas na base (`yalign 1.0`, sem corte flutuante) e card editorial compacto sem cobrir os rostos nem o tronco principal das mentoras.

#### Scenario: Abertura do Menu Principal com ou sem saves
- **GIVEN** que o jogador abre o jogo no Menu Principal
- **WHEN** não existe nenhum save salvo
- **THEN** o botão **Continuar** aparece desabilitado (`insensitive`) sem quebrar o layout
- **AND** quando existe ao menos um save, clicar em **Continuar** carrega diretamente o save mais recente
- **AND** Yara e Lia aparecem ancoradas na base (`yalign 1.0`) sobre o lobby real à direita sem sobrepor os botões de navegação.

---

### Requirement: Tela de Finalização da Demo / Capítulo 0 (`chapter_end_card`)

Ao concluir o Prólogo (mesmo com os próximos capítulos ainda em desenvolvimento), o jogo DEVE exibir uma tela modal cheia dedicada em estilo página final de volume de mangá (`zorder 105`, ocultando o HUD) sobre `pixelneko_lobby.png` com vinheta suave e `yara happy` + `lia excited` ancoradas à direita (`yalign 1.0`):
1. **Selo honesto de Demo Concluída:** cabeçalho `FIM DA DEMO • CAPÍTULO 0 CONCLUÍDO`, título `"Nunca Venda Seu SSR!"`, nome do jogador e cargo conquistado (`Pré-Selecionado — Lógica Aprovada`).
2. **Resumo Ao Vivo (nunca congelado por valor):**
   - **Maestria Técnica:** lê `challenge_mastery` em tempo real pelo `ChapterSummary` (`game/engines/progression/chapter_summary.py`), exibindo o Rank do capítulo (`S / A / B`), 1 linha por desafio (nome curto + Rank), selo `★ SELO SSR` (no Rank S) e uma dica do capítulo inteiro (com a afinidade restante só quando ainda há pontos a ganhar).
   - **Vínculos & Gancho do Cap. 1:** lê `affinity_points` ao vivo exibindo Yara e Lia com Rank `★X / 5`, barra de progresso e badge `♪ Bond Event 1 desbloqueado — disponível no Cap. 1` quando `rank >= 1`.
   - **Teaser do Capítulo 1:** prévia de *"Capítulo 1: Café, Gambiarras e Seu Primeiro Script Python!"* + orientação para salvar o progresso.
3. **4 Ações Diretas e Seguras (sem saída abrupta para o Menu Principal):**
   - **`► Rejogar: <nome do desafio>`** *(CTA primário; nomeia o desafio de Rank mais fraco e some quando todos estão em Rank S, deixando `Abrir Caderno` como CTA na largura toda)* → `Show(screen_for_challenge(alvo), challenge_id=alvo, is_replay=True)` (`zorder 115`), atualizando a tela final instantaneamente ao concluir (com anti-farm ativo);
   - **`Abrir Caderno`** → `Show("notebook_glossary", initial_tab=DJ_TAB_CONCEPTS, in_challenge=False)` (`zorder 120`);
   - **`Salvar Progresso`** → `ShowMenu("save")`;
   - **`Voltar ao Menu Principal`** → único botão que encerra o capítulo, com `MainMenu()` (pede confirmação, para ninguém perder o que não salvou) (com `rollback` bloqueado na tela final).

#### Scenario: Replay pela Tela Final atualiza Rank S ao vivo sem farm infinito
- **GIVEN** que o jogador concluiu o Capítulo 0 com Rank B e está na tela `chapter_end_card`
- **WHEN** clica em **► Rejogar: <desafio>** e conclui sem dicas o único desafio abaixo de S
- **THEN** o replay fecha só a tela do desafio, mantendo a tela `chapter_end_card` aberta por baixo
- **AND** o resumo da tela final atualiza imediatamente para `RANK S` + `★ SELO SSR` e reflete o `+1` de afinidade restante (respeitando o teto anti-farm `+2`).
