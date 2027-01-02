# 3.7 · O quarto da fila (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch03.md`, episódio 3.7.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** só a escolha de quem lê o rascunho paga: +2 para a escolhida. `ch03_apology` não paga e volta no 7.5.
**Quando:** quinta, das 10h às 16h; tempo livre e gancho no fim da tarde.

---

## Cena 1 · Nove parágrafos

**Cenário:** `pixelneko_rooftop`

- narrator "Quinta, dez da manhã. Terraço. Tem vento, quatro cadeiras e uma planta de plástico que já caiu duas vezes."
- narrator "A reunião é aqui porque a Íris disse que pedido de desculpa precisa de ar."
- narrator "Trouxe uma folha. Nove parágrafos. Levei a noite. O primeiro começa com 'Oi' e já tem uma rasura."
- mc "Eu mando hoje. Agora. Ele é o primeiro."
- yara (neutral) "Mandar o quê?"
- mc "Isto."
- yara "Quanto tempo ele ficou fora?"
- mc "Umas... cinco horas."
- yara "O que ele perdeu?"
- narrator "A folha tem nove parágrafos. Nenhum responde."
- iris (neutral) "E os outros trinta?"
- narrator "Dobro a folha. Ela não quer dobrar."
- lia (neutral) "A gente ajuda. Eu trouxe biscoito. É de desculpa também, vem dois no pacote."

### PERGUNTAR · Íris (saída: "Abrir a conta das horas")

- **"Como eu conto as horas entre duas datas?"**
  - iris (explaining) "Pela porta. A hora em que ela fechou e a hora em que abriu. O banco faz a subtração."
  - mc "Em horas ou em minutos? Fim de evento limitado eu conto em minuto."
  - iris (neutral) "Você escolhe. Em minutos dói mais. Em horas a pessoa entende."
- **"O que é uma consulta dentro da outra?"** (abre `one_then_other`)
  - iris (explaining) "Um bilhete dentro do envelope. O banco lê o bilhete primeiro e usa a resposta para ler a carta."
  - mc "Então a pergunta maior fica esperando a menor."
- **"Não dá pra fazer uma e depois a outra?"** (`one_then_other`, só depois de aberta)
  - iris (neutral) "Dá. Mas alguém leva o número na mão de uma para a outra, e mão cansa."
  - mc "Em missão em sequência eu sempre esqueço o item no baú."
- **"Você guarda desculpa dos outros?"**
  - iris (neutral) "Tenho uma pasta."
  - mc "É grande?"
  - narrator "Ela mostra com dois dedos. Quase se encostam."
  - iris (blush) "A primeira é um recibo de elevador. Quarta-feira, quinze horas. Letra sua."
- **"Como a sequência volta pra dentro da tabela?"**
  - iris (explaining) "`UPDATE` troca o valor. `DELETE` apaga a linha. Os dois só poupam alguém se houver um `WHERE`."
  - mc "E se eu esquecer o `WHERE`?"
  - iris (panic) "Troca de todos. Por isso eu faço um `SELECT` com o mesmo `WHERE` antes. Vejo quem vai ser atingido e só depois troco."
- **"E se o Zeca fosse o primeiro da fila?"**
  - iris (neutral) "Ordenado por qual coluna?"
  - mc "Por... ser meu amigo."
  - iris "Posso criar essa coluna. Você vai ter de preencher a dos outros trinta."
  - narrator "O vento derruba a planta de plástico. Levanto a planta. A coluna eu deixo no chão."

- yara (explaining) "Hora em que caiu. Hora em que voltou. Começa por aí."

**→ Guia Mangá: `sql_dates`**

**→ Desafio A · datas** *(horas de bloqueio de cada conta; a coluna que diz se o chefe das 13h caiu no intervalo já vem pronta)*

- narrator "Trinta e uma linhas. Cada uma com um número do lado, e o número é tempo de alguém."
- tela `ZecaPudim   12:40   17:50   5h   guild boss: missed`
- mc "Cinco horas. Ele perdeu o chefe das 13h."
- narrator "Duzentos e quatorze dias. Ontem, a contagem dele voltou pro zero. Quem zerou fui eu, comendo um sanduíche."
- mc "Dá pra devolver?"
- iris (explaining) "Dá. Para as trinta e uma. A mesma regra para todas."
- narrator "Ela vira o notebook pra eu ver. Primeiro roda um `SELECT`. Lê os nomes, com a régua. Só então escreve `UPDATE`."
- narrator "Chega no `WHERE` e para. Olha pra mim. Espera eu ler também."
- mc "São eles."
- iris (happy) "São eles."
- tela `streak: 0 -> 214`
- narrator "Um número volta pro lugar. Não devolve a tarde de ninguém. Mas volta."

## Cena 2 · A fila

- mc "Agora eu posso escrever pra ele."
- yara (neutral) "Trinta e uma pessoas. Uma por vez, com o seu nome. Quem vem primeiro?"
- narrator "Eu sei a resposta que eu quero. Ela não cabe numa regra."
- mc "...Quem ficou mais tempo fora."
- lia (explaining) "Mais tempo que o quê? Tem que ter uma marca!"
- mc "Mais que a média. Quem passou da média vem na frente, do maior pro menor."
- yara (smug) "Escreveu antes de olhar o nome."
- mc "Você me ensinou com um post-it."

**→ Guia Mangá: `subquery`**

**→ Desafio B · subconsulta** *(quem ficou fora mais que a média recebe contato primeiro)*

- tela `1 · 2 · 3 · 4: ZecaPudim`
- narrator "Três contas caíram um pouco antes da dele. A regra não sabe que a gente joga junto há três anos."
- mc "Ele é o quarto da fila. Eu que fiz a fila."
- lia (sad) "Você pode pular. A gente não conta."
- narrator "Ela fala sério. A Yara não diz nada. A Íris também não."
- mc "Não."
- narrator "Escrevo pra primeira pessoa. Não conheço. Conto o que houve, quanto tempo foi e o que voltou."
- narrator "Ela responde com um parágrafo sobre a filha e a primeira raid. Leio duas vezes. Respondo cada pergunta."
- narrator "A segunda me xinga. É justo. Eu agradeço, e ela me xinga de novo, mais curto."
- narrator "A terceira demora."
- tela `ok`
- narrator "Só isso. Duas letras. É a que mais pesa."

### RESPONDER

1. **"Obrigado por responder."**
   - narrator "Aparece que ela leu. Mais nada."
   - narrator "A Lia lê o 'ok' em voz alta, de três jeitos. Nenhum é bom."
2. **"Se precisar de algo, fala comigo."**
   - tela `com quem?`
   - mc "Eu assinei como 'equipe'."
   - narrator "Mando o meu nome. Volta outro 'ok'. Esse vem com o meu nome do lado."
3. **"Não mandar mais nada."** *(ação, não vira mensagem)*
   - yara (neutral) "Isso. Não cutuca."
   - mc "E se ela ainda estiver brava?"
   - yara "Ela tem direito. Não precisa te avisar."

## Cena 3 · SOLTA

- narrator "Quarto. Desdobro a folha. Nove parágrafos. Agora ela parece maior."
- mc "Alguém lê antes? Eu não confio mais em mim sozinho com um botão de enviar."
- narrator "Três mãos se levantam."

### RESPONDER

1. **"Yara."**
   - *Yara +2*
   - narrator "Ela lê em pé. Risca uma palavra só: 'infelizmente'. Devolve rápido demais."
   - yara (neutral) "O quarto parágrafo está bom. Não mexe no quarto."
   - narrator "Ela vai até o parapeito conferir se a cidade continua lá."
2. **"Lia."**
   - *Lia +2*
   - narrator "Ela lê com o dedo na linha. No terceiro parágrafo, para. Funga."
   - lia (sad) "É o vento! Tá ventando dentro do meu olho!"
   - mc "Tá ruim?"
   - lia (neutral) "Não. É que você escreveu 'eu gostei do número'. Ninguém conta essa parte."
3. **"Íris."**
   - *Íris +2*
   - narrator "Ela lê com a régua. Chega ao fim. Volta ao começo e lê a rasura."
   - iris (neutral) "Posso ficar com a versão 1?"
   - mc "Ela tá horrível."
   - iris (blush) "Eu sei. Eu li."
- narrator "Passo tudo pro celular. Foi aí que começou."
- yara (neutral) "Está comprido. Deixa eu ver."
- narrator "Ela corta. Corta. Corta. Sobra uma linha."
- tela `Erramos. Voltou. Desculpa.`
- yara "A vírgula do meio era pior."
- mc "Não tem vírgula."
- yara (smug) "Agora não."
- lia (panic) "Isso é um telegrama! Texto sem gatinho parece demissão! Me dá!"
- narrator "Um gatinho chorando entra na mensagem. Depois outro, pra fazer companhia."
- iris (neutral) "Faltam os anexos. De A até E são os registros. Anexo F: uma foto sua, triste. É opcional."
- mc "Você tem uma foto minha triste?"
- iris (blush) "É opcional."
- yara (neutral) "Corta o segundo 'desculpa'. Ele ouviu o primeiro."
- lia (excited) "Tira a mão do gatinho!"
- iris (panic) "O anexo C está de cabeça para baixo!"
- narrator "Seis mãos em cima de um celular. Alguém encosta num botão vermelho. O vento entra. Tem um grito."
- tela `áudio · 0:11 · enviado`
- narrator "Ninguém respira. Aperto o play. Dez segundos de vento. Um segundo de Yara."
- tela `"SOLTA"`
- lia (neutral) "...Foi pro Zeca?"
- narrator "Olho o nome em cima da conversa."
- mc "Foi pra minha mãe."

**NekoSlack:** `mother`

- mother (chat) "quem são essas moças?"

### RESPONDER

1. **"São do trabalho, mãe."**
   - mother (chat) "qual delas gritou solta"
   - narrator "As três olham pra nuvens diferentes."
   - mother (chat) "gostei dela"
2. **"É só o vento, mãe."**
   - mother (chat) "vento não fala solta filho"
   - lia (grin) "Sua mãe é ótima!"
   - mother (chat) "voces almoçaram"
   - iris (neutral) "Responda, por favor. Foi uma pergunta direta."
3. **"Fiz uma besteira no trabalho."**
   - mother (chat) "grande?"
   - mc (chat) "Trinta e uma pessoas."
   - mother (chat) "entao conserta e depois me liga"
   - narrator "Um minuto depois chega outra: 'e almoça'."
- narrator "A Lia ri primeiro. Depois eu. É a primeira vez desde ontem ao meio-dia. Dói um pouco do lado."
- narrator "O celular ainda está com elas. Três polegares em volta da tela."

### RESPONDER

1. **"Essa eu preciso escrever sozinho."**
   - lia (neutral) "Sem gatinho mesmo? ...Tá. Tá bom."
   - narrator "Ela solta por último, um dedo de cada vez."
2. **"Obrigado. As três. Agora, devolve."**
   - yara (neutral) "Uma vírgula, no máximo."
   - iris (neutral) "Os anexos ficam à disposição até as dezoito horas."
3. **"Estender a mão e esperar."** *(ação, não vira mensagem)*
   - narrator "O celular chega morno. Passou por seis mãos."
   - yara (neutral) "Começa pelo seu nome. Depois você resolve o resto."

*Se `ch00_first_impression` for `CH00_IMPRESSION_BOLD`:*

- mc "No primeiro dia eu pedi pra ser testado. Não era isso."
- yara (neutral) "Nunca é."

## Cena 4 · Quem escreve

**Cenário:** `pixelneko_stairwell`

- narrator "Desço um lance. Sento. Tem um sanduíche embrulhado no degrau. Ontem eu deixei ele aqui."
- narrator "Ponho a folha do lado, virada pra baixo. Escrevo sem olhar pra ela."

**NekoSlack:** `zeca`

- mc (chat) "Zeca. Preciso te contar por que você foi bloqueado."

### RESPONDER

1. **"Fui eu. Meu código, meu nome."**
   - *guarda `ch03_apology` = `CH03_APOLOGY_NAME`*
   - mc (chat) "Eu juntei duas tabelas sem conferir. Você e mais trinta entraram na lista. Eu assinei sem ler."
   - zeca (chat) "vc podia ter dito que foi o sistema"
   - mc (chat) "Podia."
2. **"O que quebrou, o que voltou e o que muda."**
   - *guarda `ch03_apology` = `CH03_APOLOGY_FACTS`*
   - mc (chat) "Uma consulta minha contou seus presentes noventa vezes. A conta e a sequência voltaram. O bloqueio automático tá suspenso."
   - zeca (chat) "tá, mas isso falou o funcionário. e vc?"
   - mc (chat) "Eu não li os nomes. O seu tava lá."
3. **"O que você perdeu? Eu quero ouvir antes."**
   - *guarda `ch03_apology` = `CH03_APOLOGY_LISTEN`*
   - zeca (chat) "o chefe das 13h. eu botava despertador, cara"
   - narrator "O meu também toca às 13h. Não digo isso. Hoje não é dia de ter coisa em comum."
   - mc (chat) "Fui eu. Eu assinei a lista sem ler os nomes."
- mc (chat) "Desculpa, Zeca."
- narrator "Vejo a mensagem ser lida. Não chega nada. Subo."

**Cenário:** `pixelneko_rooftop`

- narrator "Ponho o celular na quarta cadeira, com a tela pra cima."
- narrator "Nós quatro olhamos pra ele como quem espera o servidor voltar da manutenção."
- tela `digitando...`
- lia (neutral) "Ele tá escrevendo! Isso é bom! ...Isso é bom?"
- narrator "Some."
- iris (panic) "Ele retirou uma declaração."
- yara (neutral) "Pensou melhor. Deixa."
- narrator "Aparece. Some. A planta de plástico está mais calma do que a gente."
- lia (sad) "Quando eu apago muito é porque a primeira era a verdadeira."
- narrator "Ninguém responde. A Íris alinha o celular com a beirada da cadeira."
- narrator "Aparece de novo. Some pela terceira vez. Aí chega."
- zeca (chat) "eu te defendi no grupo, cara."
- mc "...Eu vi."
- yara (neutral) "Não responde rápido."
- narrator "Não respondo rápido."
- narrator "As três se levantam juntas. De repente, todo mundo tem uma cadeira pra arrumar do outro lado do terraço."

### PERGUNTAR · ZecaPudim, por mensagem (saída: "Deixar ele em paz")

- **"Que horas você joga agora?"**
  - zeca (chat) "13h. mesma hora"
  - mc (chat) "A sequência voltou. Os 214."
  - zeca (chat) "eu vi. tirei print antes q suma de novo"
- **"Quer saber como eu fiz a conta?"** (abre `the_rule`)
  - zeca (chat) "manda"
  - mc (chat) "A hora que você saiu, a hora que voltou. O chefe das 13h caiu no meio. Fiz igual pra todo mundo."
  - zeca (chat) "e eu fui o primeiro q vc avisou né"
  - mc (chat) "Quarto."
  - zeca (chat) "vc me botou em quarto DE NOVO"
- **"Foi a regra."** (`the_rule`, só depois de aberta)
  - zeca (chat) "eu sei q foi. por isso q da raiva"
- **"A guilda sabe que fui eu?"**
  - zeca (chat) "sabe"
  - narrator "Espero o resto. O resto demora."
  - zeca (chat) "falei q vc mesmo veio contar. acharam estranho"
- **"Você tá bravo?"**
  - zeca (chat) "to"
  - narrator "Duas letras. Hoje é o dia delas."
  - zeca (chat) "mas to aqui"

- narrator "Guardo o celular. Ele vibra dentro do bolso."
- zeca (chat) "quarta que vem, 20h. se vc faltar eu q te bloqueio"
- narrator "Anoto a hora na palma da mão. Com a caneta boa. Essa demora cinco lavagens pra sair."
- narrator "Ainda faltam vinte e sete pessoas na fila. Puxo uma cadeira. As outras três já estão puxadas."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_data_room`

- narrator "Fim da tarde. Trinta e uma mensagens enviadas. Dezenove respostas. Li todas antes de contar."
- narrator "O celular acende."

**NekoSlack:** `zeca`

- zeca (chat) "ah. qnd eu tava bloqueado chegou isso aqui"
- tela `gemas baratas p/ recomecar!! entrega na hora`
- mc (chat) "Quem te mandou isso?"
- zeca (chat) "sei la. chega smp q alguem toma ban. uns 2 min depois"
- zeca (chat) "tem doze barraquinha. a gente chama de Feirinha"
- narrator "Leio de novo. Gema barata, com entrega na hora."
- mc "{i}(Barata de onde?){/i}"

### Tempo livre · Terraço, com a Íris

**Cenário:** `pixelneko_rooftop`

- narrator "A Íris está dobrando as cadeiras. Dobra uma, confere, dobra a próxima. Pego duas."
- iris (neutral) "A quarta ainda está quente."
- mc "Foi o celular."
- iris "Eu sei. Queria deixar anotado."
- narrator "O vento tenta levar um papel do bolso dela. Ela segura com a mão inteira. É uma folha com uma rasura no 'Oi'."
- mc "Você ficou com ela."
- iris (blush) "Você ia dobrar outra vez. Ela não estava aguentando."
- narrator "Encostamos as cadeiras na parede. Ela deixa uma aberta."
- mc "E essa?"
- iris (neutral) "Pode ser que alguém suba."

### Tempo livre · Escada, com a Lia e a Yara

**Cenário:** `pixelneko_stairwell`

- narrator "As duas estão sentadas no mesmo degrau. Cada uma com um polegar levantado, lado a lado."
- lia (grin) "O meu é mais largo! O botão é pequeno! Não fui eu!"
- yara (neutral) "O meu estava no anexo C."
- lia (excited) "Então foi a Íris!"
- yara (neutral) "A Íris estava usando o indicador. Ela toca na tela como se fosse campainha."
- narrator "Elas se viram pra mim ao mesmo tempo. Olham pro meu polegar."
- mc "O celular era meu!"
- yara (smug) "Motivo, meio e oportunidade."
- mc "Quem gritou 'solta' foi você."
- narrator "A Yara recolhe o polegar."
- yara (blush) "...Sua mãe respondeu mais alguma coisa?"
- lia (grin) "Ela quer saber se a gente almoçou!"
- narrator "A Yara desce a escada. Um lance depois, a gente ainda ouve ela não perguntando o resto."
