# 3.8 · Doze barracas (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch03.md`, episódio 3.8.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** Íris +2 fixos quando ela assina ao lado dele, para todo jogador, fora do teto do capítulo. Nenhuma escolha paga pontos.
**Quando:** sexta, das 16h40 às 19h; gancho à noite, no lobby.

---

## Cena 1 · Dezoito em ponto

**Cenário:** `pixelneko_server_room`

- narrator "Sexta, quatro e quarenta. Estamos os quatro sentados no chão da sala de servidores, porque aqui ninguém discute o ar-condicionado."
- narrator "O print do Zeca está no meio da roda. 'Gemas baratas p/ recomecar.' Doze barraquinhas, ele disse."
- mc "Se alguém vende, alguém entrega. É só seguir a gema."
- narrator "Os celulares vibram no piso. O chão inteiro treme junto."

**NekoSlack:** `general`

- dora (chat) "oi! o suporte pediu pra avisar: o bloqueio da lista oficial roda de novo hoje às 18h00 em ponto 💛"
- mc (chat) "Que lista oficial?"
- dora (chat) "a que tem o seu nome embaixo!"
- narrator "O ar fica mais frio. Pode ser o rack."
- mc "A minha. Com as trinta e uma pessoas dentro."
- yara (neutral) "A suspensão vence às seis. Ninguém trocou o arquivo."
- mc "Eu troco. É um minuto. Tiro os nomes, ponho a lista certa no lugar."
- narrator "Já estou com o arquivo aberto quando ela pergunta."
- yara "E o que impede a próxima pessoa de fazer igual?"
- mc "Que próxima pessoa?"
- yara "A que tiver pressa. Numa sexta. Às cinco."
- narrator "Conheço essa pessoa. Ela tem uma caneta de tampinha dourada."
- mc "Eu não quero uma lista melhor."
- mc "Eu quero uma que saiba dizer não."
- narrator "A Íris levanta os olhos da caixa dela. Bem devagar."

## Cena 2 · Dois nomes

- iris (explaining) "Uma tabela pode recusar. Basta contar a ela o que não pode se repetir, antes de pôr qualquer coisa dentro."
- mc "Cada conta, uma vez só."
- yara (neutral) "E duas assinaturas. Quem fez e quem conferiu."
- narrator "A Íris tira da pasta um formulário novo. Ela já tinha feito. Tem data de quarta-feira."
- tela `made by:\nchecked by:`
- narrator "Escrevo o meu nome no primeiro. Sem capricho. Só legível."
- narrator "Viro a folha. Estendo a caneta pra Íris, com a tampinha dourada na direção dela."

### RESPONDER

1. **"Confere?"**
   - iris (neutral) "Com muito gosto."
   - narrator "Ela não pega a caneta ainda. Olha pro espaço em branco embaixo do meu nome."
2. **"Confere os nomes. Todos."**
   - iris (happy) "Você pediu no plural."
   - mc "Eu aprendi no plural."
3. **"Se achar erro, eu pago as coxinhas."**
   - iris (neutral) "Quantas?"
   - mc "Uma por erro."
   - narrator "Ela arregaça a manga. Nunca vi alguém conferir com tanta esperança."
- narrator "Ela pega a caneta. Destampa. Para. Tampa de novo."

### PERGUNTAR · Íris (saída: "Esperar ela ler")

- **"Como a tabela sabe que a linha é repetida?"**
  - iris (explaining) "Você diz a ela o que não pode se repetir. Aqui, o número da conta."
  - iris "Pense em um gancho por conta. Se o segundo casaco não acha gancho livre, o cabideiro devolve todos os que chegaram com ele."
  - mc "Fazendo barulho?"
  - iris (happy) "Bastante. É a melhor parte."
- **"E se nós dois errarmos juntos?"** (abre `key_misses`)
  - iris (neutral) "Acontece."
  - mc "Então pra que dois nomes? Dois giros ruins não viram um bom."
  - iris "Porque para errar em dupla é preciso conversar. Alguém costuma se ouvir."
- **"A chave não pega esse erro?"** (`key_misses`, só depois de aberta)
  - iris (explaining) "Ela só recusa conta repetida. Se a primeira estiver errada, ela guarda com o mesmo carinho."
- **"Se uma linha é recusada, as outras entram?"**
  - iris (explaining) "No mesmo `INSERT`, não. Para juntar vários pedidos na mesma regra, `BEGIN` e `COMMIT`: entra tudo ou não entra nada."
  - mc "E se eu desistir no meio?"
  - iris (neutral) "`ROLLBACK`. A tabela volta a ser como era antes do `BEGIN`. Eu gostaria de um desses para segundas-feiras."
- **"Por que você tampou a caneta?"**
  - narrator "Ela olha pra caneta como se a tampa tivesse sido ideia da tampa."
  - iris (sad) "O outro formulário não tinha lugar para mim. Eu notei. E não disse."
  - mc "Agora tem."
  - narrator "O polegar dela vai até a tampa e fica ali."

- narrator "Ela lê os vinte e sete. Com a régua. Em voz baixa. Eu acompanho, um atrás do outro, até o último."
- narrator "Destampa a caneta."
- tela `made by: [player_name]\nchecked by: Íris`
- *Íris +2 (fixos, sem escolha)*
- narrator "A letra dela é tão reta que parece que o papel já veio assim. A minha está do lado. Torta. As duas cabem."
- iris (explaining) "Primeiro: a chave não é desconfiança. Segundo: é memória."
- narrator "Ela me devolve a caneta. Aí repara no meu peito. Uma ponta da etiqueta 'provisório' descolou."
- narrator "Ela aperta a ponta com o polegar. Conta até dez, mexendo só os lábios. Solta."
- iris (blush) "O que está etiquetado não se perde."
- yara (neutral) "São cinco e vinte."

**→ Guia Mangá: `create_key`**

**→ Desafio A · chave única** *(escolher a coluna da chave; o `CREATE TABLE` e o `INSERT` já vêm escritos)*

- tela `27 rows inserted`
- mc "E se eu tentar com a lista velha? Só pra ver."
- narrator "Tento, numa tabela de teste. Com as linhas do Zeca. As oitocentas e dez."
- tela `duplicate key: P40\n0 rows inserted`
- narrator "Recusou. Inteira. Na segunda linha."
- lia (excited) "Ela BATEU A PORTA! Eu amo ela!"
- yara (explaining) "Ela pega repetição. Soma errada, não pega. Essa continua sendo com você."
- mc "Linhas antes, linhas depois."
- narrator "Cinco e cinquenta e oito. Ninguém combinou nada, mas os quatro estão olhando pro mesmo relógio."

*Dezoito horas em ponto. A rotina do suporte roda com a tabela nova.*

### RESPONDER

1. **"Fechar os olhos."** *(ação, não vira mensagem)*
   - narrator "Fecho os olhos, como faço quando o banner gira. Escuto a ventoinha, a Lia mordendo o cordão da blusa e a Yara não dizendo nada."
   - iris (neutral) "Zero pessoas bloqueadas."
   - mc "Zero mesmo, ou em branco?"
   - iris (happy) "Zero. Eu perguntei."
2. **"Ler a saída em voz alta."** *(ação, não vira mensagem)*
   - mc "Bloqueadas: nenhuma. Em revisão: vinte e sete."
   - yara (neutral) "Tem nome de gente aí?"
   - narrator "Volto ao começo e leio os vinte e sete. A Yara não olha o relógio."
   - mc "Nenhum."
3. **"Escrever para o Zeca às 18h01."** *(ação, não vira mensagem)*
   - mc (chat) "Tá online?"
   - zeca (chat) "to. pq"
   - mc (chat) "Nada. Só conferindo."
   - zeca (chat) "q medo"
- narrator "Solto o ar. Não sei há quanto tempo ele estava aqui."

## Cena 3 · Mais um passo

- mc "Agora, a gema."
- narrator "Volto pras vinte e sete contas de passagem. Elas recebem e mandam adiante. Na terça, eu parei aí. Falta um passo."
- yara (neutral) "Você tem tudo. Filtrar, agrupar, cruzar. Nunca usou os três juntos sem cair."
- mc "Obrigado pela confiança."
- yara (smug) "Caiu uma vez só."
- lia (grin) "Vai! Eu narro o voo, se precisar!"

**→ Desafio B · incidente** *(filtrar, agrupar, cruzar sem multiplicar linhas e chegar às últimas contas)*

**Cenário:** `pixelneko_server_room`

- narrator "A consulta demora. Ninguém comenta. A Lia abre a boca, olha pra mim e fecha."
- narrator "Responde."
- mc "Antes, vinte e sete. Depois... espera, deixa eu ler."
- narrator "Ponho o dedo na tela. Leio o primeiro nome em voz alta. Leio o segundo. Ninguém me apressa."
- narrator "No último, paro. Conto de novo."
- tela `12 rows`
- mc "Doze."
- narrator "O print do Zeca continua no chão. 'tem doze barraquinha.'"
- mc "Milhares de contas falsas passam pra vinte e sete. As vinte e sete passam pra doze. E as doze vendem."
- yara (explaining) "Revenda."
- lia (panic) "Os caras montaram uma FEIRA! No meu JOGO! E nem tem pastel!"
- narrator "O bônus que era pra dar boas-vindas está à venda, com entrega na hora. Uma barraca do lado da outra."
- mc "A guilda chama de Feirinha."
- iris (neutral) "Então vamos precisar de um nome para cada barraca. Não posso arquivar 'aquela ali'."

### RESPONDER

1. **"Barraca do Ralo."**
   - yara (smug) "'Ralo' é meu. Terça-feira, sala de reunião."
   - mc "Tem que pagar?"
   - yara "Bota meu nome no comentário."
2. **"Barraca Um. A seguinte, Dois."**
   - narrator "A Íris fecha os olhos por um instante, como quem reconhece uma música."
   - lia (grin) "Vocês dois vão ter filhos chamados Item A e Item B!"
   - iris (blush) "...Itens não têm letra. Têm número."
3. **"Fim da Linha."**
   - mc "Treinei essa no ônibus."
   - lia (excited) "Ficou ótima! Parece nome de bar ruim!"
   - narrator "Uma senhora já apertou o botão de parada por causa dessa frase. Que bom que serviu."

## Cena 4 · A porta aberta

**NekoSlack:** `general`

- bento (chat) "DOZE! Vocês acharam as DOZE! Solto os fogos e bloqueio tudo? 🎆"
- narrator "Olho pra Yara. Ela já está escrevendo."
- yara (chat) "Não bloqueia. Não solta nada."
- bento (chat) "Nem um foguinho? 🎇"
- yara (neutral) "Se fechar as doze hoje, amanhã abrem a décima terceira. A porta por onde as contas entram continua aberta."
- mc "E a gente não sabe onde fica a porta."
- yara "Ainda não. As doze ficam em observação. Quem é observado continua fazendo barulho."
- lia (neutral) "E as gemas que elas têm?"
- yara "Ficam onde estão. Anotadas."
- bento (chat) "Entendido! Fogos só na festa! Que time! 🎉"

### RESPONDER

1. **"Trinta e um pedidos de desculpa também foram do time."**
   - bento (chat) "Foram, sim. Obrigado por esses também. 🌷"
   - narrator "Nenhuma exclamação. Confiro se a conta é dele mesmo."
2. **"Mandar um único emoji de vassoura."** *(ação, não vira mensagem)*
   - bento (chat) "Faxina! Amei! 🧼"
   - iris (chat) "Primeiro: varrer não é apagar. Segundo: eu fico com o que sair na pá."
3. **"O disco também ajudou."**
   - bento (chat) "Valeu, disco! 💾"
   - yara (chat) "Não elogia. Ele está cheio."
   - narrator "A Íris passa o braço em volta da caixa, sem olhar pra ninguém."
- narrator "Tem mais uma pessoa pra avisar. Ele não está no canal."

**NekoSlack:** `zeca`

### RESPONDER

1. **"Valeu pelo print."**
   - zeca (chat) "deu em alguma coisa?"
   - mc (chat) "Deu em doze."
   - zeca (chat) "SABIA. eu contei certo"
2. **"Você ajudou. Não posso dizer como."**
   - zeca (chat) "agente secreto"
   - narrator "Ele manda um pudim de óculos escuros. Depois, outro pudim, de costas."
3. **"Se te oferecerem gema de novo, me manda."**
   - zeca (chat) "ja mandei 3. olha o celular"
   - narrator "Olho o celular. Três prints. Ele circulou o preço de vermelho, com raiva."

## Cena 5 · A caixa

**Cenário:** `pixelneko_server_room`

- mc "Falta uma coisa. Quando isso começou?"
- yara (explaining) "Procura o primeiro presente. O mais antigo."
- narrator "Ordeno por data. Desço até o fim. A data mais velha é de poucas semanas atrás. E nesse dia a Feirinha já estava aberta, com fila."
- mc "Não é o começo. O registro é que acaba aí."
- yara (neutral) "O resto é registro velho. Fica num arquivo morto, aqui no servidor. A consulta não lê. Era pra ter sido apagado na..."
- narrator "Ela para."
- narrator "A Íris puxa a caixa que trouxe no colo. A que ela não largou a semana inteira. Tira a tampa com as duas mãos."
- iris (neutral) "Eu guardei."
- iris (sad) "Ninguém me perguntou por quê, e eu guardei."
- narrator "Pastas. Discos. Uma cópia de cada mês, cada uma com a sua etiqueta."
- narrator "Ninguém fala. Dá pra ouvir o servidor pensar."
- yara (neutral) "...O disco aguenta mais um pouco."
- narrator "A Íris alisa a tampa da caixa. Uma vez só. Acho que foi um abraço."

### PERGUNTAR · Yara e Íris (saída: "Voltar pra data que falta")

- **"Por que não bloquear as doze hoje?"**
  - yara (neutral) "Essas a gente conhece. As que abrirem amanhã, não."
  - lia (excited) "Então a gente vigia! Eu trago a cadeira de praia!"
  - yara "A vigia é uma consulta, Lia."
  - lia (neutral) "Eu trago a cadeira mesmo assim."
- **"Como se confere uma conta dessas?"** (abre `check_mine`)
  - yara (explaining) "Linhas antes, linhas depois. E uma conta seguida na mão, do começo ao fim."
  - mc "Qual delas?"
  - yara (smug) "A que você menos quer abrir."
- **"Você vai conferir a minha?"** (`check_mine`, só depois de aberta)
  - yara (neutral) "Vou."
  - mc "Porque eu sou o último da sua tier list?"
  - yara "Eu confiro a minha também. Senta direito, o chão é duro."
  - narrator "Ela empurra pra mim metade do papelão em que está sentada."
- **"Íris, posso perguntar agora? Por que você guardou a caixa?"**
  - iris (neutral) "Primeiro:"
  - narrator "O primeiro não vem. Ela procura a frase dentro da caixa, entre duas pastas."
  - iris (blush) "...Obrigada por perguntar."

- narrator "A Íris põe o primeiro disco no leitor. Depois outro. Cada um mais velho. Os presentes continuam lá."
- narrator "No último, eles param. Um dia antes, não tem nenhum. Nesse dia, às três da manhã, tem um."
- mc "Isso é de meses atrás."
- narrator "Abro a data do botão 'Limpar Mochila', aquele que fez meio mundo fugir do jogo. Ponho uma do lado da outra."
- mc "É de meses antes do botão."
- lia (neutral) "Então quando todo mundo achou que o problema era o botão..."
- yara (neutral) "A Feirinha já estava aberta."
- narrator "Ela fecha o notebook. Fica com a mão em cima da tampa."
- yara "Você leu os nomes."
- mc "Li."
- yara "...Vai pra casa. Amanhã é sábado."
- narrator "No corredor, abro o caderno do caso. Na página dos suspeitos tem uma pergunta minha, de terça: 'Quem é o culpado?'"
- narrator "Não risco. Escrevo embaixo: 'E se eu estiver errado?'"

## Tempo livre

## Gancho

**Cenário:** `pixelneko_lobby_night`

- narrator "Sete e pouco. O lobby está vazio. O Dragão Estelar e eu esperamos o elevador."
- narrator "O telão está ligado. A linha dos jogadores atravessa a tela, lisa, como na semana passada."
- narrator "Aí ela treme."
- narrator "Bem pouco. Como se alguém do outro lado encostasse nela com um dedo."
- mc "...Oi?"
- narrator "Treme de novo. Fica quieta."

**NekoSlack:** `general`

- bento (chat) "Segunda chega quem vai transformar essa linha numa apresentação LINDA pros investidores! 📈"
- narrator "Olho pra linha. Quanto dela é gente?"

### Tempo livre · Copa, com a Lia

**Cenário:** `pixelneko_break_room_dim`

- narrator "A Lia está dançando entre a pia e a geladeira. De meia. Sem música. Sem barulho nenhum."
- mc "O que é isso?"
- lia (neutral) "Comemoração. Baixinha."
- mc "Por que baixinha?"
- narrator "Ela para com um pé no ar."
- lia (neutral) "Porque foi uma semana ruim pra trinta e uma pessoas. Mas a gente achou. As duas coisas."
- narrator "Ela me estende uma caneca. A etiqueta 'De: [player_name]' está do lado de fora, virada pra mim."
- lia (grin) "Brinde mudo! No três!"
- narrator "As canecas encostam. Não fazem nem 'tim'. Ela sorri como se tivessem feito."

### Tempo livre · Sala de servidores, com a Yara

**Cenário:** `pixelneko_server_room`

- narrator "A Yara ficou. Na tela dela, a minha consulta. Embaixo, outra, com a letra dela."
- yara (neutral) "Contei as linhas."
- mc "E?"
- yara "Vinte e sete e doze."
- mc "Deu igual?"
- yara (neutral) "Amanhã faz sol."
- narrator "Levo um tempo pra entender que isso foi a resposta."
- mc "Você contou porque tava com medo de eu ter errado?"
- narrator "Ela desliga o monitor. Fica só a luzinha verde do rack."
- yara (blush) "Contei porque eu queria que desse igual."
