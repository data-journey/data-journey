# Especificação: Roteiro detalhado (bíblia da história)

## Propósito
Guardar a história inteira do jogo, do Cap. 1 aos finais, em nível de cena. Cada capítulo tem o seu arquivo (`ch01.md` a `ch07.md`, mais `endings.md`), já com a lista de assets e os prompts. O estilo comum e as fichas das personagens ficam em `assets.md`; o diálogo completo e a revisão dele, em `dialogue/`. Este arquivo tem o que vale para todos.

**Situação (2026-12-27):** versão 1, para o criador ajustar. Aprovados: causa dos bots, entrada pelo Ctrl+V, semana de teste, 5 finais, 7 semanas (o Cap. 0 já diz "sete"), os nomes Íris e Maya, o passado da Maya, a memória da Lia, a escolha do final, a chegada de Íris e Maya nos Caps. 3 e 4 e os 2 fatos do Cap. 0 (print guardado e fone mudo).

**Nível:** cenas, viradas, escolhas e falas-chave. O diálogo completo é escrito no `.rpy` antes de produzir cada capítulo.

## Requisitos

### Requirement: Regras comuns do roteiro
Todo episódio DEVE respeitar esta bíblia. Mudança de fato comum é feita aqui primeiro e depois nos capítulos.

#### Scenario: Episódio novo sem contradição
- **GIVEN** que um episódio cita um fato, piada ou segredo desta bíblia
- **WHEN** o episódio é escrito ou revisado
- **THEN** ele DEVE respeitar quem sabe o quê naquele momento e o estado da piada naquele capítulo

### Requirement: Muito diálogo, com o jogador perguntando e respondendo
Pedido do criador em 2026-12-27. As metas de quantidade abaixo são proposta, até ele aprovar a amostra `dialogue/ch01-ep1.md`. Todo episódio DEVE ter:
- **Diálogo:** 120 a 160 caixas de texto para quem faz as perguntas, e pelo menos 90 para quem pula todas, fora os desafios. Caixas curtas, de 1 a 3 linhas: mais conversa, não falas mais longas.
- **RESPONDER:** 5 a 7 escolhas de fala, com 3 opções de personalidades diferentes. Cada opção rende de 2 a 4 caixas próprias.
- **PERGUNTAR:** pelo menos 2 rodas de perguntas, com 3 a 5 perguntas cada. O jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. Algumas respostas abrem uma pergunta nova.
- Em cada roda, pelo menos 1 pergunta sobre a matéria e 1 sobre a pessoa.
- Pergunta nunca paga pontos nem tira nada. Pista obrigatória nunca fica só dentro de uma pergunta opcional.
- Em cena de tensão (3.6, 5.4, 7.6, 7.7), a roda pode sair e o silêncio vale como resposta.

As "Escolhas" dos arquivos `chNN.md` são o mínimo já planejado; o diálogo completo acrescenta as outras. Ele fica em `dialogue/chNN-epN.md`, um arquivo por episódio, antes de virar `.rpy`.

#### Scenario: Jogador curioso e jogador apressado
- **GIVEN** que uma roda de perguntas está aberta
- **WHEN** um jogador faz todas as perguntas e outro sai sem fazer nenhuma
- **THEN** os dois DEVEM entender a história e o desafio seguinte
- **AND** os dois DEVEM ter a mesma afinidade

---

## 1. A verdade
Uma rede de fora, apelidada pelos jogadores de **"a Feirinha"**, revende gemas. Ela cria contas em massa de madrugada, pega o bônus de boas-vindas, junta as gemas em 12 contas e abandona o resto. As contas que somem derrubam a retenção.

A porta é o **serviço de boas-vindas**, que não tem limite. O código dele saiu do mesmo Ctrl+V que a Lia usou no script do relatório, com o mesmo comentário: `# depois eu arrumo` (suposição: ao lado de `limit = None`). Ela colou às pressas, com pizza fria e prazo, meses antes do Cap. 0. A Yara aprovou sem ler até o fim, na noite em que segurou um pico sozinha. Esse pico foi meses antes; o da "semana passada", citado no Cap. 0, é outro. Não há vilão dentro do time. Os bots já existiam antes do botão "Limpar Mochila".

## 2. Quem sabe o quê
| Fato | Protagonista | Lia | Yara | Íris | Maya |
| :-- | :--- | :--- | :--- | :--- | :--- |
| Há gente a menos | 1.9 | 1.9 | desconfia desde o Cap. 0 | 2.3 | 4.1 |
| São bots | 2.9 | 2.9 | 2.9 | 2.9 | 4.1 |
| É revenda em 12 contas | 3.8 | 3.8 | 3.8 | 3.8 | 4.1 |
| O número dos investidores está inflado | 4.3 | 4.3 | 4.3 | 4.3 | 4.3 |
| O passado da Yara | 4.4 | já sabia um pedaço | — | — | percebe em 4.4 |
| O Ctrl+V está na porta | 5.4 | 5.4 (reconhece na hora) | 5.4 | 5.5 | 5.5 |
| Quem aprovou foi a Yara | 6.5 | 6.5 | **lembra em 5.5 e cala até 6.5** | acha em 6.4 e avisa só a Yara | 6.5 |

**A Lia e o serviço (aprovado em 2026-12-27):** ela sabe que fez o serviço de boas-vindas e o elogia. Esqueceu que colou o mesmo trecho nele. Desconfia em 5.2, cala, e confirma em 5.4. Em 6.5 fica brava com a Yara pela semana de silêncio e ajuda mesmo assim.

**O Zeca e o emprego:** o ZecaPudim não sabe onde o protagonista trabalha em 1.5 e descobre em 2.2.

**Suposições usadas para escrever (recomendadas, o criador ainda pode mudar):**
- **Maya (aprovado em 2026-12-27):** já era da empresa e trabalhava remoto. Fez o relatório antigo com o número inflado e pôs a dúvida em uma nota de rodapé.
- **Final (aprovado em 2026-12-27):** o jogador escolhe entre todas as mentoras com Rank 4 ou mais, ou o final de equipe.
- **Ilha do Cap. 2:** é Tuvalu, e o texto inocenta o país.
- **Flerte:** cerca de 1 opção leve por episódio, com desvio cômico e sem pontos extras. Nenhuma nas cenas de tensão.

## 3. Elenco
Yara, Lia e o protagonista seguem os Voice Cards de `narrative-and-characters`. **O protagonista pensa em gacha do começo ao fim:** banner, pity, raid, guilda, tier list e patch são como ele entende o trabalho. Em cena de tensão, no máximo 1 vez e sem piada.

**Íris (DBA)** — SQL e DuckDB
- **Voz:** frases completas. Numera ("Primeiro. Segundo.") no máximo 1 em cada 3 falas, para o "Terceiro" do final pesar. Educada até a ameaça. Trata tabela como gente e gente como tabela.
- **Humor:** pânico contido por coisas mínimas; calma absoluta em catástrofe.
- **Armadura:** quando gosta de algo, cataloga. Guarda recibo, rascunho, guardanapo.
- **Medo:** mudou muito de cidade; acha que quem não deixa registro é esquecido. Nunca apaga nada.
- **Metáforas:** arquivo, etiqueta, mudança de casa, caixa. **Nunca diz:** "tanto faz", "depois a gente vê".

**Maya (Analytics)** — análise e automação
- **Voz:** calma, lenta, em perguntas. Descreve a pessoa na frente dela com precisão constrangedora.
- **Humor:** diz coisas enormes no tom de quem comenta o tempo.
- **Armadura:** quando perguntam o que ela quer, responde com um dado.
- **Medo:** escolher errado. Por isso nunca escolhe.
- **Metáforas:** clima, maré, mapa. **Nunca diz:** "eu quero" (até o Cap. 7).

**Secundários, só por texto ou voz de fundo, sem sprite**
- **Bento, o CEO:** otimismo sem freio, um emoji por frase no `#geral` (lista fechada em `ui-ux-wireframes/spec.md`).
- **Dora, a PM:** pedidos vagos com prazo exato ("algo mais *uau*, até as 14h12").
- **ZecaPudim, amigo de guilda:** joga com o protagonista há três anos. A guilda vem de outro jogo e entrou junta no beta de Starlight, pouco antes do lançamento. Eles nunca se viram nem se ouviram.

**Dalva, a dona do balcão da padaria (aprovada em 2026-12-28):** tem retrato, só no café da manhã. Amizade, sem romance nem pontos. Não sabe nada da investigação. Ficha e arco: [dalva.md](dalva.md).

**O prédio:** é dividido com outras empresas. No térreo fica só a portaria. A PixelNeko ocupa três andares. **1º:** lobby e copa, dos dois lados do mesmo balcão, com uma cafeteira só, e o depósito de brindes; por isso se pega o elevador no lobby para ir embora. **2º:** sala de dados, sala de servidores, sala de reunião e corredor de vidro. **3º:** arquivo da Íris. Em cima, o terraço. A festa dos finais ocupa a sala de reunião e o corredor de vidro. **O fone da Yara** tem cabo destacável, quase sempre solto.

## 4. Calendário
Cada capítulo é uma semana. O Open House foi num domingo.
| Episódios no capítulo | Distribuição |
| :-- | :--- |
| 9 (Caps. 1 e 2) | seg 2, ter 2, qua 2, qui 2, sex 1 |
| 8 (Cap. 3) | seg 2, ter 2, qua 2, qui 1, sex 1 |
| 5 (Caps. 4 e 5) | 1 por dia |
| 6 (Cap. 6) | 1 por dia, sex 2 |
| 7 (Cap. 7) | 1 por dia até qui; sex à tarde, 7.5; sex à noite, 7.6 e 7.7 |

A semana seguinte ao evento não tem incidente: Bond Events de segunda a quinta e efetivação na sexta.

**Números comuns (não mudar em um capítulo só)**
| Número | O que é | Onde |
| :-- | :--- | :-- |
| 50 mil → 40 mil | ativos **em uma semana**: prometidos e reais | 1.9 |
| 200 mil | total no telão e no slide, sem ninguém refazer até 4.3 | Cap. 0 a 4.3 |
| 148 mil + 52 mil | pessoas + contas falsas, dentro dos 200 mil | 4.3 em diante |
| 12 | contas da Feirinha; em observação desde 3.8, fechadas nos finais | 3.8 a finais |
| 38.214 | contas suspeitas que acordam juntas: 37.806 falsas (dentro dos 52 mil) e 408 liberadas | Cap. 7 |
| 5 giros → 10 | presente de aquecimento (suposição), pago duas vezes; ninguém devolve, e os 5 a mais adiantam o presente da noite do evento | 6.1 a 7.7 |

## 5. Fios e piadas: estado por capítulo
| Fio | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Cafeteira proibida | 3 metros | 2 metros, supervisionado | pode segurar a xícara | aperta um botão | desligada, sem graça nenhuma | quebra sozinha; ele é o 1º suspeito | ganha acesso (final) |
| Ar a 16 graus | a Yara abre o chamado | chamado "em análise" | a Íris arquiva o chamado | a Maya entende o chamado | — | alguém conserta; a Yara cora com 22 | — |
| Print grampeado | ele procura | — | — | vê na gaveta | — | — | final da Yara |
| Fone mudo | a Lia diz que não toca nada | — | testa: mudo mesmo. Por quê? | descobre por quê | — | ela tira o fone | final da Yara |
| Dez giros | zoação | — | — | Bento sugere de novo | — | acontece de verdade | ele diz não |
| Ctrl+V | "Que Ctrl+V?" | abre o script | — | — | é a porta | a aprovação | código sem nada colado |
| Linha do telão | desce, porque o número é real | lisa | treme | cai de vez | para | sobe falso, com os giros | sobe |
| Ranking de silêncios | novo 2º lugar | — | o da culpa fica fora | o da sala de reunião | o da copa: novo 1º | — | o de meia-noite |

Uma piada aparece no máximo 1 vez por capítulo e sempre muda.

## 6. Escolhas lembradas
Mudam falas, nunca o caminho. As do Cap. 0 (`ch00_*`) continuam valendo.
| Variável | Ep. | Opções | Volta em |
| :-- | :-- | :--- | :--- |
| `ch01_bad_news` | 1.3 | conta ao CEO na lata / com piada / em particular | 1.9, 4.5 |
| `ch01_dalva_rule` | café, quarta | mente que ela está na lista / diz que não / foge da resposta | café de quinta, 1.9 e café do Cap. 4 |
| `ch01_function_name` | 1.8 | 3 nomes para a primeira função | 1.9, 2.1, 7.7 |
| `ch02_method` | 2.2 | jeito da Yara / da Lia / meio a meio | 2.8, 6.1 |
| `ch02_credit` | 2.9 | como ele dá o crédito à Lia | 5.4, 5.5 |
| `ch03_case_name` | 3.1 | nome que ele dá ao caso | 3.4 |
| `ch03_file_name` | 3.5 | nome do arquivo da lista errada | 3.6, Bond Íris 4 |
| `ch03_apology` | 3.7 | o que diz ao ZecaPudim | 7.5 |
| `ch04_truth` | 4.5 | ele conta / abre espaço para a Yara | 6.5, finais |
| `ch05_copa` | 5.5 | senta em silêncio / leva café / mostra o código | 6.6, final da Lia |
| `ch06_signature` | 6.6 | assina primeiro / por último / ao lado da Yara | 7.6, finais |
| `ch07_server_name` | 7.1 | nome da sexta máquina | 7.3 |
| `ch07_eve` | 7.4 | com quem passa a véspera | 7.5, 7.7, final |
| `ch07_file_name` | 7.4 | nome do arquivo da véspera | 7.7 |

## 7. Afinidade
Do Cap. 1 em diante, pontos vêm só de cenas; o Rank do desafio muda a fala e o selo (aprovado em 2026-12-27). Máximo por capítulo: Yara e Lia +3; Íris +5 a partir do Cap. 3; Maya +6 a partir do Cap. 4. Fora do teto, cada mentora dá **+2 fixos** uma vez, para todo jogador: Lia em 2.9, Íris em 3.8, Yara em 4.4 e Maya em 5.4. Assim, duas mentoras quaisquer podem chegar juntas ao Rank 4. Máximos no jogo: Yara 29, Lia 27, Íris 27, Maya 26. Toda escolha com pontos paga o mesmo total em cada opção. **Bond Events:** Yara e Lia nos Caps. 1, 2, 4, 6 e 7; Íris 3, 4, 5, 6 e 7; Maya 4, 5, 6, 7 e 7. Ficam na fila e nunca se perdem. O Rank dá o direito e o capítulo dá a janela. A cena começa por um convite no tempo livre e acontece no fim do episódio (`office-life-hub/spec.md`). Cada mentora segue a ordem de 1 a 5, e cena vista tarde precisa de uma fala que reconheça o que já passou. Os de Rank 5 acontecem na semana seguinte ao evento.

## 8. Conceitos por episódio
| Cap. | Desafios por episódio (A · B) |
| :-- | :--- |
| 1 | 1.1 variável e texto · f-string; 1.2 métodos de texto · ler o erro; 1.3 tipos e `int()` · comparação e booleano; 1.4 `if/elif` · `and/or/not`; 1.5 lista e índice · fatia; 1.6 `for` com soma · `append` com filtro; 1.7 dicionário · lista de dicionários; 1.8 função e `return` · escopo; 1.9 escrever um teste · fechamento |
| 2 | 2.1 `try/except` · `.get`; 2.2 ordenar · `lambda`; 2.3 *comprehension* · `set`; 2.4 contar por grupo · cruzar por id; 2.5 módulo e `import` · datas; 2.6 CSV · JSON; 2.7 classe · método; 2.8 herança · `super()`; 2.9 `raise` · incidente |
| 3 | 3.1 `SELECT` · `WHERE`; 3.2 `LIKE` · `ORDER BY`; 3.3 `NULL` · `COUNT` e o vazio; 3.4 `GROUP BY` · `HAVING`; 3.5 `INNER JOIN` · `LEFT JOIN`; 3.6 `JOIN` que multiplica linhas · `CASE`; 3.7 datas · subconsulta; 3.8 chave única · incidente |
| 4 | 4.1 arquivo como tabela · coluna x linha; 4.2 CTE · `ROW_NUMBER`; 4.3 `LAG` · soma acumulada; 4.4 `QUALIFY` · retenção por período; 4.5 ler o plano · incidente |
| 5 | 5.1 `GET` e status · parâmetros; 5.2 JSON aninhado · token (401); 5.3 4xx x 5xx · `while`; 5.4 paginação · 429 com espera; 5.5 código único do pedido · incidente |
| 6 | 6.1 dependência · ciclo e ordem; 6.2 agenda · nova tentativa; 6.3 idempotência · carga incremental; 6.4 Bronze · Silver; 6.5 Gold · teste de qualidade; 6.6 log e alerta · incidente |
| 7 | 7.1 `select` · `withColumn`; 7.2 preguiçoso x ação · `groupBy`; 7.3 partição · *skew*; 7.4 *shuffle* · `join`; 7.5 *broadcast* · cache; 7.6 ler `explain` · Mega Evento 1; 7.7 escrita particionada · Mega Evento 2 |

**Um conceito cobrado por desafio (aprovado em 2026-12-28).** O que mais aparecer no código já vem escrito e é explicado, sem valer erro nem Rank.

**Conceitos de apoio:** aparecem numa roda de perguntas ou no código pronto, entram no Caderno e ganham 1 treino opcional. Não ganham painel próprio do Guia Mangá.

| Conceito de apoio | Onde aparece | Treino |
| :-- | :-- | :-- |
| `None` | 2.1 B, na explicação | depois do teste com jogadores (decidido em 2027-01-01) |
| `with open` | 2.6, pergunta à Yara e código pronto | depois do teste com jogadores (decidido em 2027-01-01) |
| `LIMIT` · `IN` | 3.1 A · 3.2 A, código pronto | fim do Cap. 3 |
| `SUM`, `AVG`, `MIN`, `MAX` | 3.3 B e 3.4 A, código pronto | fim do Cap. 3 |
| `COUNT(DISTINCT)` | 3.4, pergunta à Íris | fim do Cap. 3 |
| `UPDATE` e `DELETE` com `WHERE` | 3.7, pergunta à Íris | fim do Cap. 3 |
| Transação (`BEGIN`, `COMMIT`, `ROLLBACK`) | 3.8, pergunta à Íris | fim do Cap. 3 |
| `CREATE TABLE` e `INSERT` | 3.8 A, código pronto | fim do Cap. 3 |
| `POST` | 5.5 A, código pronto | fim do Cap. 5 |

O jogador pode pular a roda de perguntas. Por isso nenhum desafio depende dela: o Caderno libera o conceito no fim do episódio.

## 9. Formato de cada episódio
Título · dia, hora e local · o que ele quer · **Abertura** · **Cenas** · **Desafio A e B** (o problema da história que cada um resolve) · **Escolhas** (2 a 3 principais; o diálogo completo chega a 5 a 7, mais as rodas de perguntas) · **NekoSlack** · **Tempo livre** (2 lugares) · **Falas-chave** · **Lembranças** · **Revisão da Lia** (onde cabe, ou "não cabe") · **Gancho**.
