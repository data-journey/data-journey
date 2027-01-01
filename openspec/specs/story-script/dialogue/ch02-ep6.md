# 2.6 · Recibo (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch02.md`, episódio 2.6.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** só a pausa do café paga: Yara +1 ou Lia +1.
**Quando:** quarta, das 15h às 18h; a última conversa é às 21h30.

---

## Cena 1 · O país de "o Breve"

**Cenário:** `pixelneko_data_room`

- narrator "Quarta, três da tarde. Volto do banheiro e tem uma pasta parda na minha mesa."
- narrator "Dentro, um recibo impresso. 'Entregue: 1 arquivo digital. Assine.'"
- narrator "Olho em volta. Ninguém. Só o elevador, fechando a porta bem devagar, como quem não quer ser notado."
- mc "{i}(Finalmente. Um uso pra caneta.){/i}"
- lia (neutral) "Quem trouxe?"
- mc "Ninguém."
- yara (smug) "Íris."
- narrator "O arquivo está no servidor. As instruções de cuidado estão no papel. Uma página inteira."
- narrator "'Mantenha longe de tesouras.' Parece bula de planta. Ou de bicho. Leio essa linha e pulo o resto, que é o que se faz com bula."
- narrator "São as contas novas da semana: nome, país e nível. Separados por vírgula. Então eu corto na vírgula. Simples."
- tela `Rei | o Breve | Portugal`
- mc "Tem um jogador chamado Rei que mora num país chamado o Breve."
- lia (excited) "Onde fica?!"
- mc "Não sei. Mas já está no ranking da Dora."

**NekoSlack:** `dora`

- dora (chat) "qual é a bandeira de 'o Breve'? não achei em lugar nenhum. preciso até as 15h38"

### RESPONDER

1. **"É um país novo."**
   - dora (chat) "amei. que cor?"
   - lia "Dourada! Com uma vírgula no meio!"
   - yara "Esse país não existe. Ignora, Dora."
   - dora (chat) "já mandei fazer"
2. **"É erro meu. Conserto em dez minutos."**
   - dora (chat) "obrigada! 15h38 então"
   - yara "São 15h31."
   - mc "Eu falei dez do jeito que jogo promete fim de manutenção: com fé."
3. **"É o resto do nome de um rei."**
   - dora (chat) "que rei"
   - narrator "Eu explico a vírgula. Ela demora pra responder."
   - dora (chat) "e ele tá bem?"
- narrator "Abro o arquivo cru. Linha 212. Está lá, entre aspas, com a vírgula e tudo: `\"Rei, o Breve\"`."
- lia (grin) "Rei, o Breve! Reinou por uma vírgula!"
- yara (neutral) "As aspas dizem onde o nome acaba. Você cortou por cima."
- mc "Eu não vi as aspas."
- yara (smug) "Estava na bula."

**→ Guia Mangá: `csv`**

**→ Desafio `ch02_read_csv`**

## Cena 2 · Duas fontes

**Cenário:** `pixelneko_data_room`

- narrator "O Rei voltou pra Portugal. Inteiro. Aviso a Dora às 15h37. Ela manda um coração e uma coroa."
- narrator "Conto as linhas do arquivo da Íris."
- tela `new accounts this week: 4812`
- mc "Quatro mil, oitocentas e doze contas novas."
- yara (neutral) "Agora o servidor."
- narrator "O registro do jogo não vem numa pasta. Não vem com bula. Chega de uma vez, um bloco de chaves e colchetes sem nem um bom-dia."
- lia (explaining) "É JSON! Parece bagunça, mas é um armário! Dobrado!"
- yara "Ele diz quem jogou e em quantos dias. Separa quem veio mais de um."

**→ Guia Mangá: `json`**

**→ Desafio `ch02_who_came_back`**

## Cena 3 · Quatro minutos de "digitando"

**Cenário:** `pixelneko_data_room`

- tela `came back: 1377`
- narrator "Mil, trezentas e setenta e sete. Olho pro número da Íris. Olho pro do servidor. Um deles está mentindo, e o do servidor tem menos bula."
- narrator "Abro a conversa com ela. Digito. Apago. Digito a pior frase possível."
- narrator "'Acho que o seu arquivo está errado.' Enviado."
- narrator "O 'digitando' acende e não apaga. Passa um minuto inteiro. É uma tela de carregamento, só que com consequência."
- lia (panic) "O que você escreveu pra ela?!"
- mc "Que o arquivo dela está errado. Mas eu pus um 'acho'."
- lia (neutral) "O 'acho' é o lacinho no tijolo."
- narrator "Dois minutos. A Yara puxa uma cadeira e senta de lado, entre mim e o monitor. Parece juíza de tênis."
- yara (neutral) "Quatro mil, oitocentas e doze. Quem disse?"
- mc "A Íris."
- yara "Mil, trezentas e setenta e sete."
- mc "O servidor."
- lia (grin) "Uuuh pro servidor! Eu torço pra quem numera!"
- yara "Sem torcida."
- yara "Você perguntou a mesma coisa pros dois?"
- narrator "Abro a boca pra responder. Não tem nada lá dentro. Fecho."
- lia (neutral) "Três minutos e meio. ...Alguém quer água? Eu quero água."
- narrator "Enquanto a Íris digita, a juíza aceita perguntas. Ela não disse isso. Só não levantou da cadeira."

### PERGUNTAR (saída: "Olhar a tela")

- **"CSV ou JSON: qual é o certo?"** (abre `why_text`)
  - yara (explaining) "CSV é corredor: uma linha atrás da outra, tudo no mesmo piso. JSON é prédio: tem andar, sala e gaveta dentro da sala."
  - mc "E qual eu escolho, como arma no começo do jogo?"
  - yara (neutral) "Você recebe. Só não entra no prédio achando que é corredor."
- **"E por que os dois chegam como texto?"** (`why_text`, só depois de aberta)
  - yara (explaining) "Texto passa em qualquer porta. Do outro lado, alguém monta de novo."
  - mc "E esse alguém sou eu."
  - yara (smug) "Hoje, sim."
- **"Você já brigou com a Íris?"**
  - yara (neutral) "Nós não brigamos. Trocamos documentos."
  - mc "Quem ganhou?"
  - yara "Ela arquivou os dois lados. E elogiou a minha margem."
- **"As duas podem estar certas?"**
  - yara (neutral) "Que horas são? Que dia é hoje?"
  - mc "São... duas perguntas."
  - yara (smug) "E alguma das respostas está errada?"
- **"O que faz esse `with open` no começo?"**
  - yara (explaining) "Abre o arquivo e fecha quando o bloco acaba. Mesmo se der erro no meio."
  - mc "E se eu abrir sem o `with`?"
  - yara (neutral) "Você fecha na mão. Todo mundo jura que lembra."
- **"Peço desculpa agora ou espero?"**
  - narrator "Lá do bebedouro, com a boca cheia d'água, vem uma resposta."
  - lia "Agora!"
  - yara (neutral) "Espera ela terminar."
  - narrator "O 'digitando' pisca, como se tivesse escutado."

- narrator "O 'digitando' apaga."

**NekoSlack:** `iris`

- iris (chat) "Primeiro. Meu arquivo não está errado. Ele está ouvindo."
- iris (chat) "Segundo. Foi gerado hoje, às 9h02, e conferido às 9h04."
- iris (chat) "Terceiro. Impresso na HP do segundo andar. O nome dela é Marlene."
- iris (chat) "Quarto. 4.812 contas criadas em sete dias, até as 9h02 de hoje. Uma por linha."
- iris (chat) "Quinto. O senhor perguntou: 'quem é novo?'. Está no seu pedido, com a pontuação antiga."
- iris (chat) "Sexto. Ninguém perguntou quem voltou."
- iris (chat) "Sétimo. Ela sabe quem chegou. O senhor quer saber quem ficou. Seja gentil com ela."
- narrator "Leio o sétimo duas vezes. 'Ela' é a tabela."
- narrator "Quem chegou: 4.812. Quem ficou: 1.377. Os dois números olham pra mim. Nenhum dos dois pisca."
- yara "As duas estão certas."
- narrator "E a diferença entre as duas é gente que veio uma vez só. Três mil, quatrocentas e trinta e cinco."

### RESPONDER

1. **"Eu errei a pergunta."**
   - iris (chat) "Sim. Ela era bonita. Só não era essa."
2. **"Desculpe. Com o arquivo também."**
   - iris (chat) "Ele aceita. Estava só um pouco amassado."
3. **"Qual item eu leio primeiro?"**
   - iris (chat) "O primeiro."
- iris (chat) "Os sete itens terminaram. Se sobrou alguma dúvida, ela também tem lugar."

### PERGUNTAR (saída: "Pegar o recibo")

- **"Por que a vírgula quebrou tudo?"** (abre `travels_whole`)
  - iris (chat) "Nesse arquivo, a vírgula é a parede entre dois cômodos. O Rei trouxe uma parede no nome."
  - mc (chat) "E eu cortei ele no meio."
  - iris (chat) "O senhor o mudou de país. Acontece em mudança."
- **"E como ele viaja inteiro?"** (`travels_whole`, só depois de aberta)
  - iris (chat) "Embrulhado entre aspas. E quem abre a caixa precisa reconhecer o embrulho."
  - lia "Plástico-bolha de rei!"
- **"Por que 'o senhor'?"**
  - iris (chat) "'Você' é para quem eu já vi. Do senhor, eu só tenho mensagens."
  - mc (chat) "E se eu mandar uma foto?"
  - iris (chat) "Foto é cópia. Eu espero o original."
- **"Quem não voltou deixa rastro?"**
  - iris (chat) "Deixa um. A chegada."
  - iris (chat) "Às vezes é tudo o que se tem de alguém."
  - narrator "A Lia ia fazer uma piada. Eu vi a piada chegar no rosto dela e dar meia-volta."
- **"Você ficou chateada?"**
  - iris (chat) "De modo algum."
  - yara "Foram sete itens."
  - iris (chat) "A impressora ficou."

- narrator "Pego a caneta. Assino o recibo. Embaixo, no espaço que sobra, escrevo 'Desculpa'. A letra sai melhor do que eu esperava."

**Cenário:** `pixelneko_corridor`

- narrator "O elevador abre vazio. Ele vai levar o papel sozinho, no chão. Parece pouco."

### RESPONDER

1. **"Mandar junto o biscoito da Lia."**
   - lia (panic) "O último?!"
   - narrator "O elevador sobe com o biscoito e volta com um guardanapo dobrado em quatro. Uma etiqueta diz: 'Farelo: 0'."
   - lia (neutral) "...Ela comeu tudo. Gostei dela."
2. **"Mandar junto a caneta nova."**
   - mc "Ela era pra coisas importantes."
   - narrator "O elevador volta com a caneta deitada num papel limpo. Uma etiqueta diz: 'Escreve bem. Devolvida'."
   - yara (smug) "Ela testou."
3. **"Só o recibo, bem no meio do chão."**
   - narrator "Ajeito o papel. Saio. Volto e ajeito de novo."
   - yara (smug) "Quer a régua?"
   - mc "...Você tem aí?"
   - narrator "Ela tem aí."
- narrator "Antes de a porta fechar de vez, meu celular vibra. Uma mensagem só."
- narrator "'Humano. Mas legível.' Da outra vez foi só 'legível'. Eu subi de categoria."
- narrator "Pedi desculpa a uma tabela. Por escrito. E me senti melhor."

**Cenário:** `pixelneko_data_room`

- narrator "Quatro e meia. Hora do café. A Yara está diante do quadro branco com a caneta destampada. A Lia está com duas canecas e a cara de quem quer uma história."

### RESPONDER

1. **"Ajudar a Yara com o quadro."**
   - narrator "Ela escreve 'QUEM CHEGOU'. Me passa a caneta. Eu escrevo 'QUEM FICOU' do lado, e a linha sobe como se tivesse pressa."
   - narrator "Ela olha pra inclinação. Olha pra mim. Não apaga."
   - yara (smug) "Está torto."
   - mc "Quer que eu refaça?"
   - yara "Não. Assim eu sei qual é a sua."
2. **"Contar à Lia a história do Rei, o Breve."**
   - mc "Era uma vez um rei que foi cortado no meio por um estagiário."
   - lia (excited) "E a metade de baixo fundou um país! E a de cima ficou com a coroa! E elas se escreviam CARTAS!"
   - mc "Separadas por vírgula."
   - lia (panic) "Para, eu vou chorar! Capítulo dois!"
   - narrator "Ela me entrega a segunda caneca pra ficar com as duas mãos livres. Novela precisa de gesto."

## Gancho

**Cenário:** `pixelneko_data_room`

- narrator "Seis da tarde. No quadro, as duas perguntas, uma do lado da outra. No relatório do evento, um número só."
- mc "O relatório que o Bento recebe diz 'jogadores novos: 6.189'. De onde saiu isso?"
- narrator "A Yara soma de cabeça. Eu somo no celular. Ela termina antes."
- yara (neutral) "4.812 mais 1.377."
- mc "Alguém somou quem chegou com quem ficou?"
- yara (explaining) "Duas fontes certas, um relatório errado. Quem junta as duas?"
- narrator "É um script. Antigo. Roda sozinho toda madrugada, e ninguém mexe nele desde o lançamento."
- narrator "A Yara olha pra Lia. A Lia olha pra um biscoito."
- lia (panic) "Nossa, olha a hora! Alguém viu a hora? Que hora bonita!"

**Cenário:** `player_bedroom_night`

- narrator "Nove e meia da noite. O celular vibra no travesseiro."

**NekoSlack:** `iris`

- iris (chat) "Oitavo. Recibo recebido. Desculpa arquivada. Não vence."

### RESPONDER

1. **"E se eu errar de novo?"**
   - iris (chat) "Nono. A pasta tem espaço."
   - mc (chat) "Muito?"
   - iris (chat) "Décimo. Eu escolhi o tamanho pensando no senhor."
2. **"Obrigado, Íris. Boa noite."**
   - iris (chat) "Nono. O expediente terminou às dezoito horas."
   - narrator "São nove e meia. Nenhum dos dois comenta."
   - iris (chat) "Décimo. Boa noite."
3. **"E o recibo da minha desculpa?"**
   - iris (chat) "Nono. Justo."
   - narrator "De manhã vai ter um papel na minha mesa: 'Recebi: 1 desculpa. Estado: boa.'"
   - narrator "Não vai ter lugar pra eu assinar. Eu tenho uma caneta. Vou assinar."
- narrator "Apago a luz. Duas fontes certas, um relatório errado."
- narrator "E um script velho de que a Lia, que fala de tudo, não quis falar."
