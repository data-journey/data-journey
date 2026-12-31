# Gaps do plano e do GDD (auditoria de 2026-12-27)

**Situação:** RASCUNHO, menos a história: Q1, Q4 e o número de finais (Q5) foram aprovados em 2026-12-27. Fontes: 4 agentes (GDD, narrativa, telas, currículo), só leitura. "Conferido" = o agente principal repetiu a checagem.

## 1. Estado do GDD
- **Completo (6):** conceito e pilares, USP, core loop de um desafio, técnica, localização, riscos. Métricas de playtest completas só para a demo.
- **Parcial (14):** público, loop de capítulo, mecânicas, afinidade, currículo, história e finais, personagens, cenários, level design, UI/UX, acessibilidade, arte, áudio, lançamento.
- **Falta (4):** saves entre capítulos, cronograma, marketing, MDA do jogo completo.

## 2. Gaps por prioridade

### A. Decidir antes do roteiro do Cap. 1
| # | Gap | Proposta |
| :-- | :--- | :--- |
| A1 | O mistério não tem causa, culpado nem virada; os bots não explicam a queda | Seção 3 |
| A2 | **(Resolvido em 2026-12-27)** O calendário não fecha: Python teria 18 episódios em 5 dias, e há 7 capítulos para 6 semanas | **1 capítulo = 1 semana**; trocar "seis" por "sete" em `game/chapters/ch00_prologue.rpy:212` (exceção ao congelamento). Open House no fim de semana, sem mudar outra fala |
| A3 | Conceitos espremidos: vários desafios ensinam 2 coisas | Trilha da seção 4 |
| A4 | Cargo: "Candidato" vem depois do 1º dia de estágio | Semana 1 é um teste; o contrato de estágio sai na sexta |
| A5 | O protagonista não tem conflito próprio | De fã que quer impressionar a responsável por quem joga; medo de ser só um turista |
| A6 | A afinidade enche no Cap. 4, e a 4ª mentora não alcança o final romântico | Seção 5 |
| A7 | A história do Ctrl+V é opcional, mas a trama precisa dela | O fato aparece no tronco; o medo da Lia, no Bond Event |

### B. Resolver antes da produção
| # | Gap | Proposta |
| :-- | :--- | :--- |
| B1 | **O Python do Ren'Py não tem `sqlite3`** (conferido no Windows; não há arquivo dele nas pastas de Linux e Mac). Os specs de SQL e DuckDB dependem dele | Prova técnica: SQL didático em Python puro primeiro; binário por plataforma só em último caso |
| B2 | O campo de texto do Ren'Py não é um editor: colar perde quebras de linha, `Enter` confirma e `Tab` pula diálogo (conferido no SDK); sem desfazer | Uma linha por vez no começo; editor próprio de várias linhas mais tarde |
| B3 | Rodar código do jogador: `except:` engole o limite de tempo, conta enorme trava, `format` alcança atributos internos | Contador inserido no código, travas de tamanho, bloqueio de `__`, versões próprias de `json`, `csv` e `datetime` |
| B4 | Quem não consegue digitar fica sem saída | "Montar com blocos" em todo desafio, com o mesmo Rank |
| B5 | O jogo mede dica e erro por desafio, não domínio por conceito | Estado por conceito: Visto → Praticado → Lembrado → Dominado |
| B6 | Progresso dividido entre o save e o perfil do jogador | Estudo vale para todos os saves; história e afinidade, por save |
| B7 | Só `items` existe em código (conferido) | Criar `players` limpo e sujo, com data até os segundos |
| B8 | As listas de Desafios e do Caderno não rolam | Rolagem e agrupamento por capítulo |
| B9 | Nada diz como o save do Cap. 0 entra no Cap. 1, nem "onde eu parei" | Nome no save, resumo ao continuar, save no fim do episódio |
| B10 | Muitas interrupções seguidas no começo do episódio | No máximo 1 antes do primeiro desafio |
| B11 | Custo desconhecido: até 4 painéis por conceito passa de 300 no jogo todo | 1–2 painéis para conceito pequeno; medir o episódio 1.1 antes de prometer data |

### C. Pode esperar
Preço e modelo de venda, página e trailer, meta numérica da Temporada 1, classificação única (Livre ou 12+), limpeza de trechos velhos dos specs.

## 3. Mistério proposto
Uma rede de fora que revende gemas cria contas em massa, pega o bônus de boas-vindas e some. Muita conta nova que nunca volta derruba a retenção: é a outra metade da queda. A porta aberta é nossa: o Ctrl+V da Lia, aprovado às pressas pela Yara. Não há vilão dentro do time.

| Cap. | O que se descobre |
| :-- | :--- |
| 0 | O botão explica só metade da queda |
| 1 Python | Com os dados limpos, há menos gente do que se pensava |
| 2 Python avançado | Contas do mesmo segundo pegam o bônus e somem |
| 3 SQL | As gemas vão parar em poucas contas: é revenda |
| 4 DuckDB | **Virada:** o número prometido aos investidores está inflado |
| 5 APIs | **Virada:** a porta é o nosso bônus sem limite, o Ctrl+V |
| 6 Workflows | **Fundo do poço:** reprocessar paga em dobro; a Yara quer assumir a culpa sozinha |
| 7 Spark | **Clímax:** ataque na noite do evento; o time segura junto; finais |

## 4. Trilha proposta de Python: 9 + 9 episódios, 34 conceitos

| Ep. | Cap. 1: até funções | Ep. | Cap. 2: do script ao pipeline |
| :-- | :--- | :-- | :--- |
| 1.1 | variável e texto · f-string | 2.1 | `try/except` · campo faltando (`None`, `.get`) |
| 1.2 | métodos de texto · ler o erro (traceback) | 2.2 | ordenar · `lambda` |
| 1.3 | tipos e `int()` · comparação e booleano | 2.3 | *comprehension* · `set` |
| 1.4 | `if/elif` digitado · `and`/`or`/`not` | 2.4 | contar por grupo · cruzar por id |
| 1.5 | lista e índice · fatia | 2.5 | módulo e `import` · datas |
| 1.6 | `for` com soma · `append` com filtro | 2.6 | CSV · JSON |
| 1.7 | dicionário · lista de dicionários | 2.7 | classe · método |
| 1.8 | função e `return` · escopo | 2.8 | herança · `super()` |
| 1.9 | escrever um teste · **fechamento** | 2.9 | `raise` · **incidente das 17h** |

Resto do jogo: SQL 8, DuckDB 5, APIs 5, Workflows 6, Spark 7. **Total com o prólogo: 50 episódios, cerca de 93 conceitos e 17 h só de história e desafios.**

## 5. Relacionamento
- **Afinidade por capítulo (máximo):** Yara e Lia +3; DBA +5 a partir do Cap. 3; Analytics +6 a partir do Cap. 4. Assim as quatro chegam ao Rank 5 só no fim. Pontos vêm das cenas, não de cada desafio.
- **Final:** entre as mentoras com Rank 4 ou mais, o jogador escolhe.
- **Bond Events:** Yara e Lia nos Caps. 1, 2, 4, 6 e 7; ficam na fila e nunca se perdem.
- **Estreias:** a DBA manda mensagens no Cap. 2 e chega no 3; a Analytics chega no 4, não no 6.
- **Vida fora da mesa:** 1 cena curta por capítulo e um amigo de guilda que, no Cap. 3, é bloqueado por engano como bot.
- **Memória:** até 2 escolhas novas lembradas por capítulo; 3 delas chegam ao final.

## 6. Revisão da Lia, corrigida
- Com a regra atual, cada conceito voltaria só **0,3 vez** no jogo inteiro.
- Cada revisão passa a ter 3 perguntas de **3 assuntos**: o sorteado e 2 atrasados.
- Todo desafio novo obriga a usar 2 conceitos antigos. Com a revisão, cada conceito volta cerca de 3 vezes.
- 4 perguntas por conceito, com dados que mudam, em vez de 6 fixas.
- A piada evolui: na 10ª vez, o jogador pergunta e é a **Lia** quem erra.
- Cada episódio marca onde a revisão cabe; em cena forte, ela espera.
- Do Cap. 3 em diante, a DBA faz revisões de SQL; a Yara solta uma pergunta de passagem.

## 7. Perguntas ao criador
| # | Pergunta | Recomendação ou decisão |
| :-- | :--- | :--- |
| Q1 | O mistério da seção 3 (causa e porta de entrada) | **Aprovado em 2026-12-27** |
| Q2 | 50 episódios, com Python em 9 + 9 | Sim |
| Q3 | 1 capítulo por semana, trocando "seis" por "sete" semanas no Cap. 0 | Sim |
| Q4 | A primeira semana é um teste, com contrato na sexta | **Aprovado em 2026-12-27** |
| Q5 | Quatro finais românticos e 1 de equipe | **Aprovado em 2026-12-27** |
| Q5b | DBA e Analytics chegando antes (Caps. 3 e 4) | Sim |
| Q6 | "Montar com blocos" pode dar Rank S | **Aprovado em 2026-12-28** |
