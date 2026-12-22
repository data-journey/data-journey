# Especificação: Wireframes e Fluxo de Telas (UI/UX)

## Propósito

Documentar a arquitetura visual e o fluxo de navegação de todas as telas customizadas de **Data Journey** (em resolução base `1920x1080`) antes da implementação em Ren'Py Screen Language, eliminando retrabalho de layout.

---

## Requisitos

### Requirement: HUD Estilo "RPG / Persona" Durante a Visual Novel

Durante as cenas normais de diálogo, o jogo DEVE exibir uma barra superior discreta e estilizada no estilo RPG/Persona contendo:
- **Esquerda:** Indicador de **Dia / Capítulo** (ex.: `CAP. 0 • OPEN HOUSE`) e **Cargo Atual** do protagonista (ex.: `Aspirante Zero`);
- **Centro-Direita:** Mini-retratos apenas das mentoras **já apresentadas na história** com seu Rank atual (`Yara ★1`, `Lia ★0`) — sem dar spoiler de personagens ainda não conhecidas;
- **Extremo Direito:** Botão rápido **`[Caderno]`** (abre o Caderno do Estagiário) e atalho de **Config/Idioma**.

```text
+-------------------------------------------------------------------------+
| [CAP. 0 • OPEN HOUSE]  [Cargo: Aspirante Zero]   [Yara ★1] [Lia ★0] [📖]|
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
| [💻 NOTEBOOK DO ESTAGIÁRIO — Cap. 0: Filtro de Mochila]  [📖] [💡 0/3]  |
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
- **WHEN** clica no botão `[📖 Caderno]` no topo da tela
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

### Requirement: Tela Inicial de Nome do Protagonista

Ao clicar em **Novo Jogo**, o jogo DEVE exibir uma tela estilizada como "Crachá de Visitante — Open House PixelNeko Studios" onde o jogador digita o nome do protagonista (padrão pré-preenchido/sugerido: `Ren`, máximo ~16 caracteres, removendo espaços vazios extras).
