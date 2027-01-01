# 2.7 · # depois eu arrumo (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch02.md`, episódio 2.7.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** nenhuma escolha paga pontos.
**Quando:** quinta, das 10h à hora do almoço; o gancho é às 23h.

---

## Cena 1 · O adesivo

**Cenário:** `pixelneko_data_room`

- narrator "Quinta, dez da manhã. Puxo uma cadeira até a mesa da Lia."
- mc "Bom dia."
- lia (grin) "BOM DIA! Ha! Bom! Dia!"
- narrator "Ela ri do bom-dia. Ri da cadeira. Nunca vi uma cadeira fazer tanto sucesso."
- mc "Eu preciso abrir aquele arquivo."
- lia "Arquivo! Que palavra, né? Ar-qui-vo! Ha! Vamos embora?"
- narrator "O notebook dela está fechado. Tem um adesivo novo, de gato, colado metade na tampa e metade na base."
- narrator "É um lacre. Ela lacrou o computador com um gato."
- lia (excited) "Tá um dia lindo pra passeio! Ou lanche! Ou simulado de incêndio, que é um passeio com sirene!"

### RESPONDER

1. **"O passeio."**
   - narrator "Damos a volta na mesa. Ela me apresenta a impressora, a planta e a janela. Quarenta segundos depois, a cadeira de novo."
   - lia (neutral) "...Na minha cabeça era mais comprido."
2. **"O lanche."**
   - narrator "Ela parte um biscoito em duas metades e come as duas, uma de cada vez, muito devagar."
   - mc "Em jogo, comida some num clique e ainda cura. Acabou?"
   - lia (grin) "Tem o farelo ainda!"
3. **"O simulado."**
   - lia (panic) "Fogo! Todo mundo pra fora! Deixem os pertences! Deixem o NOTEBOOK!"
   - yara (neutral) "A saída é pro outro lado."
   - narrator "A Lia para. Dá meia-volta. Senta."
- narrator "A mão dela está em cima do adesivo. Não puxa. Só está em cima."

### PERGUNTAR (saída: "Esperar ela puxar")

- **"Pra que uma classe, se eu tenho quatro listas?"** (abre `level_changes`)
  - lia (explaining) "Quatro listas são quatro amigos no shopping! Um para pra ver tênis e pronto, ninguém mais se acha!"
  - mc "E a classe? Pra mim, classe é guerreiro ou mago."
  - lia "É o molde da ficha! Cada jogador sai dali com a própria mochila: nome, nível, país e data!"
- **"E se o jogador mudar de nível?"** (`level_changes`, só depois de aberta)
  - lia (neutral) "Muda na mochila dele. Só na dele."
  - narrator "Ela olha pro notebook fechado. Desconfio que lá dentro ninguém ganhou mochila."
- **"Quer que eu olhe sozinho?"**
  - lia (panic) "Não! Aí eu fico no corredor imaginando a sua cara!"
  - mc "Minha cara é boa."
  - lia (neutral) "É. Ela conta tudo."
- **"Quem usa esse script hoje?"**
  - lia (grin) "Só o relatório do evento! Toda semana! Há meses! Na frente do Bento!"
  - narrator "Cada exclamação sai menor que a anterior."
  - lia (neutral) "E nunca deu erro. Eu devia ter achado estranho."
- **"Quer puxar o adesivo comigo?"**
  - lia (neutral) "No três."
  - mc "Um. Dois."
  - narrator "No dois, ela segura a minha mão no lugar. Ficamos parados no dois por um tempo."

- narrator "Ela puxa. Devagar, como quem tira curativo de outra pessoa. O gato sai inteiro, menos uma orelha."
- narrator "A tampa abre."
- narrator "Quatro listas soltas. Nomes, níveis, países, datas. O primeiro nome é do primeiro nível, que é do primeiro país. Enquanto ninguém respirar perto."
- mc "E se faltar um item numa delas?"
- lia (panic) "Aí todo mundo anda uma casa! O jogador da linha nove ganha o país do dez! Já aconteceu! Um bebê virou nível noventa!"
- narrator "Rolo a tela. Mais embaixo, o script pega quem chegou e soma com quem ficou."
- tela `4812 + 1377 = 6189`
- mc "Achei o 6.189."
- lia (neutral) "Oi, 6.189."
- lia (explaining) "Classe! A gente precisa de uma classe! Cada jogador com a mochila dele! Ninguém anda casa nenhuma!"

**→ Guia Mangá: `class`**

**→ Desafio `ch02_player_mould`**

## Cena 2 · A linha que sobra

**Cenário:** `pixelneko_data_room`

- narrator "Quatro listas viraram uma ficha. A Lia até encostou na cadeira. Aí eu subo pra ver o que sobrou em cima."
- tela `limit = None  # depois eu arrumo`
- narrator "`None` eu já conheço. É o nada, com nome. Então: nenhum limite. E depois ela arruma."
- narrator "Não tem data no 'depois'."

### RESPONDER

1. **"Não ler em voz alta."**
   - narrator "Rolo mais uma linha, com cara de quem não viu."
   - lia (neutral) "...Você leu."
   - mc "Li o quê?"
   - narrator "Ela me empurra um biscoito sem olhar. Acho que é suborno. Acho que é obrigada."
2. **"Depois quando?"**
   - lia (grin) "É uma data flutuante! Ela vem chegando! Tô sentindo que esse ano sai!"
   - mc "De quando é isso?"
   - lia (neutral) "...Do ano passado."
3. **"Eu escrevi um desses ontem."**
   - narrator "Não escrevi. Ela sabe que não escrevi."
   - lia (neutral) "Onde?"
   - mc "Num arquivo que você não conhece."
   - narrator "Ela põe um biscoito na minha mão e fecha os meus dedos em volta. Não fala mais nada sobre o assunto."
- *se `ch00_lia_reply` for `CH00_LIA_REPLY_COVER`:*
- lia (grin) "No primeiro dia você falou 'que bug?'. Agora são vários."
- *se `ch00_lia_reply` for `CH00_LIA_REPLY_CURIOUS`:*
- lia (grin) "No primeiro dia você quis saber. Pronto. O Ctrl+V. Satisfeito?"
- *se `ch00_lia_reply` for `CH00_LIA_REPLY_KIND`:*
- lia (neutral) "No primeiro dia você disse que todo mundo tem um. Esse é o meu."
- lia (neutral) "Era noite de entrega. A pizza já tava fria. Eu achei uma resposta num fórum."
- mc "Boa?"
- lia (grin) "Tinha dois votos! Um era meu, mas o outro era de alguém muito sério!"
- mc "Você votou antes de testar?"
- lia "Votei de gratidão! Ela foi a única que me respondeu naquela noite!"
- narrator "Ela continua. Conta do prazo, do fórum, da cor do fórum. O comentário tinha três palavras. A Lia precisou de umas quatrocentas."
- narrator "No meio delas, fecha a camisa até o último botão."
- lia (panic) "Nossa, que calor!"

## Cena 3 · Até a última linha

- narrator "A Yara puxa a cadeira do outro lado. Não pergunta nada. Põe o dedo na primeira linha."
- yara (neutral) "Eu leio até o fim. Sempre."
- narrator "O dedo desce. Linha um. Linha dois. Passa pelas listas. Passa pela soma. Para no `limit`. Continua."
- narrator "A Lia assiste à própria sentença. Com um biscoito na mão, parado a meio caminho da boca."
- narrator "Última linha. A Yara abre a boca."
- lia (panic) "É meu! Fui eu! Era de noite! Eu sei!"
- yara "Não perguntei de quem é. Perguntei quanto tempo."
- mc "Você ainda não tinha perguntado."
- narrator "Ela abre a agenda. Destampa a caneta."
- yara "Quanto tempo?"

### RESPONDER

1. **"Um mês?"**
   - yara "Não olhei pra você."
   - narrator "A Lia solta o ar pelo nariz. É a primeira risada de hoje que ela não ensaiou."
2. **"Depende. Vai ter pizza?"**
   - yara "Não."
   - lia (neutral) "...Existe prazo sem pizza?"
   - narrator "A Yara anota uma coisa pequena na agenda e vira a página antes de eu ler."
3. **"Não responder. Olhar para a Lia."**
   - narrator "Olho pra Lia. A Yara também. Ninguém empurra."
   - lia (neutral) "Vocês tão me olhando como se eu soubesse."
   - mc "Você sabe."
- lia (neutral) "Amanhã. Às nove."
- narrator "Ela escuta o que acabou de dizer."
- lia (panic) "Eu refaço. Eu. Eu?"
- mc "A gente."
- narrator "Ela vira pra mim tão rápido que o biscoito finalmente cai."

### RESPONDER

1. **"Eu digito, você manda."**
   - lia (blush) "Eu mando?"
   - lia (grin) "Então a primeira ordem é me devolver o biscoito!"
2. **"Você digita, eu busco café."**
   - lia (grin) "A dois metros!"
   - mc "Eu grito o pedido."
3. **"A gente começa pela linha um."**
   - lia (panic) "Pela dois! A um me conhece!"
- yara "Sexta, nove horas. Anotado."
- narrator "Ela escreve. Sem ponto de exclamação. Dá pra ver que pensou no assunto."
- narrator "A Lia saiu pra encher o copo d'água. O copo já estava cheio."

### PERGUNTAR (saída: "Ir atrás da Lia")

- **"Método é função com dono?"** (abre `self`)
  - yara (explaining) "É função que mora na ficha. Você não explica de quem está falando. Ela já sabe."
  - mc "Habilidade que já vem no personagem. E se eu deixar do lado de fora?"
  - yara (neutral) "Cada relatório inventa a sua. E nenhum concorda com o outro."
- **"E o `self`?"** (`self`, só depois de aberta)
  - yara (explaining) "É a ficha apontando pra si mesma."
  - mc "Tipo eu na segunda, na frente do Bento."
  - yara (smug) "Com menos projetor."
- **"Você achou ruim?"**
  - yara (neutral) "Achei cansado."
  - mc "O código?"
  - narrator "Ela olha pro corredor por onde a Lia foi."
- **"E esse `limit`?"**
  - yara (neutral) "Sobra. O relatório nem usa. Apaga."
  - narrator "Anoto na lista do que apagar, entre uma linha em branco e um gatinho feito de asteriscos."
- **"Por que você não brigou com ela?"**
  - yara (neutral) "Ela já fez isso sozinha. Deu pra ouvir daqui."
  - narrator "Ela muda o marcador da agenda para o dia de amanhã."
  - yara "E briga não cabe até as nove."

## Cena 4 · A ficha responde

- narrator "A Lia volta. O copo está ainda mais cheio. Ela anda como quem carrega uma bomba."
- yara (neutral) "Três relatórios usam isto. Como cada um decide quem voltou?"
- lia (explaining) "Um conta mais de um dia! O outro conta a partir de um! O terceiro..."
- narrator "Ela abre o terceiro. Lê. Fecha."
- lia (neutral) "O terceiro conta sexta-feira."
- mc "Só sexta?"
- lia "Eu tava animada com a sexta."
- yara (explaining) "A regra vai pra dentro da ficha. Uma só. Quem quiser saber, pergunta pra ela."

**→ Guia Mangá: `method`**

**→ Desafio `ch02_player_answers`**

## Cena 5 · Cola de adesivo

**Cenário:** `pixelneko_data_room`

- narrator "Meio-dia. A ficha responde sozinha. A Lia passa a unha na tampa do notebook, onde morava o gato."

**NekoSlack:** `random_memes`

- lia (chat) "alguém sabe tirar cola de adesivo de notebook? é pra uma amiga!!"
- yara (chat) "Álcool. Amanhã às nove."

### RESPONDER

1. **"Sua amiga tá bem?"**
   - lia (chat) "ela tá ótima!! ela mandou dizer que tá ótima!!"
   - narrator "Do outro lado da mesa, a amiga levanta o polegar sem tirar os olhos da tela."
2. **"Passa óleo de cozinha."**
   - yara (chat) "Em notebook, não."
   - lia (chat) "define 'não'!!"
   - narrator "Um cheiro de batata frita atravessa a sala. A Yara se levanta."
3. **"Deixa a marca. Ela já é da casa."**
   - narrator "A Lia passa o dedo no quadradinho grudento da tampa. Gruda. Ela descola e passa de novo."
   - lia (chat) "vou perguntar pra minha amiga!"

## Tempo livre

## Gancho

**Cenário:** `pixelneko_data_room_night`

- narrator "Onze da noite. A Yara foi pra casa às oito, depois de ajeitar a minha cadeira, a da Lia e uma que estava vazia."
- narrator "O script está em pedaços na tela. Trinta e um pedaços. A gente numerou."
- lia (neutral) "Ele era feio, mas era um só."
- mc "Agora ele é feio em partes. É mais fácil de carregar."
- narrator "Ela vai responder. Não responde."
- narrator "No fim do corredor, o elevador apita. Ninguém chamou."
- lia (panic) "...Você pediu alguma coisa?"
- mc "Não. Você?"
- narrator "A porta começa a abrir."

### Tempo livre · Copa

**Cenário:** `pixelneko_break_room`

- narrator "A Lia está sentada numa cadeira virada pra parede. A um palmo da parede."
- mc "O que você tá fazendo?"
- lia (neutral) "Olhando a vista."
- narrator "Viro outra cadeira. Sento do lado. É uma parede bege. Tem uma bolha na tinta, no canto."
- mc "É bonita essa parte."
- lia (grin) "Aquela bolha é o lago!"
- mc "E aquele prego?"
- lia (neutral) "É uma pessoa que leu o arquivo inteiro e não brigou comigo. Ela tá ali parada. Eu não sei o que ela quer."
- narrator "Dividimos um sanduíche de frente pro lago. O prego não se mexe."
- lia "...Acho que ela só tá ali."

### Tempo livre · Mesa da Yara

**Cenário:** `pixelneko_data_room`

- narrator "A Yara está com o arquivo da Lia aberto de novo. O dedo está parado na linha quarenta."
- mc "Achou outro problema?"
- yara (neutral) "Não."
- narrator "O dedo não sai do lugar."
- yara "Aqui ela evita ler a lista duas vezes. Ninguém pediu. Poupou metade do tempo."
- mc "Isso é bom?"
- yara (blush) "É engenhoso."
- narrator "Ela diz a palavra como quem devolve uma carteira achada na rua."
- mc "Posso contar pra ela?"
- yara (neutral) "Não. Ela vai enfeitar."
- narrator "Ela fecha o arquivo. Antes, marca a linha quarenta. Com um gatinho de asteriscos."
