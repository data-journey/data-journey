# Especificação: Motores Técnicos Interativos no Ren'Py

## Propósito

Especificar como cada tecnologia da trilha de Engenharia de Dados será executada ou simulada com fidelidade didática dentro do **Ren'Py (Python 3)**, garantindo execução 100% offline e zero configuração externa para o jogador final.

---

## Requisitos

### Requirement: Esquema Canônico dos 5 Datasets de *Starlight Chronicles*

Todos os 7 arcos do jogo DEVEM reutilizar o mesmo universo coerente de **5 entidades canônicas da PixelNeko Studios**, com nomes de tabelas, colunas e códigos de ação sempre em **Inglês simples** (independente do idioma da UI PT-BR/EN/JA):

| Entidade / Tabela | Colunas Canônicas | Arcos em que Aparece |
| :--- | :--- | :--- |
| **`items`** | `item_id`, `item_name`, `rarity` (`"C"`, `"R"`, `"SR"`, `"SSR"`), `sell_gold` | Arco 0 (Filtro de Mochila), Arco 1 (Python), Arco 2 (SQL), Arco 3 (DuckDB) |
| **`players`** | `player_id`, `nickname`, `level`, `country`, `gems_balance`, `created_at` | Arco 1 (Python), Arco 2 (SQL), Arco 3 (DuckDB), Arco 5 (Workflows), Arco 6 (Spark) |
| **`banners`** | `banner_id`, `banner_name`, `featured_ssr`, `start_date`, `end_date` | Arco 2 (SQL `JOIN`), Arco 3 (DuckDB analítico), Arco 6 (Spark) |
| **`summons`** | `summon_id`, `player_id`, `banner_id`, `item_id`, `pity_count`, `summoned_at` | Arco 2 (SQL), Arco 3 (DuckDB OLAP / Window Functions), Arco 5 (Medallion), Arco 6 (Spark particionado) |
| **`server_events`** | `event_id`, `player_id`, `event_type`, `payload_json`, `status_code`, `created_at` | Arco 4 (Consumo de APIs REST/JSON), Arco 5 (Pipelines Bronze->Silver->Gold & DAGs), Arco 6 (Spark) |

- **Linhas de `items` em uso:** a mochila do Cap. 0 (`CH00_BACKPACK_ITEMS`: 101, 102, 201, 301, 401) e a mochila do evento (`CH00_EVENT_BACKPACK_ITEMS`: as mesmas + `302 Starlit Hairpin`, SR, 700), usada pelos extras de treino. Linha nova entra na mesma tabela, nunca num dataset paralelo.

#### Scenario: Continuidade de dados entre o Capítulo 0 e módulos futuros
- **GIVEN** que o jogador classificou os itens da tabela `items` (`rarity` -> `"LOCK_SSR"`, `"KEEP"`, `"SELL"`) no Capítulo 0
- **WHEN** avança para os arcos de Python, SQL e DuckDB
- **THEN** as mesmas colunas (`item_name`, `rarity`, `sell_gold`) DEVEM permanecer consistentes, permitindo que o jogador reconheça imediatamente o domínio da PixelNeko Studios

---

### Requirement: Contrato Padrão de Definição de Desafios Multi-Idioma (`ChallengeSpec` / `ChallengeResult`)

Todo motor em `game/engines/` DEVE obedecer a um contrato único de entrada e saída em Python puro, desacoplando a interface Ren'Py da tecnologia específica do desafio:

- **Definição do Desafio (`ChallengeDefinition`):**
  - `challenge_id`: identificador único estável (ex.: `"ch00_backpack_filter"`)
  - `arc`: índice do arco (`0..6`)
  - `mentor_id`: mentora principal que reage ao desafio (ex.: `"yara"`, `"lia"`)
  - `mode`: tipo de interface (`"logic_blocks"`, `"python_code"`, `"sql_query"`, `"api_client"`, `"dag_builder"`, `"pyspark_sim"`)
  - `title`, `prompt`, `hints` (`1`, `2`, `3`): dicionários indexados por idioma (`"pt_br"`, `"en"`, `"ja"`)
  - `dataset_refs`: lista de datasets canônicos carregados para o desafio
- **Resultado da Avaliação (`ChallengeResult`):**
  - `passed` (`bool`): indica se todos os critérios foram atendidos
  - `rows_preview` (`list[dict]`): prévia estruturada item-a-item / linha-a-linha com status individual (`"PASS"` / `"FAIL"`)
  - `error_code` (`str | None`): código semântico de erro (ex.: `"SSR_SOLD"`, `"ELSE_BEFORE_IF"`, `"WRONG_ACTION"`, `"SYNTAX_ERROR"`)
  - `mentor_id` (`str`) e `mentor_expression` (`str`): quem reage e com qual sprite (ex.: `"yara"`, `"shock"`)
  - `feedback_message` (`dict[str, str]` ou string já resolvida no idioma ativo): fala cômica e diagnóstica
  - `mastery_rank` (`"S" | "A" | "B" | None`): calculado automaticamente a partir de `max_hint_tier` quando `passed == True`

#### Scenario: Troca de idioma durante a avaliação de um desafio
- **GIVEN** que o jogador alterna o idioma da interface de `pt_br` para `en` ou `ja`
- **WHEN** o motor avalia uma submissão no Notebook do Estagiário
- **THEN** a lógica de validação sobre os identificadores em inglês (`rarity`, `"LOCK_SSR"`, `"KEEP"`, `"SELL"`) DEVE permanecer idêntica
- **AND** o feedback da mentora e as dicas DEVEM ser retornados no idioma ativo selecionado

### Requirement: Peças Compartilhadas da Micro-Engine (Reaproveitar, Nunca Recriar)

Todo desafio novo DEVE ser montado sobre as peças abaixo (regras de uso na skill `challenge-engine`). Se faltar algo que 2 desafios usem, a peça compartilhada é estendida com teste, nunca copiada:

- **`ChallengeSessionBase`** (`game/engines/core/session_base.py`): fluxo Testar → Entregar, edição pendente (`_mark_dirty`), dicas em 3 níveis, `reset_draft` preservando `max_hint_tier` e payload de conclusão (chaves `PAYLOAD_*` de `contracts.py`). Cada Session implementa só `current_submission`, `_restore_starter_draft` e `_is_draft_valid`, além das suas ações de edição. O card da mentora é a peça composta `MentorPanel` (`session.mentor_panel`: fala, tom, tremida via `shake_error_codes`, motivo do Entregar travado) e a tabela é `ResultTable` (`session.results`: linhas, contador, animação). A fala antes do 1º teste vem de `ChallengeDefinition.pretest_mentor` + `pretest_message`.
- **Modo → tela** (`game/engines/registry.py`, só composição): `CHALLENGE_SCREEN_BY_MODE` (`logic_blocks` → `laptop_challenge`, `loop_blocks` → `laptop_loop_challenge`, `code_fix` → `laptop_debug_challenge`) e `screen_for_challenge(challenge_id)`, usados por `dj_run_challenge`, replays do Caderno/cartão final e HUD.
- **Session vinda de um save:** `resume_or_create_session` chama `rebind_engine`, que troca a cópia do motor gravada no save pela da versão atual (textos e respostas novos). Dicas e tentativas ficam; só um rascunho com opção que não existe mais (`_is_draft_valid`) volta ao inicial.
- **`ChallengeCompletionService`** (`progression/services/completion.py`): junta Maestria e divisão de pontos num `CompletionOutcome`; `record_challenge_completion` só aplica no save.
- **`ExitRoute`** (`core/exit_route.py`): para onde levam "sair" e Esc (replay, treino, história) e quando perguntar antes.
- **`ChallengeDefinition.awards_affinity`**: `False` faz o desafio registrar Maestria sem dar afinidade (equilíbrio de afinidade por capítulo).
- **`combine_mastery_ranks(ranks)`** (`MasteryService`): Rank de um capítulo com vários desafios = o pior Rank (B < A < S).
- **`complete_replay_challenge(session)`** (`game/screens/dj_screen_bridge.rpy`): replay anti-farm de qualquer tela de desafio.
- **Rank S contra força bruta:** `ChallengeDefinition.max_failed_tests_for_s` (ex.: 5 nos desafios 2 e 3 do Cap. 0); com 0 dicas e mais testes reprovados que o limite, `compute_mastery_rank` devolve A. `None` = sem limite. A Session aplica o limite no Testar, e `record_challenge_completion` no registro.
- **Organização em pastas (2026-12-23):** `core/` (contratos, `BaseChallengeEngine`, `ChallengeSessionBase`, `Walkthrough`, mentoras), `data/` (datasets, glossário), `progression/services/` (`mastery.py` Rank S/A/B e teto, `rewards.py` divisão entre mentoras, `bond.py` vínculo 0–5 e Bond Events, `training.py`) + `progression/roles.py` (catálogo de cargos; o antigo `ProgressionService` único foi dividido), `challenges/shared/` (`item_code`, `code_display`), `challenges/<desafio>/` com `rules` → `content` → `variant` → `engine` → `session` (dependência só nesse sentido) e `challenges/training_extras/`. **Roteiro (`screenplay/`):** todas as falas dos desafios ficam em `chapter_00.py` (extras em `training.py`); do Cap. 1 em diante, 1 pasta por capítulo com 1 arquivo por episódio (`chapter_01/ep1.py` … `ep9.py`, decisão de 2026-12-29), como `ChallengeLines` na ordem da tela; `say(mentora, ...)` gera a tag de quem fala nos 3 idiomas e `walkthrough(step(...))` numera o passo a passo; `content.py` só pluga os textos. Valores fixos dos motores e Sessions são atributos (`definition`, `items` em tupla, `expected_total`, `file_label`), `LoopVariant.error_slot` é `cached_property`, e o ciclo testar/editar é o `Enum` `RunState` (`session.run_state`, derivado de `last_result` + `_dirty`). O passo a passo saiu da `ChallengeSessionBase` para a classe `Walkthrough` (composta em `session.walkthrough`). `tools/repo_rules.py` varre as subpastas e exige um teste por módulo.
- **Revisão Python sênior (2026-12-23):** o motor monta o resultado com `_failure(error_code, rows, language)` e `_success(rows, max_hint_tier, language)` a partir dos atributos `feedback_messages`, `error_mentors` e `pass_mentors` (`PASS_MENTORS_YARA/LIA` em `mentors.py`); `pending_rows()` dá a tabela antes do 1º teste. Linhas de resultado são dataclasses congelados filhos de `ResultRow` (`FilterRow`, `LoopRow`, `CaseRow`), assim como as linhas de código e opções da tela; as opções do desafio de correção são tokens semânticos (nunca índices). Rótulos curtos das telas ficam em `screenplay/ui_labels.py`. `MangaDeckSession` mudou para `engines/manga_guide/deck_session.py`. Invariantes em `tests/test_review_invariants.py`: toda opção errada tem código de erro, rótulos nos 3 idiomas e caminho de módulo fixo para cada classe que vai ao save. **Saves da v0.1.0-alpha feitos com uma tela de desafio ou do Guia Mangá aberta são incompatíveis com a 0.1.1-alpha** (declarado na nota de release); saves feitos fora dessas telas continuam funcionando.
- **Variantes de conteúdo:** `FilterVariant` (filtro `IF/ELIF/ELSE`) e `LoopVariant` (laço com acumulador) separam o conteúdo (definição, itens, rascunho, resposta, erros, falas, mentora do acerto) da lógica do motor. Desafio novo do mesmo tipo = 1 variante nova em arquivo próprio, sem copiar motor nem tela (ex.: `training_extras/event_filter.py`, `training_extras/sr_stock.py`).
- **Passo a passo da Lia:** `ChallengeDefinition.walkthrough` = passos `(focus_id ou None, texto pt_br/en/ja)`; a classe `Walkthrough` (em `session.walkthrough`) libera depois da Dica 3 + 1 teste reprovado e expõe abrir/avançar/voltar/fechar e o foco do passo atual; `dj_mentor_card` mostra os botões. Não altera Maestria.
- **Sequência de capítulo:** `sequence_index` / `sequence_total` em `ChallengeDefinition` → `session.sequence_position` → chip "DESAFIO n DE m" no cabeçalho.
- **`item_code.py`**: tokens de condição sobre `item["rarity"]`, posições no laço (antes/dentro/depois), códigos de erro e mentoras/expressões comuns, `matches` e `items_by_ids`. Desafios que simulam código sobre `items` usam estes tokens (simulação por tabela de despacho, nunca `exec`/`eval`).
- **`code_display.py`**: `escape_renpy_text`, `highlight_code_line` (palavra-chave, função, número e texto, nas cores de `CodeColors`) e `inline_code_markup` (trechos entre crases em fonte mono). Todo código/fala com `[`/`{` passa por eles antes de chegar a um `text`.
- **Telas compartilhadas** (`game/screens/`): `dj_challenge_header` (barra de título + ferramentas + Restaurar com confirmação), `dj_project_panel` (arquivos do capítulo, de `list_project_files`; fora da história, só o arquivo aberto), `dj_mentor_card` (mentora + motivo do bloqueio + "Entregar ✓") e `dj_challenge_helpers.rpy` (cores/molduras/transforms por status). As duas ficam dentro de `dj_ide_window`, a janela que toda tela de desafio usa via `use`; a tela só passa as colunas do terminal.
- **`core/code_editor.py`** (`CodeEditorSession`, `EditorLine`, `LineOption`): contrato do desafio editado por linha. A Session informa `code_lines()`, `line_options()` e `_apply_option()`; seletor, cursor e contagem de edições são da base. O código exibido é Python válido (há teste).

---

### Requirement: Interface Unificada do "Notebook do Estagiário" (Abas que Entram Quando Servem)

Todos os desafios práticos DEVEM ser apresentados dentro de uma interface padronizada em Ren'Py Screen Language simulando o ambiente de trabalho do protagonista:
- **Capítulo 0 (Prólogo):** versão simplificada (Esquerda: Blocos Clicáveis | Direita: 5 itens em tempo real + Mentora reativa) para onboarding sem sobrecarga.
- **Caps. 1 a 7 (aprovado em 2026-12-28):** cada aba DEVE existir só quando serve ao desafio. Os Caps. 1 e 2 têm **Editor** e **Dados**; o **Monitor** entra no Cap. 3. O pedido fica no Cartão de Missão, que pode ser reaberto durante o desafio:
  1. **Cartão de Missão (não é aba):** o pedido de negócio (muitas vezes incompleto ou ambíguo, exigindo interpretação do estagiário);
  2. **Aba Dados:** inspeção real de amostras de tabelas, schemas, payloads JSON, `NULL`s, registros duplicados e mensagens de erro;
  3. **Aba Editor (Python, SQL, API, DAG ou PySpark):** área principal de resolução prática;
  4. **Aba Monitor (Cap. 3 em diante):** exibe custo estimado de leitura, linhas escaneadas, *shuffle* (no Spark) e **Medidor de Saúde do Servidor da PixelNeko**.

#### Scenario: Abertura e retorno do ambiente de desafio
- **GIVEN** que uma cena de diálogo chama um desafio técnico
- **WHEN** a tela do "Notebook do Estagiário" é aberta
- **THEN** o jogador DEVE conseguir inspecionar os dados, editar sua solução, executar quantas vezes precisar e visualizar logs/erros reais
- **AND** ao passar em todos os critérios de validação, o jogo DEVE retornar automaticamente para a label de continuação da história

---

### Requirement: Dados Sujos Reais e Medidor de Saúde do Servidor (Performance como Gameplay)

A partir do Arco 1, os desafios NÃO DEVEM usar apenas datasets "perfeitos de livro didático". Os motores DEVEM simular problemas autênticos de Engenharia de Dados com consequências visuais divertidas:
- **Sujeira Real por Arco:**
  - *Python (Arco 1):* strings com espaços/maiúsculas misturadas, campos faltando, números salvos como texto, formatos de data quebrados;
  - *SQL / DuckDB (Arcos 2–3):* registros duplicados, `NULL`s afetando médias/joins, chaves órfãs, contas de bots inflando métricas;
  - *APIs (Arco 4):* tokens expirados (`401`), endpoints inexistentes (`404`), limite de taxa (`429 Too Many Requests` exigindo backoff/retry), paginação com cursor e JSON profundamente aninhado;
  - *Workflows (Arco 5):* tarefas que falham no meio da execução exigindo **idempotência** (rodar duas vezes sem duplicar linhas) e separação Bronze -> Silver -> Gold;
  - *Spark (Arco 6):* partições desbalanceadas (*data skew*), *shuffles* pesados em `groupBy`/`join` e uso de broadcast join.
- **Medidor de Saúde do Servidor:** em desafios de SQL, DuckDB e Spark, soluções ineficientes (ex.: `SELECT *` sem filtro em milhões de linhas simuladas ou *shuffle* excessivo) DEVEM fazer o medidor de servidor esquentar/ficar vermelho em tempo real, disparando reações cômicas de Yara/DBA e estimulando otimização para atingir Rank S!

#### Scenario: Query ineficiente esquentando o servidor da PixelNeko
- **GIVEN** que o jogador está em um desafio de SQL/DuckDB sobre a tabela `summons`
- **WHEN** executa uma query com `SELECT *` sem filtro ou `JOIN` cartesiano acidental
- **THEN** o Monitor de Servidor DEVE exibir alerta de sobrecarga (`CPU 98% — SERVIDOR FRITANDO!`)
- **AND** a DBA ou Yara DEVEM reagir em pânico cômico explicando por que a query pesou e como otimizar

---

### Requirement: Motor de Algoritmos (Blocos Visuais no Arco 0) e Python Seguro (Arco 1+)

O jogo DEVE oferecer uma curva suave entre o nível zero absoluto e a programação real, mantendo **100% dos motores em Python puro** e usando **identificadores técnicos em Inglês simples** (enquanto enunciados, dicas e feedback são localizados em PT-BR, EN e JA):
- **Arco 0 (Algoritmos / Capítulo 0):** montador visual de regras clicáveis (`IF / ELSE` sobre campos como `rarity` -> `"LOCK_SSR"`, `"KEEP"`, `"SELL"`), permitindo que iniciantes absolutos validem lógica passo a passo antes de digitar código.
- **Arco 1+ (Python):** utilizar o interpretador Python 3 embutido no Ren'Py para executar código digitado pelo jogador contra casos de teste ocultos e visíveis, utilizando validação via AST e ambiente restrito para impedir operações destrutivas no sistema de arquivos do jogador.

**Executor do código digitado (`engines/python_runner/`, 2026-12-28):** o código roda no Python embutido, depois de passar por uma lista do que é permitido (`syntax_rules.py`).
- Sem `import`, disco, rede ou nome interno do Python (`__x__`). Fora da lista, o código nem começa a rodar.
- Laços e funções contam passos, e um relógio de 1 s é a segunda trava. Valor grande demais também para o código: tudo o que entra numa chamada ou f-string é medido antes. Passos demais e tempo demais têm frases diferentes, para não acusar de infinito um código só lento.
- `run_code` nunca levanta erro por culpa do jogador: devolve o que foi impresso, as variáveis simples e o erro com a linha. A frase do erro fica em `screenplay/python_errors.py`, nos 3 idiomas.
- Comando de capítulo novo entra na lista junto com o teste dele.

**Editor de dois modos (`engines/core/typed_engine.py` e `typed_editor.py`, 2026-12-28):** base dos desafios 1.1 a 1.6, com um pedaço editável por linha; do 1.4 ao 1.6 o pedaço é a linha inteira, e o recuo já vem pronto (`PieceSlot`).
- "Digitar" usa um campo por linha; "Montar com blocos" reaproveita o seletor de versões. Cada modo guarda o seu rascunho, e os dois passam pelos mesmos testes e pagam o mesmo Rank.
- Trocar para um modo com código diferente pede novo teste.
- O que foi digitado mora na Session, então entra no save.
- Linhas prontas e só de leitura podem abrir o arquivo (`given_lines`), ficar entre as linhas do jogador (`PieceSlot.lines_above`, como o `for` do 1.6) ou fechar o arquivo (`closing_lines`).
- **Recuo pelo jogador (decisão S1, 2026-12-29):** uma linha com `PieceSlot.max_indent` maior que 0 começa sem recuo; `TypedEditorSession.indent_line` move de 0 até o limite, em níveis de 4 espaços (`INDENT`), e pede teste novo só quando muda. O recuo vale para os 2 modos (digitar e blocos) e entra no código enviado. Na tela, Tab recua a linha ativa (numa linha sem recuo, segue indo para o próximo campo), Shift+Tab desfaz, e os botões `→`/`←` fazem o mesmo; cada nível aparece como uma guia `│`. Primeiro uso: desafio 1.7 B (`player_stack/`).
- **Enter ao digitar:** Enter DEVE confirmar a linha (na última, testar), mesmo com o mouse parado sobre um botão.
- Quando o mesmo arquivo roda uma vez por caso, o motor herda `FixedCasesEngine` (`engines/core/fixed_cases.py`): cada caso troca só as linhas prontas do alto e diz o texto exato esperado. Os casos DEVEM reprovar uma resposta escrita direto.
- O terminal mostra uma frase simples no idioma do jogador. No 1.2 B, que ensina a ler o erro, um `NameError` aparece como o Python escreve, em inglês (`traceback_lines`), e o editor NÃO DEVE marcar a linha.

**`try/except` no executor de Python (2.1, 2027-01-01):** o código do jogador pode usar `try`, `except` e `else`; `finally` é recusado.
- Os freios de tempo, passos e memória NÃO DEVEM ser capturados pelo código do jogador: um `except:` sozinho segura só `Exception`.
- Os nomes de erro liberados são os de `CATCHABLE_ERRORS` (`engines/python_runner/operations.py`).
- Um caso de teste PODE exigir que o arquivo pare com um erro certo: `reward_expected_error` (`engines/core/fixed_cases.py`), usado no 1.9 A e no 2.1 A.

**`lambda` no executor de Python (2.2, 2027-01-01):** cada chamada de uma `lambda` DEVE contar um passo, como a de uma função, para nenhum código travar o jogo.

**Comprehension e `set` no executor de Python (2.3, 2027-01-01):** cada volta de uma *comprehension* DEVE contar um passo, e a lista, o conjunto ou o dicionário pronto DEVE passar pela medida de tamanho. A ordem de um `set` muda a cada execução: desafio que mostra um `set` DEVE ordenar antes de imprimir.

**`import` e datas no executor de Python (2.5, 2027-01-01):** o código do jogador só importa os arquivos do próprio desafio (`FileCase.files`) e `datetime`; outro módulo ou `import *` DEVE ser recusado antes de rodar. O arquivo importado roda com os mesmos freios de passos e de tamanho. De uma data, só se leem `year`, `month`, `day`, `hour` e `minute`.

**Arquivos de dados no executor de Python (2.6, 2027-01-01):** `open` DEVE achar só os arquivos de dados do próprio desafio, em memória e só para leitura; qualquer outro nome é recusado. De `csv` e `json`, existem só `reader` e `loads`, sem opções extras.

**Classes e `raise` no executor de Python (2.7 a 2.9, 2027-01-01):** `class` DEVE aceitar só métodos no corpo e, no máximo, uma classe mãe, que DEVE ser uma classe criada na mesma execução (nunca `int`, `dict` ou `Exception`: uma filha delas enganaria os freios e congelaria o jogo). `__init__` só existe como método da classe ou em `super().__init__(...)`. Um atributo só pode ser escrito em `self` e só pode ser lido quando o próprio código o cria, e nunca com um nome que já exista nos valores do Python (`format`, `gi_frame`). `raise` mostra o tipo do erro e o recado do jogador, medido e guardado na hora do `raise`. Regras em `python_runner/class_rules.py`.

**Digitação em degraus no Cap. 1 (aprovado em 2026-12-28):**
- **1.1 a 1.3:** o jogador completa um pedaço da linha. **1.4 a 1.6:** escreve linhas inteiras, com o recuo pronto. **1.7 a 1.9:** escreve o corpo curto de uma função e recua por tecla ou botão.
- No Cap. 1, cada linha digitada DEVE ser um campo próprio. O Cap. 2 segue a mesma regra; o editor livre de várias linhas fica para depois do teste com jogadores (decidido em 2027-01-01).

**Montar com blocos (aprovado em 2026-12-28):** todo desafio digitado DEVE ter esse botão desde o começo.
- Os blocos montam o mesmo código, que passa pelo mesmo teste e pode dar Rank S.
- Entre as peças certas DEVE haver peças erradas.
- Trocar de modo DEVE guardar o rascunho dos dois.

**Resultado do teste (aprovado em 2026-12-28):** "Esperado" e "Saiu" aparecem lado a lado.
- Na linha que falhou, cada espaço do texto aparece como `·`. O `·` NÃO DEVE aparecer no editor.
- Tabela longa DEVE rolar, mostrar as falhas no topo e dizer quantas linhas há.

#### Scenario: Espaço sobrando no resultado
- **GIVEN** que o teste espera `luna` e o código do jogador devolve `luna` com dois espaços no fim
- **WHEN** o resultado aparece
- **THEN** a coluna "Saiu" DEVE mostrar `luna··`

#### Scenario: Troca para blocos no meio da digitação
- **GIVEN** que o jogador digitou metade da solução
- **WHEN** ele abre "Montar com blocos" e depois volta a digitar
- **THEN** o texto digitado DEVE estar como ele deixou
- **AND** concluir por qualquer um dos modos DEVE seguir a mesma regra de Rank

#### Scenario: Execução de desafio visual de regras no Arco 0
- **GIVEN** que o jogador monta suas regras clicáveis no Filtro de Mochila / Raridade no Capítulo 0
- **WHEN** clica em "Testar Regras"
- **THEN** o motor DEVE rodar as regras sobre o conjunto de itens de teste de *Starlight Chronicles* e exibir item por item qual ação (`"LOCK_SSR"`, `"KEEP"`, `"SELL"`) foi aplicada e se algum item SSR correu risco de venda acidental

#### Scenario: Execução de desafio Python do jogador no Arco 1+
- **GIVEN** que o jogador escreve uma função Python no editor in-game
- **WHEN** clica em "Executar / Testar"
- **THEN** o motor DEVE validar a sintaxe e bloquear chamadas perigosas (ex.: `os.system`, acesso arbitrário a disco/rede)
- **AND** DEVE rodar os testes unitários do desafio e exibir quais testes passaram ou falharam com mensagens amigáveis no idioma ativo

---

### Requirement: Motor de Banco de Dados (Interpretador Próprio de SQL em Python Puro)

O jogo DEVE oferecer execução real de queries SQL sobre datasets fictícios da **PixelNeko Studios** sem exigir binários C++ nativos (garantindo funcionamento liso no PC e portabilidade futura para Web/Android):
- O motor DEVE ser um interpretador próprio, só com a biblioteca padrão. `sqlite3` NÃO DEVE ser usado no jogo: o Python do Ren'Py não o traz. Nos testes, ele pode servir para conferir resultados.
- O motor DEVE aceitar só o SQL ensinado no currículo e responder ao resto com uma mensagem curta no idioma do jogador.
- Toda consulta DEVE ter limite de passos, para nenhuma congelar a tela.
- Para os módulos de **DuckDB (Arco 3)**, o mesmo motor DEVE permitir praticar leitura direta de arquivos simulados (ex.: `FROM 'summons.csv'` / `'events.parquet'`), CTEs, Window Functions, `QUALIFY` e consultas analíticas ensinadas no currículo com a mesma sintaxe didática do DuckDB.

#### Scenario: Validação de query SQL contra o banco da empresa
- **GIVEN** que o desafio carrega tabelas fictícias (ex.: `vendas`, `clientes`, `produtos`) em memória
- **WHEN** o jogador executa uma query SQL
- **THEN** o motor DEVE renderizar a tabela resultante na tela do jogo
- **AND** DEVE comparar o resultado (e opcionalmente boas práticas como ausência de `SELECT *` quando exigido) contra a expectativa do desafio

#### Scenario: Consulta grande demais
- **GIVEN** que o jogador escreve um `JOIN` que cruza todas as linhas com todas
- **WHEN** a consulta passa do limite de passos
- **THEN** o motor DEVE parar e pedir que ele confira o `JOIN`, sem fechar o desafio

---

### Requirement: Servidor Mock de APIs Offline

Para o módulo de consumo de APIs, o jogo DEVE implementar um simulador HTTP/REST em Python puro (em memória), permitindo que o jogador pratique chamadas no estilo `requests.get(...)` sem depender de internet ou APIs externas instáveis.

#### Scenario: Simulação de cenários reais de API
- **GIVEN** que o jogador faz chamadas para endpoints fictícios da empresa parceira no desafio
- **WHEN** o código do jogador envia requisições com ou sem token, filtros ou cursor de paginação
- **THEN** o mock DEVE retornar objetos de resposta fiéis (status `200`, `401`, `404`, `429`, `500`, headers e payloads JSON aninhados)
- **AND** DEVE validar se o jogador tratou erros, paginação e extração de campos corretamente

---

### Requirement: Simulador Didático de Workflows (DAGs) e PySpark em Python Puro

Como empacotar Apache Airflow ou Apache Spark + JVM não é viável em uma Visual Novel distribuível, o jogo DEVE fornecer simuladores didáticos em Python puro focados no modelo mental real dessas ferramentas:
- **Workflows (DAGs):** permitir conectar tarefas com dependências, detectar ciclos, simular falhas, retentativas e idempotência, mostrando o status visual de cada nó da DAG.
- **PySpark:** oferecer uma API compatível com o subconjunto didático de PySpark (`spark.read`, `.filter()`, `.select()`, `.withColumn()`, `.groupBy().agg()`, `.join()`, `.show()`, `.collect()`) e renderizar visualmente o plano de execução (*lazy evaluation*), partições e eventos de *shuffle* entre "workers".

#### Scenario: Visualização de Lazy Evaluation e Shuffle no simulador PySpark
- **GIVEN** que o jogador encadeia transformações (`filter`, `groupBy`) em um DataFrame simulado
- **WHEN** ainda não chamou uma ação (`show` ou `collect`)
- **THEN** o simulador DEVE mostrar visualmente que apenas o plano lógico (DAG) foi montado sem processar os dados
- **AND** ao executar a ação, o simulador DEVE destacar visualmente o momento em que ocorre *shuffle* entre partições
