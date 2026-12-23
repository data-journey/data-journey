# Especificação: Wireframes e Fluxo de Telas (UI/UX)

## Propósito

Documentar a arquitetura visual e o fluxo de navegação de todas as telas customizadas de **Data Journey** (em resolução base `1920x1080`) antes da implementação em Ren'Py Screen Language, eliminando retrabalho de layout.

---

## Requisitos

> **Glifos:** rótulos de UI usam apenas símbolos cobertos pela `M PLUS 1p` (★ ♪ ▶ ◀ ▲ ▼ ► ◄ ✓ ✕ ✗ •); nada de emoji. `JetBrains Mono` só para identificadores técnicos em inglês (não tem kana/kanji nem ★ ♪).

### Requirement: HUD Estilo "RPG / Persona" Durante a Visual Novel

Durante as cenas normais de diálogo, o jogo DEVE exibir uma barra superior discreta e estilizada no estilo RPG/Persona contendo:
- **Esquerda:** Indicador de **Dia / Capítulo** (ex.: `CAP. 0 • OPEN HOUSE`) e **Cargo Atual** do protagonista (ex.: `Aspirante Zero`);
- **Centro-Direita:** Mini-retratos apenas das mentoras **já apresentadas na história** com seu Rank atual (`Yara ★1`, `Lia ★0`) — sem dar spoiler de personagens ainda não conhecidas;
- **Extremo Direito:** Botão rápido **`[Caderno]`** (abre o Caderno do Estagiário) e atalho de **Config/Idioma**.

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
- **GIVEN** que o protagonista acabou de iniciar o Capítulo 0 e ainda não conheceu a DBA (Arco 2) nem a Engenheira de Analytics (Arco 5)
- **WHEN** o HUD superior é renderizado
- **THEN** o HUD DEVE exibir apenas `Yara` e `Lia` (após cada uma entrar em cena)
- **AND** não DEVE exibir silhuetas ou nomes de personagens ainda não apresentadas

---

### Requirement: Tela do "Notebook do Estagiário" (Layout Dividido de Desafios)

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

A tela de mentoria visual DEVE exibir os quadros explicativos de 3 a 5 páginas curtas sem sobrecarregar o jogador:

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

### Requirement: Menu Principal com Key Art, Continuar e Idioma (GAP-D5)

O Menu Principal (`main_menu`) DEVE seguir a identidade editorial Mangá Moderno Colorido com composição assimétrica:
1. **Coluna esquerda:** título estilizado, tag de versão e menu vertical contendo **Continuar** (ação nativa `Continue()`, desabilitada quando não há save), **Novo Jogo**, **Carregar**, **Preferências**, **Sobre** e **Sair** + seletor rápido de idioma (`PT-BR` / `EN` / `日本語`).
2. **Coluna direita (Key Art / Vitrine das Mentoras):** exibição das sprites oficiais da **Yara** (`yara smug`) e da **Lia** (`lia excited`) sobre o fundo editorial, ancoradas na base para dar presença de elenco já na abertura.

#### Scenario: Abertura do Menu Principal com ou sem saves
- **GIVEN** que o jogador abre o jogo no Menu Principal
- **WHEN** não existe nenhum save salvo
- **THEN** o botão **Continuar** aparece desabilitado (`insensitive`) sem quebrar o layout
- **AND** quando existe ao menos um save, clicar em **Continuar** carrega diretamente o save mais recente
- **AND** Yara e Lia aparecem enquadradas à direita sem sobrepor os botões de navegação.
