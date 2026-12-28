# 1.5 · O terceiro lugar pega ônibus (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch01.md`, episódio 1.5.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única. `fórum` é mensagem na tela; Dora e Zeca só escrevem.
**Pontos:** nada aqui paga pontos.

---

## Cena 1 · A escada

**Quarta, 13h30. Lobby.**

- narrator "A Lia segura uma escada. Eu seguro um cabo. Ninguém me disse pra que serve o cabo."
- narrator "Encostado na parede, um gato de papelão de dois metros espera a vez dele, com três molduras vazias penduradas: ouro, prata e bronze."
- lia (excited) "É o Top 3 do jogo! Com moldura! A Dora queria rosto, o gato tem rosto, então já tamo com um terço pronto!"
- Dora "Faltam 42 minutos 💛"
- mc "Por que 14h12?"
- lia (neutral) "Ninguém sabe. Um dia ela pediu 14h13 e a gente ligou pra ver se ela tava bem."

**Se `ch00_lobby_focus` = pôster**
- narrator "A escada fica bem embaixo do Dragão Estelar. Subo um degrau e bato a cabeça na asa esquerda."
- mc "Desculpa, asa. Você já pagou a minha passagem, e eu te trato assim."

**Nos outros casos**
- narrator "A escada fica bem embaixo do Dragão Estelar. Daqui, ele parece estar lendo por cima do meu ombro."
- mc "Eu também não sei o que tô fazendo. Pode parar de olhar."

### Revisão da Lia · só se for sorteada (opcional, sem pontos)
*Com a escada parada e o pé dela no primeiro degrau.*
- **Convite**
  - lia (excited) "A escada tá firme, o cabo tá segurado, sobrou a sua cabeça! Revisão! Três perguntas!"
- **Se ela não apareceu nos dois últimos episódios em que cabia**
  - lia (grin) "E hoje é garantido! Você não caiu no sorteio até agora! Isso é azar, e azar aqui dá direito a prêmio!"
- **"Bora!"**
  - narrator "Ela usa a escada como quadro. Cada degrau é uma pergunta."
- **"Outro assunto"**
  - lia (neutral) "Pode. Mas o gato viu que você trocou."
- **"Agora não"**
  - lia (grin) "Certíssimo! Quarenta e dois minutos! Eu nem devia ter respirado!"
- **Se acertar as três**
  - lia (excited) "Adesivo de coroa! Esse ninguém no fórum vai contestar!"
- **Se errar alguma**
  - lia (explaining) "Essa a gente desce um degrau e sobe de novo! Literalmente não, que eu tô segurando!"

- narrator "O notebook vai na plataforma, lá em cima. Então eu também vou."

### RESPONDER · Antes de subir
1. **"Você tá segurando firme?"**
   - lia (grin) "Com as duas mãos!"
   - narrator "Escuto um copo sendo posto no chão."
   - lia (neutral) "...Agora com as duas mãos."
2. **"Se eu cair, diz que foi trabalhando."**
   - lia (excited) "Vou dizer que foi lutando!"
   - mc "Contra o quê?"
   - lia (neutral) "Contra uma moldura. Vai ter que ser bonito do jeito que eu contar."
3. **"Sobe você, eu seguro."**
   - narrator "Ela sobe dois degraus. Olha pra baixo. Desce três."
   - lia (panic) "Eu sou uma pessoa de chão!"

- mc "A lista já vem do servidor em ordem. O campeão é o primeiro. Então é o número um."
- tela `top_players[1]`
- narrator "O telão pisca. Cai confete digital. Uma coroa desce devagar e pousa em cima de um nome."
- tela `1st place: Kaiten9`
- lia (excited) "Que CERIMÔNIA! Eu quase aplaudi com a escada!"
- narrator "Quarenta segundos depois, o fórum apita."
- fórum `CometaRuim: oi. o campeão sou eu. tenho print. tenho pasta de print.`
- mc "Eu coroei o segundo colocado."
- narrator "Quarenta segundos de ouro. O segundo lugar já tinha mudado a bio."
- mc "Por que a lista começa no zero?"
- lia (excited) "Porque o primeiro ainda não andou nada! Ele tá em casa, de pijama!"
- narrator "Imagino o campeão de pijama, com a coroa errada na cabeça de outro. Desço o olho pra regra."

**→ Guia Mangá: lista e índice. → DESAFIO A.**

- tela `1st place: CometaRuim`
- fórum `CometaRuim: agora sim. perdoo. fecho a pasta.`

### RESPONDER · O rei que durou quarenta segundos
1. **Pedir desculpas ao Kaiten9 no fórum.**
   - fórum `Kaiten9: relaxa. foi curto mas foi o melhor reinado da minha vida`
   - lia (neutral) "Ele não tirou a coroa da bio."
   - mc "Deixa. Ela serviu nele."
2. **Deixar as duas coroas até as 15h.**
   - narrator "O telão mostra duas coroas. Em um minuto o fórum já se dividiu em dois reinos."
   - lia (excited) "O do Kaiten9 já tem hino!"
3. **Culpar o gato de papelão.**
   - mc "Foi ele."
   - narrator "O gato não nega."
   - lia (grin) "Eu vi tudo. Assino como testemunha."

---

## Cena 2 · Falta alguém

- Dora "Faltam 27 minutos 💛"
- narrator "Moldura de ouro, acesa. Moldura de prata, acesa. A de bronze continua apagada."
- mc "Eu pedi os três! Do zero ao dois! Zero, um, dois!"
- tela `top_players[0:2]`
- lia (neutral) "Conta as molduras."
- narrator "Conto. Conto de novo, apontando com o cabo. Ele enfim serve pra alguma coisa."
- mc "Duas. Uma pessoa caiu do meu pódio."
- lia (explaining) "Caiu não! Ela tá na lista, inteirinha! A sua faca é que parou antes dela!"

### PERGUNTAR · À Lia, segurando a escada
- **"Por que a fatia para antes?"**
  - lia (explaining) "O segundo número é onde a faca para, não o que ela corta! Começa neste, para antes daquele!"
  - mc "Então o segundo número nunca vem junto."
  - lia (grin) "Nunca! Ele só segura a porta!"
- **"Se começa no zero, qual é o número do último?"**
  - lia (explaining) "Um a menos que o total! Dez pessoas, o último é o nove!"
  - mc "E se eu pedir o dez?"
  - lia (panic) "`IndexError`! É bater numa porta que não existe e a parede reclamar!"
  - → abre **"E se eu não souber quantos são?"**
    - lia (excited) "Pede o `-1`! Ele conta de trás pra frente e te dá o último da fila!"
    - mc "Então a lista tem porta dos fundos."
- **"Fatiar estraga a lista?"**
  - lia (neutral) "Não. Você recebe um pedaço copiado, e a lista continua inteira."
  - lia (grin) "Queria que pizza fosse assim. Eu tentei. Não é."
- **"Você tem medo de altura?"**
  - lia (neutral) "De altura, não. Altura é parada. Eu tenho medo é do chão, que vem com vontade."
  - narrator "Ela segura a escada com um pouco mais de força.{w=0.4} Eu não tinha pedido."
- **[Buscar o terceiro]**

- mc "Tem alguém esperando do lado de fora da faca. Já vou, terceiro lugar."

**→ Guia Mangá: fatia de lista. → DESAFIO B.**

---

## Cena 3 · Cinco e quarenta

- narrator "A terceira moldura acende."
- tela `3rd place: ZecaPudim`
- narrator "Meu pé procura um degrau que não existe."
- lia (panic) "O gato! Abraça o GATO!"
- narrator "Abraço o gato de papelão. Ele aguenta. É mais estável do que muita gente."
- mc "É o Zeca."
- lia (neutral) "Que Zeca?"
- mc "Da minha guilda. A gente joga junto há três anos. Ele me deve uma poção."
- lia (excited) "Você conhece um dos rostos! Como ele é?!"
- narrator "Abro a boca."
- mc "...Ele gosta de pudim."
- narrator "Três anos de conversa de madrugada. Eu não sei nem se Zeca é o nome dele."
- mc "Vou conferir as partidas. A Dora quer o prêmio certinho."
- narrator "Abro o histórico. As partidas valem. São curtas e são todo dia. A primeira começa sempre às 5h40."
- narrator "Às 6h02 a conexão cai. Às 6h04, volta. Todo dia."
- mc "O túnel."
- lia (neutral) "Que túnel?"
- mc "Ele escreve 'túnel' no chat e some dois minutos. Eu achava que era uma gíria."
- narrator "Ele joga no ônibus. 5h40, todo dia. Eu sempre disse 'dorme, Zeca'. Ele tava indo trabalhar."
- narrator "Rolo mais uma tela. No domingo é outro horário. Rolo mais uma, pra ver o sábado."
- narrator "Uma mão pousa na tampa do notebook e baixa devagar, até encostar nos meus dedos."
- narrator "É a Yara. Ela subiu quatro degraus pra isso. Eu não ouvi nenhum."
- yara (neutral) "É dado. Também é uma pessoa no ônibus. Fecha."
- yara "Você ia olhar até onde?"

### RESPONDER · Até onde
1. **"Eu conheço ele."**
   - yara (neutral) "Conhece o jogador. O resto ele não te contou."
   - narrator "Penso no túnel. Ele me deu uma palavra. O horário fui eu que peguei."
2. **"Até demais."**
   - yara (neutral) "...Bom. Para antes do que você parou."
   - mc "Antes quanto?"
   - yara "Na linha do prêmio."
3. **Terminar de fechar a tampa.**
   - narrator "Faz um clique pequeno."
   - narrator "Ela só tira a mão depois do clique."
   - yara (neutral) "O prêmio está certo. Era isso que você precisava saber."

### PERGUNTAR · À Yara, no quarto degrau
- **"Posso abrir histórico quando tem motivo?"**
  - yara (explaining) "Pode. Escreve o motivo antes. Abre só o que ele pede. Depois fecha."
  - mc "E se eu não souber escrever o motivo?"
  - yara (neutral) "Então você já sabe."
- **"O que o seu histórico ia contar?"**
  - narrator "Ela desce um degrau."
  - yara (neutral) "Que eu durmo cedo."
  - lia (grin) "Eu tenho um e-mail seu das três e catorze!"
  - yara (blush) "Esse é outro histórico. Fecha esse também."
- **"Eu fiz mal?"**
  - yara (neutral) "Um pouco. Eu fechei e você não abriu de novo."
  - mc "Eu fiquei com vontade."
  - yara "Pergunta pra ele. Pessoa responde."
- **"Por que você subiu, em vez de gritar lá de baixo?"**
  - narrator "Ela olha pra Lia. Olha pro lobby, onde passam três pessoas com copos."
  - yara (neutral) "Ninguém mais precisava ouvir."
- **[Voltar pro mural]**

---

## Cena 4 · Quatorze e onze

- lia (panic) "Gente, é lindo, mas são duas horas e cinco e tem três adultos numa escada de um!"
- narrator "Descemos em ordem de cargo. Mando uma foto do mural pra Dora."

**NekoSlack · mensagem direta**
- Dora "Amei! Dá pra ser menos retângulo?"

### RESPONDER · Menos retângulo
1. **"Posso arredondar os cantos."**
   - Dora "Isso! Um retângulo que perdoou alguém 💛"
   - lia (neutral) "Eu entendi essa frase. Tô com medo."
2. **"Menos retângulo como?"**
   - Dora "Mais abraço. 14h12 💛"
   - narrator "Olho a moldura. Tento imaginar onde ela dobraria os braços."
3. **Mandar uma foto do gato de papelão.**
   - Dora "ISSO. ERA ISSO."
   - mc "É a mesma foto. Eu só dei um passo pra trás."

- narrator "O gato vai pra frente do telão, segurando as três molduras. Aperto Enter com um minuto de sobra."
- tela `TOP 3 · CometaRuim · Kaiten9 · ZecaPudim`
- yara (smug) "14h11. Sobrou um minuto. Não gasta com discurso."

### RESPONDER · Um minuto
1. **"Obrigado por fechar o notebook."**
   - narrator "A Yara confere o relógio. Ela acabou de dizer a hora."
   - yara (neutral) "Cinquenta segundos."
2. **"Foto! Todo mundo com o gato!"**
   - lia (excited) "Eu fico com a pata!"
   - narrator "Na foto saem o gato, a Lia, metade de mim e, no canto, um rabo de cavalo indo embora."
3. **"Um minuto dá um café, Yara?"** *(flerte leve)*
   - yara (neutral) "Dá meio."
   - narrator "Ela vai embora às 14h12 em ponto. Fico com a impressão de que andou mais devagar que o normal."
   - lia (grin) "Meio café! Eu demorei meses pra ganhar meio café!"

- narrator "O mural aparece no jogo também. Meu celular começa a pular."
- Zeca "QUEM FEZ ISSO??"
- Zeca "MEU NOME NUM TELAO"
- Zeca "tem um gato segurando meu nome. o gato eh ENORME"
- narrator "A guilda inteira grita junto. Eu tô a três metros do gato."
- Zeca "e tu, sumiu? tá vivo?"

### RESPONDER · O que ele escreve e apaga
1. **"fui eu"**
   - tela `fui eu`
   - narrator "O cursor pisca no fim da frase. Apago de trás pra frente. O `f` é o último a sair."
2. **"eu tô do lado do gato"**
   - tela `eu tô do lado do gato`
   - narrator "Ele ia perguntar por quê. E depois como. E depois desde quando. Apago."
3. **"boa viagem amanhã cedo"**
   - tela `boa viagem amanhã cedo`
   - narrator "Olho a frase. Ele nunca me falou de viagem nenhuma. Essa eu apago mais rápido."

- tela `parabéns`
- Zeca "q seco kkkk. vlw. ve se aparece na raid"
- mc "{i}(Três anos do lado dele. Foi a tabela que me apresentou.){/i}"
- narrator "A Lia lê a palavra por cima do meu braço. Não pergunta. Me devolve o cabo."

---

## Tempo livre · Depois das 14h12

*O jogador escolhe um dos dois lugares.*

### Escada, com a Lia
- narrator "Falta desmontar a escada. A Lia senta no primeiro degrau, o que dificulta."
- lia (grin) "Eu já fui Top 3, sabia? Num fliperama! De baixo pra cima!"

**PERGUNTAR**
- **"Terceiro pior de quantos?"**
  - lia (neutral) "De quarenta e um. Tinha um quadro com o meu nome. O dono achou que ia me motivar."
  - mc "Motivou?"
  - lia (grin) "Eu treinei um mês! Caí pra segundo pior!"
- **"E você tirou foto do quadro?"**
  - narrator "Ela abre a carteira. A foto está lá, dobrada no meio, atrás do cartão do ônibus."
  - lia (neutral) "Tava escrito certo. Meu nome. Quase nunca escrevem."
- **"Como eu pego só o segundo e o terceiro?"**
  - lia (explaining) "Põe a faca pra começar mais tarde! O primeiro número não precisa ser zero!"
  - mc "Começo no um e paro no três."
  - lia (excited) "E o campeão nem percebe, tá de pijama!"
- **"Um dia você vem numa raid com a gente?"**
  - lia (excited) "Vou! Eu curo todo mundo sem querer!"
  - mc "O Zeca vai gostar de você."
  - lia (neutral) "...Aí você me apresenta. Do jeito normal, sem tabela."
- **[Voltar]**

### Corredor, com a Yara
- narrator "A Yara está no corredor, com meio café.{w=0.4} O copo é de café inteiro."
- yara (neutral) "Você quer perguntar. Anda comigo."

**PERGUNTAR**
- **"Por que você não abre histórico sem motivo?"**
  - yara (neutral) "Porque eu consigo."
  - mc "Consegue não abrir?"
  - yara "Consigo abrir. De qualquer um, a qualquer hora. Por isso."
- **"Você já abriu e se arrependeu?"**
  - narrator "Ela gira o copo até a costura ficar pra trás."
  - yara (neutral) "Uma vez. Descobri que era aniversário da pessoa. Passei o dia fingindo que não sabia."
  - mc "E deu parabéns?"
  - yara (smug) "Às seis da tarde. Disse que tinha adivinhado."
- **"`[0]` e `[0:1]` dão a mesma coisa?"**
  - yara (explaining) "Não. Um é a pessoa. O outro é uma lista com uma pessoa dentro."
  - mc "Parece igual."
  - yara "Até você tentar falar com ela."
- **"O que eu falo pro Zeca?"**
  - yara (neutral) "Eu cuido de servidor, não de amizade."
  - narrator "Ela anda seis passos."
  - yara "Não deixa virar relatório. Fala antes."
- **[Voltar]**

---

## Gancho

- narrator "Esqueci o carregador na plataforma da escada. Subo pela última vez."
- narrator "Daqui de cima dá pra ler uma linha que ninguém lê do chão. Fica embaixo do Top 3, em letra miúda."
- tela `Server 7 · players: 1,200`
- mc "O servidor da guilda."
- narrator "O número não se mexe. As luzes do lobby, sim: alguém está fechando as persianas."
- mc "Um eu sei que pega ônibus. Quem são os outros mil e duzentos?"
