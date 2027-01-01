# Especificação: Fase 1 — Conceito, Pilares de Design e Viabilidade (High Concept)

## Propósito

Registrar os pré-requisitos completos da **Fase 1 (Conceito / Ideação)** antes de detalhar a Pré-Produção e o código do jogo, servindo como bússola de decisões (*tiebreakers*) e contrato de viabilidade para **Data Journey**.

---

## Requisitos

### Requirement: High Concept e Fantasia do Jogador

O jogo DEVE manter um conceito de alto nível claro, capaz de resumir sua proposta em uma frase e orientar todas as decisões de narrativa, arte e mecânica.

- **Título oficial provisório:** Data Journey *(subtítulo opcional estilo mangá a avaliar antes do lançamento comercial)*
- **Pitch em 1 frase:** *Uma Visual Novel de comédia e romance slice-of-life inspirada no Guia Mangá onde você, fã nº 1 do RPG Gacha "Starlight Chronicles", chega sem saber nada ao processo seletivo da PixelNeko Studios, tenta impressionar a Engenheira de Dados Sênior (Yara) e conta com um elenco de mentoras para aprender Engenharia de Dados de verdade dentro do próprio jogo.*
- **Fantasia do jogador:** "Eu comecei sem saber absolutamente nada, dei boas risadas no escritório da PixelNeko Studios, conquistei o respeito (e o coração) da Yara e do time — e no final eu realmente aprendi a programar, escrever SQL, consumir APIs e montar pipelines usando dados de games."
- **Nome da startup de games:** **PixelNeko Studios**
- **Jogo carro-chefe da startup:** **Starlight Chronicles** *(RPG Gacha de fantasia — fonte dos datasets de invocações, taxas SSR/SR/R, sistema de pity, eventos, economia de gemas e servidores)*

### Requirement: Posicionamento de Mercado e Diferencial Único (USP)

O projeto DEVE manter diferenciação clara frente às referências próximas do mercado de jogos educativos e Visual Novels:
- **Jogos de programação/puzzles puros** (*while True: learn()*, *Human Resource Machine*, *Shenzhen I/O*): oferecem boa prática lógica, mas tendem a ser abstratos, intimidadores para iniciantes absolutos e sem conexão emocional forte com personagens.
- **Desafios educativos pontuais** (*SQL Murder Mystery*, plataformas de exercícios web): ensinam consultas isoladas, mas carecem de humor *slice-of-life*, progressão de carreira integrada e trilha completa de Engenharia de Dados.
- **Visual Novels de escritório/romance** (*Wotakoi*, *New Game!*, VNs indie no itch.io): entregam carisma e ritmo leve, mas não ensinam habilidades técnicas reais executáveis in-game.
- **Diferencial Único (USP) de *Data Journey*:** combinar **carisma de comédia romântica estilo *Guia Mangá*** + **datasets temáticos de um RPG Gacha** + **execução prática real 100% offline** (Algoritmos → Python → SQL → DuckDB → APIs → DAGs → PySpark), acolhendo o iniciante do nível zero sem punição.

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
- **Classificação indicativa e tom do romance:** **12+**, com o selo oficial vindo do questionário de cada loja (*slice-of-life* romântico fofo e comédia leve no estilo *Wotakoi* / *New Game!*, zero conteúdo adulto/NSFW) — garantindo distribuição livre em itch.io, Steam, criadores de conteúdo tech, escolas e faculdades.
- **Duração alvo:**
  - **Prólogo / Vertical Slice (Capítulo 0):** ~20 minutos (trio de desafios, decisão 2026-12-23) (onboarding acolhedor sem sobrecarga);
  - **Jogo Completo (Caps. 1 a 7 — 7 Semanas na PixelNeko):** **49 episódios curtos** (15–25 min cada, cerca de 12 a 20 horas) mais os finais; a duração segue o conteúdo e conceito não é cortado para caber em horas. Inclui rotina de escritório (**NekoSlack** + menu de Tempo Livre), *Bond Events* (Ranks 1–5) e múltiplos finais.
- **Estrutura dos capítulos futuros:** Cada capítulo (Caps. 1 a 7) DEVE corresponder a **1 Semana da Contagem Regressiva para o Mega Evento de Aniversário de 1 Ano de *Starlight Chronicles***, dividido em **5 a 9 episódios curtos** (mapa em `story-script/spec.md`, seções 4 e 8), com rotina de escritório (NekoSlack + Tempo Livre) e culminando em um **"Incidente de Sexta-Feira às 17h"** (mini-boss integrador com dados sujos reais e Medidor de Saúde do Servidor).
- **Plataforma primária:** **PC-first (Windows/Linux/macOS)** via **Ren'Py 8.x**, rodando 100% offline e construído com **motores 100% Python puro** para manter portabilidade futura para Web (itch.io) e Android sem retrabalho.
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
  - **Regras de padronização de idioma (2026-12-23):**
    - O PT-BR é o idioma base (`None`), e `game/tl/None/renpy_common.rpy` traduz para PT-BR as janelas internas do Ren'Py que o jogador vê (confirmações, save/load, acessibilidade, avisos). O mesmo vale para JA em `game/tl/japanese/renpy_common.rpy`. Console e ferramentas de dev ficam em inglês.
    - `_("...")` só marca texto exibido inteiro. Texto formatado em Python (`%`, `.format`) usa `__("...")`. Um `[var]` que guarda um `_()` usa `[var!t]`. Uma tela com `substitute False` recebe o texto já traduzido (ex.: `get_mentor_display_name`). O `tools/translation_check.py` barra `_("...") %`.
    - Os motores guardam o texto nos 3 idiomas e só escolhem o idioma na hora de exibir (ex.: `ChallengeResult.feedback_texts`).
    - **Em inglês em todos os idiomas, de propósito:** os tokens de código, os rótulos de status de teste (`PASS`, `FAIL`, `SKIPPED`, `PENDING`) e os nomes dos itens do dataset canônico (`item_name`, ex.: "Astral Dragon Blade"). Os contadores ("3/5 passaram") são traduzidos.
    - **Nomes das mentoras:** em katakana no JA (ヤラ, リア) em todas as telas e falas, iguais aos `SPEAKER_TAGS`. A regra é coberta por `tests/test_localization_coverage.py`.
    - Termos de bastidor ("Toast", "Vertical Slice") não aparecem para o jogador.
  - Nos protótipos e Vertical Slice, utilizar clipes curtos de reação ou vozes sintéticas japonesas gratuitas/licenciadas (ex.: **VOICEVOX** com créditos), deixando gravação/dublagem integral final apenas **após o congelamento do roteiro** na Fase 4 (regra de estúdio para não desperdiçar gravações com falas alteradas).
- **Estratégia técnica:** Zero dependências pesadas para o jogador (sem Java/JVM, Docker ou banco externo); tudo roda embutido no Python 3 do Ren'Py (interpretador próprio de SQL, mock HTTP offline, simuladores didáticos de DAG e PySpark).
- **Modelo de distribuição e licenciamento dual:**
  - **Lançamento comercial gradual:** Demo gratuita do Capítulo 0 no **itch.io**; versão paga na **Steam**, em acesso antecipado, com preço único e todos os capítulos seguintes incluídos (aprovado em 2026-12-28). O valor é decidido depois de medir o custo do episódio 1.1.
  - **Imagens feitas por IA:** o uso DEVE ser declarado nas duas lojas, e a licença de cada ferramenta DEVE ser conferida antes de publicar qualquer versão. Arte nova usa uma ferramenta só.
  - **Divulgação:** a página da versão paga abre depois do Gate 3B, com trailer de 1 minuto: uma piada, um erro e um código funcionando.
  - **Licenciamento dual:** código-fonte e motores educativos (`game/engines/`, infraestrutura) sob **Apache 2.0**, exceto as falas e textos didáticos em `game/engines/screenplay/` e `game/engines/data/glossary_ch*.py`; roteiro, narrativa, personagens originais, arte definitiva e áudio original sob **Todos os Direitos Reservados**; ativos de terceiros (fontes OFL, BGM/SFX, vozes sintéticas/licenciadas) obrigatoriamente catalogados em `CREDITS.md` conforme suas respectivas licenças.

---

### Requirement: Estratégia de Marcos Públicos (Ponte Solo: 20 min → 12–20h)

Para evitar *burnout* solo e validar o jogo antes de investir meses na produção completa, a entrega pública DEVE seguir **3 Marcos Públicos** com validação explícita entre eles:

| Marco | Conteúdo Entregue | Modelo | Critério para Avançar |
| :--- | :--- | :--- | :--- |
| **M1 — Demo Pública (Vertical Slice)** | Capítulo 0 completo (~20 min, PT-BR + EN/JA opcional pós-freeze, placeholders ou arte MVP) | Gratuito (**itch.io**) | Aprovação no playtest de validação do *Fun Risk* (sem travamentos e interesse pelo Cap. 1) |
| **M2 — Temporada 1 / Early Access** | Caps. 0 a 2 (Algoritmos e Python completo: prólogo e 18 episódios) + Hub de Escritório (NekoSlack + Tempo Livre) + primeiros *Bond Events* | Pago, em acesso antecipado (**Steam**) | Com 5 iniciantes: 4 terminam o Cap. 1, e 3 escrevem sem ajuda, uma semana depois, uma f-string e um `for` com soma; pipeline de arte/localização sustentável |
| **M3 — Versão 1.0 (Jogo Completo)** | Caps. 3 a 7, um por atualização, a começar por SQL (depois DuckDB, APIs, Workflows/DAGs e PySpark) + Mega Evento de 1 Ano + Finais Românticos e de Equipe | Versão completa (**Steam**), sem custo para quem já comprou | QA Gate completo, build limpo multi-SO e cobertura integral de créditos/licenças |

---

### Requirement: Controles Base e Acessibilidade (Desde o Conceito)

Para garantir inclusão e compatibilidade futura com Web/Android, o jogo DEVE respeitar requisitos mínimos de controles e acessibilidade desde o Capítulo 0:
- **Controles:** Capítulo 0 **100% jogável apenas com mouse ou toque** (sem exigir digitação de código); Capítulos 1+ com suporte confortável a teclado + atalhos/snippets clicáveis de apoio.
- **Acessibilidade visual e sensorial:**
  - Nunca depender apenas de cor verde/vermelha para feedback: todo resultado de teste DEVE combinar cor + ícone/rótulo explícito (`✓ PASS` / `✗ FAIL`);
  - Opção nas preferências para desativar tremores de tela (`vpunch`/`hpunch`) e toasts de afinidade (`+N ♪`);
  - Tipografia legível (`M PLUS 1p`) com alto contraste em papel creme (`#FAF6EE` / `#1A233A`) e tema escuro do Notebook (`#161B26` / `#F1F5F9`).

---

### Requirement: Escopo MoSCoW do Primeiro Marco (Vertical Slice — Capítulo 0)

Para blindar o projeto contra excesso de escopo na entrada da Fase 2/3, os elementos do primeiro marco DEVEM seguir a matriz MoSCoW:

| Feature / Elemento | Prioridade | Notas | Situação |
| :--- | :--- | :--- | :--- |
| Escolha do nome do protagonista + estado `default` (Save/Load) | **Must Have** | Base do Ren'Py | Entregue: `game/screens/name_badge.rpy` |
| Arquitetura i18n (PT-BR / EN / JA), fonte CJK+Latin e canal `voice` (`auto_voice`) prontos | **Must Have** | Evita retrabalho estrutural futuro | Entregue: `game/tl/japanese/common.rpy` |
| Cena cômica de abertura + introdução de Yara e Lia | **Must Have** | Estabelece tom e contraste cômico | Entregue: `game/chapters/ch00_prologue.rpy` |
| Explicação visual estilo *Guia Mangá*: 12 painéis, em 3 notas de 4 (1 nota antes de cada desafio) | **Must Have** | Pilar 2 | Entregue: `game/screens/manga_panel.rpy` |
| "Notebook do Estagiário" com o trio de desafios (`IF/ELSE` → laço `for` → consertar funções) + dicas em 3 níveis | **Must Have** | Pilar 1; decisão de 2026-12-23 | Entregue: `game/engines/registry.py` |
| Cartão de Missão antes de cada desafio | **Should Have** | Entregue. Dá objetivo e resultado esperado antes do 1º Testar | Entregue: `game/screens/dj_mission_card.rpy` |
| Moldura de IDE (NekoCode / PixelNeko OS) nas telas de desafio | **Should Have** | Entregue em 2026-12-25, antes do playtest, a pedido do criador | Entregue: `game/screens/dj_ide_window.rpy` |
| Menu "Desafios" (treino) no Menu Principal | **Should Have** | Entregue. Não duplica fluxo como a tela "Capítulos": treina 1 desafio sem rever a história e paga pontos com teto, coisa que Novo Jogo não faz | Entregue: `game/screens/dj_training_menu.rpy` |
| 2 desafios extras de treino | **Could Have** | Entregues; escopo congelado até o Gate 3B (`G3A-D1`) | Entregue: `game/engines/challenges/training_extras/` |
| "Caderno do Estagiário" (glossário consultável) | **Must Have** | Apoio ao iniciante zero | Entregue: `game/screens/notebook_glossary.rpy` |
| Sistema básico de afinidade com Yara e Lia | **Must Have** | Base do harém/romance | Entregue: `game/engines/progression/services/` |
| Tradução completa do Capítulo 0 em EN e JA + amostra de clipes de voz em japonês (ex.: VOICEVOX) | **Should Have** | Valida troca de idioma e game feel anime no playtest | Pendente: UI e desafios prontos nos 3 idiomas; história EN/JA e vozes vêm numa atualização depois do M1 |
| Trilha sonora/SFX temporários livres de direitos | **Should Have** | Aumenta o "game feel" no playtest | Entregue: `game/audio/sfx/` e `game/audio/bgm/` (músicas provisórias; o criador ainda vai ouvir) |
| Sprites definitivos desenhados/renderizados | **Could Have** | Pode ficar para depois do playtest com placeholders | Pendente: sprites MVP no jogo; falta `lia_blush` |
| Dublagem integral definitiva de todas as falas | **Won't Have (no Cap. 0)** | Só gravar/finalizar após congelar o roteiro (Fase 4) | Fora do marco |
| Motores de SQL/DuckDB, Mock de APIs, DAGs e PySpark | **Won't Have (no Cap. 0)** | Entram nos Arcos 2 a 6, um por mudança no OpenSpec | Fora do marco |
| Animação de feedback ao Rodar Testes no Cap. 0 (itens indo para MANTER/VENDER, SSR caindo na lixeira) | **Could Have** (depois das decisões D1–D5) | Feita em ATL, sem CDD, respeitando "Reduzir Movimento"; CDD fica para minigames visuais a partir do Arco 1 (`chapter-gameplay-loop`) | Pendente |
| Tela "Capítulos" no Menu Principal (seleção de capítulo) | **Won't Have (no Cap. 0)** / **Should Have (marco do Cap. 1)** | Com 1 só capítulo duplica "Novo Jogo"; rejogo do desafio já existe no Caderno. Ver `ui-ux-wireframes` | Fora do marco |

---

### Requirement: Registro de Riscos e Blindagens de Estúdio

O projeto DEVE obedecer às seguintes blindagens estratégicas para evitar colapso de escopo na Fase 4 (Produção):

| Risco Identificado | Severidade | Blindagem Obrigatória | Dono | Quando checar | Situação |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **#1 Risco de Diversão (*Fun Risk*): quebra de clima entre VN e desafio técnico** | Alta | Validar no playtest do **M1 (Cap. 0)** com 5 iniciantes sem contexto prévio. **Critérios de aprovação do conceito:** os 7 cortes de `openspec/changes/bootstrap-chapter-0-prototype/playtest-log.md` (fonte única, para 5 pessoas). | Criador | Playtest cego, antes do Gate 3B | Aberto: nenhum jogador real testou ainda |
| **Explosão combinatória de rotas (Harém x 7 Arcos)** | Alta | Estrutura **Tronco Comum + Bond Events + Finais no Encerramento**: todos os 7 arcos técnicos acontecem na linha principal única; afinidade desbloqueia eventos opcionais curtos (almoço/café/pós-expediente), variações de diálogo/ciúmes e o final romântico na efetivação Júnior. | Criador | Ao planejar cada arco | Controlado: Caps. 0 a 2 seguem o tronco comum |
| **Imposto dos 3 idiomas + Dublagem JP (burnout solo)** | Alta | Arquitetura i18n (`game/tl/`, `_("...")`, fonte CJK+Latin) e `config.auto_voice` prontas no Dia 1, porém **produção escalonada**: escrever e validar 100% em PT-BR primeiro usando **clipes curtos de voz JP** (10–15 reações por personagem); traduzir para EN/JA e expandir falas dubladas apenas por episódio congelado pós-playtest. | Criador | No *script freeze* de cada capítulo | Controlado: história EN/JA e vozes adiadas para depois do M1 |
| **Desequilíbrio didático (raso demais vs. prova chata)** | Alta | Dividir os Caps. 1–7 em **5 a 9 episódios curtos (15–25 min)** fechando cada capítulo com um **"Incidente de Sexta-Feira às 17h"** que integra o novo conceito aos anteriores. | Criador + `level-design` | Playtest de cada capítulo | Aberto: espera o playtest |
| **Conformidade legal de lojas (IA na Steam + termos do VOICEVOX/terceiros)** | Alta | Separar licença de código (Apache 2.0) vs. conteúdo original (Todos os Direitos Reservados); registrar todos os assets e termos comerciais em `CREDITS.md`; verificar licença comercial de cada voz VOICEVOX (ou substituir por dublagem indie licenciada antes da venda); declarar transparentemente uso de IA conforme política vigente da Steam/itch.io. | Criador | Antes de cada publicação | Aberto: conferir termos comerciais da NovelAI e do Nano Banana |
| **Efeito "Frankenstein Visual"** | Média | Manter placeholders nas Fases 2–3 e fechar **1 única pipeline de sprites + guia de paleta/estilo** antes de produzir arte definitiva na Fase 4. | Criador + `concept-artist` | Ao trocar qualquer arte | Aberto: 3 ferramentas de imagem em uso; arte nova só pelo Codex CLI |
| **Dependências pesadas / portabilidade** | Média | 100% Python puro, com interpretador próprio de SQL (zero JVM, Docker ou binários C++ obrigatórios). | Agente de código | QA Gate de cada mudança | Controlado: QA Gate |
| **SQL sem motor: o Python do Ren'Py não traz `sqlite3`** (conferido no SDK 8.6.2 de Windows em 2026-12-27) | Alta | Prova técnica antes do Cap. 3 e decisão do criador entre SQL didático em Python puro e binário por plataforma. Testar no Python do SDK: o do sistema tem `sqlite3` e esconde a falha. | Agente de código + criador | Antes de produzir o Cap. 3 | Prova feita em 2026-12-28: SQL em Python puro funciona no SDK (`plan-python-chapters/gdd-bloco3.md`). Interpretador próprio aprovado; falta a versão final, com testes e limite de passos curto |
| **Volume de produção solo: 49 episódios, 98 desafios, 163 assets, 348 imagens de guia e, desde 2026-12-28, mapa da cidade com até 35 cenas de café** | Alta | Entregar e testar um capítulo por vez; medir o custo real do episódio 1.1 antes de prometer data. O criador decidiu não cortar escopo (2026-12-28): se o custo passar, o prazo aumenta. | Criador | Fim do episódio 1.1 | Aberto: custo ainda não medido |
| **Muitos sistemas novos de uma vez no Cap. 1** (editor, blocos, roda de perguntas, NekoSlack, saves, tempo livre, mapa) | Alta | Fazer um por vez, com arte provisória, na ordem de `openspec/changes/plan-python-chapters/specs/python-chapters/spec.md`, seção 9. Cada um só entra com teste e depois do anterior funcionar no 1.1. | Agente de código + criador | A cada sistema entregue | Em curso (2026-12-28): editor, blocos, roda, NekoSlack, saves, tempo livre e mapa prontos e em uso nos episódios 1.1 a 1.6; falta a aprovação do criador |
| **Editor de Python digitado do Cap. 1: travar o jogo (laço infinito), rodar código perigoso ou assustar o iniciante** | Alta | Protótipo do runner AST com limite de passos e lista de comandos permitidos **antes** de escrever o roteiro do Cap. 1; testar a digitação com 2 iniciantes. | Agente de código + criador | Critério de entrada do Cap. 1 | Em curso (2026-12-28): executor com limite de passos e de tempo em uso em 12 desafios; falta testar a digitação com 2 iniciantes |

---

### Requirement: Critérios de Saída da Fase 1 (Gate 1 -> Fase 2)

**Status do Gate 1:** **APROVADO 10/10 (2026-12-22)** — Todas as blindagens de estúdio incorporadas; projeto liberado oficialmente para a **Fase 2 (Pré-Produção)**.

Critérios validados:
1. [x] Nome da startup (**PixelNeko Studios**) e jogo carro-chefe (**Starlight Chronicles** — RPG Gacha de fantasia) definidos;
2. [x] Público-alvo, classificação (**12+**), duração (10–20 min; arcos de 2–3 episódios), plataforma (**PC-first 100% Python puro**, portável para Web/Android), idiomas (Vozes JA; Texto PT-BR/EN/JA escalonado; código/datasets em Inglês simples) e protagonista (masculino, nome editável) confirmados;
3. [x] Elenco do Capítulo 0 (**Yara** + **Lia**), estrutura de rotas (**Tronco Comum + Bond Events + Finais no Encerramento**), gancho cômico (Open House/Entrevista) e interação do 1º desafio (blocos/regras clicáveis visuais de lógica SE/SENÃO no Filtro de Mochila) aprovados;
4. [x] Registro de Riscos e Blindagens de Estúdio validado (incluindo *Fun Risk* + critérios de playtest e conformidade legal de lojas/IA/VOICEVOX);
5. [x] Posicionamento/USP, Licenciamento Dual, 3 Marcos Públicos (`M1` Demo → `M2` Temporada 1 → `M3` v1.0) e requisitos base de controles/acessibilidade definidos.

**Situação atual (2027-01-01):** Fase 3 (Vertical Slice), Gate 3A em jogo (`openspec/changes/fix-ch00-gate-3a/gate.md`). Caps. 1 e 2 montados antes do Gate 3B, por exceção registrada em `openspec/changes/plan-python-chapters/gate.md`; falta o criador jogar.

## Log de Decisões (Fase 1)
- **2026-12-22:** Definida startup **PixelNeko Studios** e RPG Gacha **Starlight Chronicles** como fonte temática de todos os datasets do currículo.
- **2026-12-22:** Definido protagonismo masculino fixo com nome editável para garantir naturalidade de flexões em PT-BR e JA sem multiplicar variantes de texto.
- **2026-12-22:** Definido que o Capítulo 0 (Algoritmos) usa **blocos/regras clicáveis visuais** para iniciantes absolutos, reservando o editor de código Python digitado para o Capítulo 1+.
- **2026-12-22:** Padronizados identificadores técnicos (variáveis, tabelas, colunas e códigos de saída) em Inglês simples em todos os idiomas, mantendo UI/diálogos/dicas traduzidos em PT-BR, EN e JA com vozes em JA.
- **2026-12-22:** Fixada arquitetura **100% Python puro + `sqlite3`/camada compatível com DuckDB** (PC-first, sem binários C++ obrigatórios) para viabilizar builds Web/Android futuros.
- **2026-12-22:** Aprovadas as 5 blindagens de estúdio (Tronco Comum + Bond Events, localização escalonada pós-script-freeze com clipes curtos de voz JP, arcos de 2–3 episódios com "Incidente de Sexta-Feira às 17h", coesão visual de 1 pipeline de sprites antes da Fase 4 e classificação Livre/12+). **Gate 1 encerrado com 10/10.**
- **2026-12-22:** Incorporadas as **4 Camadas de Profundidade Macro (Arcos 1–6 — meta de 10–15+ horas)** no OpenSpec: Rotina de Escritório (`office-life-hub`: NekoSlack + Calendário 6 Semanas + Mapa da PixelNeko), Estação de Trabalho em 4 Abas com dados sujos reais e Medidor de Saúde do Servidor, Trama do Mega Evento de Aniversário de 1 Ano de *Starlight Chronicles*, e arcos emocionais profundos para Yara e Lia — preservando o Capítulo 0 enxuto como Prólogo / Vertical Slice.
- **2026-12-22:** Auditoria final da Fase 1 concluída e sincronizada: definidos **Licenciamento Dual** (código/motores Apache 2.0 vs. roteiro/arte/áudio original Todos os Direitos Reservados), **3 Marcos Públicos** (`M1` Demo Cap. 0 gratuita no itch.io → `M2` Temporada 1 / Early Access Arcos 0–2 → `M3` v1.0), **USP vs. concorrentes**, **#1 Fun Risk com métricas de playtest**, **conformidade legal de lojas (IA/VOICEVOX)** e **requisitos base de acessibilidade e controles**.
- **2026-12-23:** Aprovado o **trio de desafios do Notebook no Cap. 0** (`IF/ELSE` → laço `for` → consertar 1–2 funções Python reais por clique, sem digitação), com o prólogo passando para **~20 min**; orientação a objetos fica para o Arco 1. Implementação liberada pelo criador no mesmo dia (antes do Gate 3A), na mudança `add-ch00-challenge-trio`; Rank S dos desafios 2 e 3 exige ≤ 5 testes reprovados.

- **2026-12-25:** Auditoria do ciclo de vida (mudança `fix-ch00-gate-3a`). Aprovado pelo criador: **(D1) escopo do Cap. 0 congelado até o Gate 3B** — nenhuma tela, desafio ou mecânica nova, só bugs, QA e Doc-Sync; **(D2) releases antes do Gate 3B** saem como "Alpha Playtest / Protótipo Técnico" e o CI não publica no canal público do itch.io até o Gate 3B fechar; **(D3) dourado SSR oficial `#F5B82E`** sobre escuro e `#A16207` sobre papel.
- **2026-12-23:** Padronização de idioma aprovada: janelas internas do Ren'Py traduzidas antes do *script freeze* (é UI, não roteiro), nomes de item e status de teste mantidos em inglês, nomes das mentoras em katakana no JA, contador de testes traduzido e jargão de bastidor removido da UI.

- **2026-12-26:** Correções da auditoria de ciclo de vida, pedidas pelo criador: a demo M1 sai em **PT-BR primeiro**, com história EN/JA e vozes numa atualização posterior; no treino, **só os 2 extras pagam pontos** (com o trio pagando, a Yara chegaria ao Rank 3 antes do Cap. 1); falas dos desafios fora da Apache 2.0; gancho do Cap. 1 é a "outra metade" da queda. **Exceções ao congelamento `G3A-D1`:** moldura de IDE (2026-12-25) e botões de menu, aviso ao sair e teste de som (2026-12-26) e a escolha da Lia antes do desafio 3 (2026-12-27, só texto, sem pontos), a pedido do criador.
- **2026-12-27:** O jogo vai até o fim do currículo com profundidade, **mesmo que a duração aumente**: conceito não é cortado para caber em horas. A Lia passa a oferecer, de vez em quando, uma revisão de um assunto sorteado entre os já concluídos. Mapa de episódios e regras em elaboração na mudança `plan-python-chapters`.
- **2026-12-27:** Bloco 1 do GDD (história e finais) aprovado: rede externa de revenda de gemas, entrada pelo Ctrl+V da Lia aprovado pela Yara, primeira semana como teste com contrato na sexta, 5 finais. Criado o agente `light-novel-writer` para as falas.
- **2026-12-27:** Aprovado pelo criador: o prazo do Cap. 0 passa de seis para **sete semanas** (exceção ao congelamento `G3A-D1`, só uma palavra de uma fala); nomes **Íris** e **Maya**, com ficha visual antes de gerar qualquer arte delas; passado da Maya e memória da Lia como estão em `story-script/spec.md`; o jogador **escolhe o final** entre as mentoras com Rank 4 ou mais, ou o de equipe; dos 87 guias mangá, produzir primeiro só os **14 do Cap. 1**.
- **2026-12-27:** GDD bloco 2, primeira rodada, aprovada pelo criador: do Cap. 1 em diante só cenas dão afinidade; +2 fixos por mentora para duas chegarem juntas ao Rank 4; a Íris numera no máximo 1 em cada 3 falas; confirmados o print grampeado e o fone mudo do Cap. 0 (exceção ao congelamento `G3A-D1`, só texto) e a chegada de Íris e Maya nos Caps. 3 e 4.
- **2026-12-28:** GDD bloco 2 fechado: o protagonista pensa em gacha até o fim; vira estagiário ao assinar no 1.9; conceito visual de Íris e Maya aprovado com ajustes (a primeira imagem de cada uma ainda passa pelo criador); emoji liberado só no NekoSlack, com lista fechada.
- **2026-12-28:** GDD bloco 3, primeira parte: cada desafio cobra 1 conceito novo; `COUNT(DISTINCT)`, `UPDATE`/`DELETE`, transação e `with open` entram como conceitos de apoio em episódios que já existem.
- **2026-12-28:** GDD bloco 3 fechado: SQL roda em **interpretador próprio em Python puro**, no lugar de `sqlite3` (substitui essa parte da decisão de 2026-12-22); Python em 9 + 9 episódios; em Estudos, cada assunto abre quando o episódio dele termina, com links oficiais sempre abertos.
- **2026-12-28:** GDD bloco 4, primeira rodada: digitação em degraus no Cap. 1, um campo por linha, com editor livre só no Cap. 2 (substitui o editor livre desde o Cap. 1); "Montar com blocos" em todo desafio digitado, com o mesmo Rank; "Esperado" e "Saiu" lado a lado, com espaço visível; abas do Notebook só quando servem ao desafio.
- **2026-12-28:** GDD bloco 4, segunda rodada: roda de perguntas que volta e marca o que já foi feito; NekoSlack em tela própria, aberto pela cena; histórico guarda escolhas, perguntas e chat; tempo livre em menu de 2 cartões (substitui o mapa do escritório da decisão de 2026-12-22).
- **2026-12-28:** GDD bloco 4, terceira rodada: o mesmo save segue entre capítulos; save automático por episódio, guardando os 10 últimos; cartão de abertura e resumo de 3 linhas ao voltar; Bond Event por convite no tempo livre, no fim do episódio. O criador pediu também um **mapa da cidade** (casa, café com uma pessoa nova e trabalho); os detalhes ainda serão aprovados.
- **2026-12-28:** GDD bloco 4 fechado. **Mapa da cidade** toda manhã, do Cap. 1 em diante: casa (Estudos), padaria (pessoa nova, amizade sem romance) e trabalho; o boneco anda sozinho até o lugar clicado. O criador aceitou o custo de arte e texto.
- **2026-12-28:** GDD bloco 5, primeira rodada: depois do GDD vem o playtest do Cap. 0 com 5 iniciantes, pelo Launcher, com só o protótipo do editor em paralelo; **nenhuma versão alpha nova** enquanto o Cap. 1 não estiver pronto (criador); a primeira versão paga tem os **Caps. 0 a 2**, e SQL é a primeira atualização; **nenhuma data** antes de medir o episódio 1.1; **nada do escopo é cortado**: se o custo passar do previsto, o prazo aumenta. A pessoa do café é a **Dalva**.
- **2026-12-28:** GDD bloco 5 e **GDD inteiro fechados**: demo no itch.io e versão paga na Steam, com preço único; uso de IA declarado e licenças conferidas antes de publicar; classificação **12+** (substitui "Livre / 12+"); página e trailer depois do Gate 3B; meta da versão paga medida em aprendizado.
- **Critérios de entrada do Capítulo 1:** Gate 3B fechado; decisão escrita sobre cada fricção do playtest; protótipo do editor de Python digitado aprovado (ver riscos); beat sheet do Cap. 1 com 1 conceito novo por desafio.

#### Scenario: Aprovação do Gate 1 para iniciar a Pré-Produção Técnica
- **GIVEN** que todos os 3 critérios de saída da Fase 1 estão preenchidos e sincronizados no OpenSpec
- **WHEN** o criador aprova o conceito fechado
- **THEN** o projeto DEVE avançar oficialmente para a **Fase 2 (Pré-Produção: GDD detalhado do Cap. 0 + instalação do Ren'Py + protótipo técnico)**
