# Especificação: Fase 1 — Conceito, Pilares de Design e Viabilidade (High Concept)

## Propósito

Registrar os pré-requisitos completos da **Fase 1 (Conceito / Ideação)** antes de detalhar a Pré-Produção e o código do jogo, servindo como bússola de decisões (*tiebreakers*) e contrato de viabilidade para **Data Journey**.

---

## Requisitos

### Requirement: High Concept e Fantasia do Jogador

O jogo DEVE manter um conceito de alto nível claro, capaz de resumir sua proposta em uma frase e orientar todas as decisões de narrativa, arte e mecânica.

- **Título provisório:** Data Journey
- **Pitch em 1 frase:** *Uma Visual Novel de comédia e romance slice-of-life inspirada no Guia Mangá onde você, fã nº 1 do RPG Gacha "Starlight Chronicles", chega sem saber nada ao processo seletivo da PixelNeko Studios, tenta impressionar a Engenheira de Dados Sênior (Yara) e conta com um elenco de mentoras para aprender Engenharia de Dados de verdade dentro do próprio jogo.*
- **Fantasia do jogador:** "Eu comecei sem saber absolutamente nada, dei boas risadas no escritório da PixelNeko Studios, conquistei o respeito (e o coração) da Yara e do time — e no final eu realmente aprendi a programar, escrever SQL, consumir APIs e montar pipelines usando dados de games."
- **Nome da startup de games:** **PixelNeko Studios**
- **Jogo carro-chefe da startup:** **Starlight Chronicles** *(RPG Gacha de fantasia — fonte dos datasets de invocações, taxas SSR/SR/R, sistema de pity, eventos, economia de gemas e servidores)*

#### Scenario: Validação de aderência de uma nova ideia ao High Concept
- **GIVEN** que uma nova mecânica, cena ou módulo técnico é proposto
- **WHEN** avaliado contra o High Concept
- **THEN** a proposta DEVE reforçar simultaneamente a fantasia de aprendizado prático real e o tom de comédia/romance *slice-of-life* na startup de games

---

### Requirement: Pilares de Design (Critérios de Desempate)

O projeto DEVE obedecer a **3 Pilares de Design** imutáveis para resolver qualquer dúvida de escopo ou mecânica:

1. **Pilar 1 — Prática Real In-Game:** Nenhum conceito técnico fica só na teoria; todo capítulo culmina em resolver um problema real dentro do jogo (código, SQL, API, DAG ou PySpark simulado).
2. **Pilar 2 — Humor e Carinho Antes de Jargão:** O jogador começa no nível zero; piadas de escritório, romance *slice-of-life* e analogias visuais estilo *Guia Mangá* sempre vêm antes da sintaxe técnica.
3. **Pilar 3 — Vertical Slices Episódicos:** Construir e validar 1 episódio jogável pequeno por vez (começando pelo Capítulo 0), garantindo progresso constante e baixo risco de abandono.

#### Scenario: Resolução de conflito de design pelos Pilares
- **GIVEN** que surge dúvida entre adicionar uma explicação longa em texto ou um mini-desafio interativo curto
- **WHEN** os Pilares de Design são aplicados como critério de desempate
- **THEN** a equipe DEVE optar pela explicação visual curta seguida de prática real (Pilares 1 e 2)

---

### Requirement: Público-Alvo, Sessão de Jogo, Plataforma e Idiomas

O jogo DEVE ser projetado para o seguinte perfil de experiência:
- **Público-alvo primário:** Iniciantes absolutos em programação/dados, estudantes de tecnologia/transição de carreira e fãs de anime/mangá/Visual Novels que querem aprender Engenharia de Dados de forma leve e divertida (público Brasil + internacional).
- **Classificação indicativa e tom do romance:** **Livre / 12+** (*slice-of-life* romântico fofo e comédia leve no estilo *Wotakoi* / *New Game!*, zero conteúdo adulto/NSFW) — garantindo distribuição livre em itch.io, Steam, criadores de conteúdo tech, escolas e faculdades.
- **Duração alvo:**
  - **Prólogo / Vertical Slice (Capítulo 0):** ~10–15 minutos (onboarding acolhedor sem sobrecarga);
  - **Jogo Completo (Arcos 1 a 6 — 6 Semanas na PixelNeko):** **10 a 15+ horas** distribuídas em 15–18 episódios curtos (15–25 min cada), rotina de escritório (**NekoSlack** + Mapa de Tempo Livre), *Bond Events* (Ranks 1–5) e múltiplos finais.
- **Estrutura dos Arcos futuros:** Cada Arco técnico (Arcos 1 a 6) DEVE corresponder a **1 Semana da Contagem Regressiva para o Mega Evento de Aniversário de 1 Ano de *Starlight Chronicles***, dividido em **2 a 3 episódios curtos**, com rotina de escritório (NekoSlack + Mapa do Escritório) e culminando em um **"Incidente de Sexta-Feira às 17h"** (mini-boss integrador com dados sujos reais e Medidor de Saúde do Servidor).
- **Plataforma primária:** **PC-first (Windows/Linux/macOS)** via **Ren'Py 8.x**, rodando 100% offline e construído com **motores 100% Python puro + `sqlite3`** para manter portabilidade futura para Web (itch.io) e Android sem retrabalho.
- **Protagonista:** Masculino fixo (pronomes `ele/dele`, nome editável pelo jogador) para fluidez natural de flexão em PT-BR, EN e JA.
- **Idiomas e Dublagem:**
  - **Vozes / Dublagem das personagens:** **Japonês (JA)** (suporte a `config.auto_voice` e clipes de reação estilo anime);
  - **Texto, Interface, Enunciados e Legendas:** **Português do Brasil (PT-BR)**, **Inglês (EN)** e **Japonês (JA)** selecionáveis pelo jogador, usando fonte compatível com acentuação Latin + CJK (ex.: *Noto Sans JP* ou *M PLUS 1p*);
  - **Identificadores técnicos nos desafios:** código, variáveis, tabelas/colunas e tokens de saída sempre em **Inglês simples** (ex.: `players`, `rarity`, `"LOCK_SSR"`, `"KEEP"`, `"SELL"`), alinhados ao mercado real de dados e com validação única entre os 3 idiomas.

---

### Requirement: Viabilidade e Restrições Reais

O planejamento DEVE respeitar as restrições reais de produção para manter o projeto concluível:
- **Estrutura de produção:** Criador solo iniciante em game design/Ren'Py com assistência contínua de IA (OpenSpec + Skills).
- **Estratégia de arte:** Placeholders padronizados na Pré-Produção e Vertical Slice; assets definitivos estilo mangá produzidos com ferramentas acessíveis sem exigir desenho manual (VRoid Studio / Mannequin / Krita / Figma / packs licenciados / IA consistente).
- **Estratégia de localização e vozes:**
  - Arquitetura multi-idioma (`_("...")`, `game/tl/english/`, `game/tl/japanese/`, fonte CJK+Latin e `config.auto_voice`) configurada desde o Dia 1 para evitar retrabalho;
  - Nos protótipos e Vertical Slice, utilizar clipes curtos de reação ou vozes sintéticas japonesas gratuitas/licenciadas (ex.: **VOICEVOX** com créditos), deixando gravação/dublagem integral final apenas **após o congelamento do roteiro** na Fase 4 (regra de estúdio para não desperdiçar gravações com falas alteradas).
- **Estratégia técnica:** Zero dependências pesadas para o jogador (sem Java/JVM, Docker ou banco externo); tudo roda embutido no Python 3 do Ren'Py (`sqlite3`/camada DuckDB, mock HTTP offline, simuladores didáticos de DAG e PySpark).
- **Distribuição inicial prevista:** Build gratuita/indie (ex.: **itch.io**) para validação com jogadores reais (playtest) antes de pensar em expansão comercial.

---

### Requirement: Escopo MoSCoW do Primeiro Marco (Vertical Slice — Capítulo 0)

Para blindar o projeto contra excesso de escopo na entrada da Fase 2/3, os elementos do primeiro marco DEVEM seguir a matriz MoSCoW:

| Feature / Elemento | Prioridade | Notas |
| :--- | :--- | :--- |
| Escolha do nome do protagonista + estado `default` (Save/Load) | **Must Have** | Base do Ren'Py |
| Arquitetura i18n (PT-BR / EN / JA), fonte CJK+Latin e canal `voice` (`auto_voice`) prontos | **Must Have** | Evita retrabalho estrutural futuro |
| Cena cômica de abertura + introdução de Yara e Lia | **Must Have** | Estabelece tom e contraste cômico |
| Tela de explicação visual estilo *Guia Mangá* (3–5 painéis) | **Must Have** | Pilar 2 |
| "Notebook do Estagiário" com 1 desafio prático real (Filtro de Mochila/Raridade) + dicas em 3 níveis | **Must Have** | Pilar 1 |
| "Caderno do Estagiário" (glossário consultável) | **Must Have** | Apoio ao iniciante zero |
| Sistema básico de afinidade com Yara e Lia | **Must Have** | Base do harém/romance |
| Tradução completa do Capítulo 0 em EN e JA + amostra de clipes de voz em japonês (ex.: VOICEVOX) | **Should Have** | Valida troca de idioma e game feel anime no playtest |
| Trilha sonora/SFX temporários livres de direitos | **Should Have** | Aumenta o "game feel" no playtest |
| Sprites definitivos desenhados/renderizados | **Could Have** | Pode ficar para depois do playtest com placeholders |
| Dublagem integral definitiva de todas as falas | **Won't Have (no Cap. 0)** | Só gravar/finalizar após congelar o roteiro (Fase 4) |
| Motores de SQL/DuckDB, Mock de APIs, DAGs e PySpark | **Won't Have (no Cap. 0)** | Entram nos Arcos 2 a 6, um por mudança no OpenSpec |

---

### Requirement: Registro de Riscos e Blindagens de Estúdio

O projeto DEVE obedecer às seguintes blindagens estratégicas para evitar colapso de escopo na Fase 4 (Produção):

| Risco Identificado | Severidade | Blindagem Obrigatória |
| :--- | :--- | :--- |
| **Explosão combinatória de rotas (Harém x 7 Arcos)** | Alta | Estrutura **Tronco Comum + Bond Events + Finais no Encerramento**: todos os 7 arcos técnicos acontecem na linha principal única; afinidade desbloqueia eventos opcionais curtos (almoço/café/pós-expediente), variações de diálogo/ciúmes e o final romântico na efetivação Júnior. |
| **Imposto dos 3 idiomas + Dublagem JP (burnout solo)** | Alta | Arquitetura i18n (`game/tl/`, `_("...")`, fonte CJK+Latin) e `config.auto_voice` prontas no Dia 1, porém **produção escalonada**: escrever e validar 100% em PT-BR primeiro usando **clipes curtos de voz JP** (10–15 reações por personagem); traduzir para EN/JA e expandir falas dubladas apenas por episódio congelado pós-playtest. |
| **Desequilíbrio didático (raso demais vs. prova chata)** | Alta | Dividir Arcos 1–6 em **2–3 episódios curtos (10–20 min)** fechando cada arco com um **"Incidente de Sexta-Feira às 17h"** que integra o novo conceito aos anteriores. |
| **Efeito "Frankenstein Visual"** | Média | Manter placeholders nas Fases 2–3 e fechar **1 única pipeline de sprites + guia de paleta/estilo** antes de produzir arte definitiva na Fase 4. |
| **Dependências pesadas / portabilidade** | Média | 100% Python puro + `sqlite3`/camada DuckDB (zero JVM, Docker ou binários C++ obrigatórios). |

---

### Requirement: Critérios de Saída da Fase 1 (Gate 1 -> Fase 2)

**Status do Gate 1:** **APROVADO 10/10 (2026-12-22)** — Todas as blindagens de estúdio incorporadas; projeto liberado oficialmente para a **Fase 2 (Pré-Produção)**.

Critérios validados:
1. [x] Nome da startup (**PixelNeko Studios**) e jogo carro-chefe (**Starlight Chronicles** — RPG Gacha de fantasia) definidos;
2. [x] Público-alvo, classificação (**Livre/12+**), duração (10–20 min; arcos de 2–3 episódios), plataforma (**PC-first 100% Python puro**, portável para Web/Android), idiomas (Vozes JA; Texto PT-BR/EN/JA escalonado; código/datasets em Inglês simples) e protagonista (masculino, nome editável) confirmados;
3. [x] Elenco do Capítulo 0 (**Yara** + **Lia**), estrutura de rotas (**Tronco Comum + Bond Events + Finais no Encerramento**), gancho cômico (Open House/Entrevista) e interação do 1º desafio (blocos/regras clicáveis visuais de lógica SE/SENÃO no Filtro de Mochila) aprovados;
4. [x] Registro de Riscos e Blindagens de Estúdio validado antes do início da Pré-Produção.

## Log de Decisões (Fase 1)
- **2026-12-22:** Definida startup **PixelNeko Studios** e RPG Gacha **Starlight Chronicles** como fonte temática de todos os datasets do currículo.
- **2026-12-22:** Definido protagonismo masculino fixo com nome editável para garantir naturalidade de flexões em PT-BR e JA sem multiplicar variantes de texto.
- **2026-12-22:** Definido que o Capítulo 0 (Algoritmos) usa **blocos/regras clicáveis visuais** para iniciantes absolutos, reservando o editor de código Python digitado para o Capítulo 1+.
- **2026-12-22:** Padronizados identificadores técnicos (variáveis, tabelas, colunas e códigos de saída) em Inglês simples em todos os idiomas, mantendo UI/diálogos/dicas traduzidos em PT-BR, EN e JA com vozes em JA.
- **2026-12-22:** Fixada arquitetura **100% Python puro + `sqlite3`/camada compatível com DuckDB** (PC-first, sem binários C++ obrigatórios) para viabilizar builds Web/Android futuros.
- **2026-12-22:** Aprovadas as 5 blindagens de estúdio (Tronco Comum + Bond Events, localização escalonada pós-script-freeze com clipes curtos de voz JP, arcos de 2–3 episódios com "Incidente de Sexta-Feira às 17h", coesão visual de 1 pipeline de sprites antes da Fase 4 e classificação Livre/12+). **Gate 1 encerrado com 10/10.**
- **2026-12-22:** Incorporadas as **4 Camadas de Profundidade Macro (Arcos 1–6 — meta de 10–15+ horas)** no OpenSpec: Rotina de Escritório (`office-life-hub`: NekoSlack + Calendário 6 Semanas + Mapa da PixelNeko), Estação de Trabalho em 4 Abas com dados sujos reais e Medidor de Saúde do Servidor, Trama do Mega Evento de Aniversário de 1 Ano de *Starlight Chronicles*, e arcos emocionais profundos para Yara e Lia — preservando o Capítulo 0 enxuto como Prólogo / Vertical Slice.

#### Scenario: Aprovação do Gate 1 para iniciar a Pré-Produção Técnica
- **GIVEN** que todos os 3 critérios de saída da Fase 1 estão preenchidos e sincronizados no OpenSpec
- **WHEN** o criador aprova o conceito fechado
- **THEN** o projeto DEVE avançar oficialmente para a **Fase 2 (Pré-Produção: GDD detalhado do Cap. 0 + instalação do Ren'Py + protótipo técnico)**
