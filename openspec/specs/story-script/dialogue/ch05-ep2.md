# 5.2 · Caixa Dentro de Caixa (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch05.md`, episódio 5.2.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** só o tempo livre paga: Íris +2 ou Maya +2.
**Quando:** terça, das 10h às 16h; tempo livre e gancho no fim da tarde.
**Dona Nanci:** só a voz. A última fofoca fica pela metade. Depois da cena 5 não há roda nem piada da Lia, e ninguém insiste com ela.

---

## Cena 1 · Ensaio geral de papelão

**Cenário:** `pixelneko_archive`

- narrator "Terça, dez da manhã. Terceiro andar. A Íris afastou as mesas, varreu o chão e pôs uma corda em volta. Parece que vai ter luta."
- narrator "Não é luta. É papelão. No meio do quadrado tem uma torre de caixas, uma dentro da outra, todas já etiquetadas."
- mc "O parceiro respondeu. Perguntei quem mandou os pedidos das 3h58, e veio isto."
- narrator "Mostro o notebook. É um bloco de texto sem começo, sem fim e cheio de chaves. Parece que o teclado deles espirrou."
- iris (happy) "Está embrulhado."
- mc "Dá pra ler isso de pé?"
- iris (neutral) "Ninguém lê isso de pé. Sente-se. Eu esperava por este dia."
- mc "Desde quando?"
- iris (neutral) "As etiquetas são de março."
- narrator "A porta abre com o ombro. A Lia entra comendo biscoito, com a voz da Dona Nanci já ligada. Hoje ela deixou a cadeira lá embaixo."
- lia (grin) "Licença, que eu soube que chegou encomenda! Eu não abri! Só balancei!"
- narrator "Um farelo se solta. Não chega ao chão. A Íris já está com um pires embaixo do queixo dela."
- iris (explaining) "O remetente vem na caixa menor. Para chegar nela, passa-se por todas as outras."
- narrator "Ela não olha pro pires. Não olha pra Lia. O pires acompanha a mastigação, pra cima e pra baixo."
- lia (neutral) "A da limpeza do bloco B falou que era presente de gente grande."
- narrator "A Lia engole. Só aí o pires vai embora."
- iris (explaining) "Primeiro. Abra uma caixa. Segundo. Agradeça. Terceiro. Só então abra a próxima."
- mc "Agradecer pra caixa?"
- iris (neutral) "Ela carregou a outra até aqui."

### PERGUNTAR · Íris, no chão (saída: "Abrir a próxima")

- **"Como eu sei em que caixa eu tô?"** (abre `same_inside`)
  - iris (explaining) "Diga o caminho em voz alta. Da caixa maior para a menor, um nome de cada vez."
  - mc "E se eu pular uma?"
  - iris "Então você vai procurar meias na caixa dos pratos. E ela vai dizer que não tem."
- **"Toda caixa é igual por dentro?"** (`same_inside`, só depois de aberta)
  - iris (neutral) "Não. A de chaves tem etiqueta em cada coisa. A de colchetes é uma fila. Só tem posição."
  - iris (happy) "Eu trouxe uma de cada. Pode encostar na segunda."
- **"Você ensaiou essa torre?"**
  - iris (neutral) "Duas vezes."
  - narrator "Uma das caixas tem uma etiqueta: 'ensaio 5'."
  - iris (blush) "Essa é de outro assunto."
- **"Por que eles mandam tudo embrulhado assim?"**
  - iris (explaining) "Para cada coisa viajar junto do que é dela. O presente com a hora. A hora com a conta."
  - lia (grin) "E porque quem embrulha não é quem cata papelão!"
  - narrator "A Íris olha pro papelão. Pela cara dela, catar é a melhor parte."

## Cena 2 · O papelão se feriu

- narrator "Entendi. De fora pra dentro, um nome de cada vez. É simples. Tão simples que dá pra encurtar."
- narrator "A etiqueta `sender` está ali no meio, olhando pra mim. Ponho dois dedos. Puxo."
- narrator "A torre pensa no assunto."
- narrator "E vem. Inteira. Uma caixa me acerta o ombro, outra o joelho, e uma terceira pousa na minha cabeça, de boca pra baixo."
- narrator "Aqui dentro é escuro e cheira a março."
- lia (excited) "Strike!"
- narrator "Levanto a aba. A Íris está de olhos fechados. Um segundo. Dois. Três. Quatro."
- iris (neutral) "Ninguém se feriu."
- narrator "Ela abre os olhos."
- iris (sad) "O papelão se feriu."

### RESPONDER

1. **"Eu reconstruo."**
   - narrator "Levo vinte minutos. Fica igual. Dou um passo pra trás, orgulhoso."
   - narrator "A Íris dá um passo pra frente. Gira a terceira caixa em um grau. Agora fica igual."
2. **"Etiquetar o desastre."** *(ação, não vira mensagem)*
   - narrator "Escrevo 'acidente' e colo na caixa que está em cima de mim."
   - iris (neutral) "Falta a data."
   - mc "É de agora."
   - iris (happy) "Todo acidente é de agora. Depois ninguém lembra qual foi."
3. **"Foi a gravidade."**
   - iris (neutral) "A gravidade não assinou a retirada."
   - lia (neutral) "Ela nunca assina. Eu conheço a figura, mora no meu quarto."
- iris (explaining) "Você pegou a do meio porque já sabia o nome dela. Mas ela mora dentro de outra."
- mc "Eu fui direto no SSR sem abrir o pacote."
- iris (neutral) "Desta vez, diga o caminho."

**→ Guia Mangá: `nested_json`**

**→ Desafio A · JSON aninhado** *(abrir um nível por vez até o campo da origem)*

## Cena 3 · Uma pessoa muito tímida

- narrator "Na tela e no chão, as tampas ficam em fila. Maior, média, menor. Digo cada nome em voz alta. Ninguém se machuca."
- iris (happy) "Falta uma."
- narrator "É a menor de todas. Cabe na palma da mão. A Lia chega mais perto, de joelhos, com o biscoito na boca."

### RESPONDER

1. **"Abrir bem devagar."** *(ação, não vira mensagem)*
   - narrator "Puxo a fita milímetro por milímetro. Faz barulho de filme de suspense."
   - lia (panic) "Eu vou envelhecer aqui!"
   - iris (happy) "Deixe. Está sendo muito bem aberta."
2. **"Obrigado, caixa."**
   - iris (blush) "...Você respeitou o segundo item."
   - narrator "Ela anota alguma coisa e vira a prancheta pra eu não ver. É um visto. Um visto caprichadíssimo."
3. **"Abre você, Lia."**
   - lia (excited) "Tambores! Trrrrr! E quem mandou foi—"
   - narrator "Ela tira o cartão lá de dentro. Vira de um lado. Vira do outro."
   - lia (grin) "...uma pessoa muito tímida!"
- tela `origin: ██████████`
- mc "Tá riscado."
- narrator "Comparo com a tela. Na tela também está. Eles mandaram a caixa, a fita, o cartão e um risco em cima do nome."
- lia (excited) "Claro que tá! Ela não vai falar o nome sem crachá! A Dona Nanci já viu novela, ela sabe onde isso vai dar!"
- mc "Crachá eu tenho."
- narrator "Tiro do pescoço e seguro na frente da câmera do notebook. O gato sorri. Embaixo dele, a etiqueta também aparece."
- *imagem:* `badge_label`
- tela `provisório`
- lia (neutral) "'Provisório.' Ih, meu filho. Provisório era o namorado da 302. Ficou onze anos."
- mc "Isso é bom?"
- lia (grin) "Pra 302, não!"
- iris (neutral) "Ela quer saber quem está perguntando. Isto diz apenas que você ainda está chegando."
- narrator "Guardo o crachá. A etiqueta não descolou nem com a vergonha."

## Cena 4 · Nove minutos

- narrator "A Yara aparece na porta do arquivo. Ninguém a chamou. Ela diz que veio por causa do barulho. O barulho foi há uma hora."
- yara (neutral) "Precisa de uma chave de acesso. Eu empresto uma."
- mc "Onde eu anoto?"
- yara (neutral) "Não anota. Papel se perde."
- iris (panic) "Papel não se—"
- narrator "A Íris se segura na prateleira. A Yara arregaça a manga e abre a mão esquerda na minha frente."
- narrator "A chave está ali. Dezesseis letras e números, em duas linhas, na palma da mão dela."
- yara (neutral) "Dez minutos. Depois disso a chave não vale nada. É por isso que eu confio nela."
- mc "Posso... chegar mais perto?"
- yara "Não dá pra ler de longe."
- narrator "Chego mais perto. A mão dela não treme. A minha não está na cena, mas treme."
- mc "{i}(Está escrito com caneta azul. Tem um sete que parece um um. Vou precisar conferir. Com calma.){/i}"
- narrator "Leio a primeira letra. Leio a primeira letra de novo."
- yara (neutral) "Você tem nove minutos."

### PERGUNTAR · Yara, com a mão aberta (saída: "Digitar a chave")

- **"401 é porta fechada?"**
  - yara (explaining) "É porta com porteiro. Ele não disse que você não pode. Disse que não sabe quem você é."
  - mc "E quando ele sabe e não deixa? Tipo eu, nível 12, na porta da guilda boa?"
  - yara (neutral) "É outro número. 403. Esse dói mais."
- **"E quando a chave vencer?"**
  - yara (neutral) "Você pede outra e manda de novo. É rotina. Não leva pro lado pessoal."
  - mc "E se alguém copiar da sua mão? Código de brinde vaza em um minuto."
  - yara (smug) "Daqui a oito minutos vai ter copiado um enfeite."
- **"Quem mais tem essa chave?"**
  - yara (neutral) "Esta, só você. Cada um que pede tem a sua. É assim que a portaria sabe quem foi."
  - narrator "Então, em algum lugar, tem uma chave com o nome de quem pediu às 3h58."
- **"Você sempre escreve na mão?"**
  - yara (neutral) "Só o que não pode ficar."
  - narrator "Perto do pulso tem um resto de linha antiga, quase apagada: 'pilha'."
  - yara "Você tem oito minutos e está lendo as minhas compras."

- narrator "Ponho o notebook no colo. Ela deixa a mão onde está. Agora é comigo."

### RESPONDER

1. **"Dita pra mim, letra por letra."**
   - yara (neutral) "A. Nove. K. Sete."
   - mc "Um?"
   - yara "Sete."
   - narrator "Digito o sete. Ela não recolhe a mão. Ainda faltam doze letras."
2. **"Posso ver a outra mão? Por garantia."**
   - yara (neutral) "Não tem nada na outra."
   - mc "Só dá pra saber conferindo."
   - yara (blush) "...Oito minutos."
   - narrator "Ela enfia a outra mão no bolso. Desse lado a jaqueta não tem bolso."
3. **"Digitar correndo."** *(ação, não vira mensagem)*
   - narrator "Digito tudo em onze segundos, como se um banner fosse fechar. A portaria responde 401."
   - yara (smug) "Era um sete."
   - narrator "Sobram oito minutos e quarenta e nove segundos. Recomeço, com o dedo na linha."
- lia (grin) "Gente, eu sou a porteira e tô segurando vela!"
- narrator "A Yara fecha a mão. A chave já está na minha tela. Só que ela continua segurando alguma coisa."

**NekoSlack:** `general`

- dora (chat) "Os investidores querem saber se a porta tem *cara* de porta. Até as 14h12."

### RESPONDER

1. **"Tem cara de caixa."**
   - dora (chat) "De que tamanho?"
   - iris (neutral) "Média. Com outra dentro. A de dentro não quis comentar."
   - dora (chat) "Misterioso. Amei."
2. **"Ainda não vimos. Aviso quando abrir."**
   - dora (chat) "Perfeito! Avisa a porta que é até as 14h12!"
   - yara (smug) "Você deu prazo pra uma porta."
   - mc "Quem deu foi ela."
3. **"Mandar uma foto das caixas."** *(ação, não vira mensagem)*
   - narrator "Na foto, a Lia aparece no canto, mastigando, com o pires embaixo do queixo."
   - dora (chat) "A porta é a Lia?"
   - lia (grin) "Sou eu! Pode bater!"
- yara (neutral) "Seis minutos. A chave vai junto do pedido, no cabeçalho. Não grita ela no endereço."
- mc "E se vencer no meio?"
- yara "Volta 401. Você pede outra e repete."

**→ Guia Mangá: `token`**

**→ Desafio B · token e 401** *(mandar a chave no lugar certo do pedido e trocar a chave vencida)*

## Cena 5 · Do meu corredor

- tela `200`
- narrator "'Sobe, meu filho.' Ouço na minha cabeça, com a voz dela."
- narrator "O risco some. O nome aparece embaixo, limpo, em letra de máquina. A Lia chega antes de mim e lê por cima do meu braço."
- lia (grin) "Ih, menina, a Dona Nanci disse que quem pediu foi..."
- tela `origin: pixelneko/welcome_service`
- narrator "Ela lê até o fim."
- narrator "A voz não vem."
- narrator "O biscoito quebra na mão dela. Os pedaços caem no chão. Não tem pires nenhum embaixo. A Íris está olhando pra tela."
- iris (neutral) "`pixelneko`."
- mc "É a gente."
- yara (neutral) "Ninguém forjou nada. Os bots pedem pro nosso serviço de boas-vindas. Ele confirma. O parceiro entrega."
- mc "Por isso vinha tão certinho."
- iris (sad) "O remetente mora neste prédio. Isso me desagrada em ordem alfabética."
- narrator "A Lia está de pé, com a mão ainda fechada em volta do que sobrou do biscoito."

### RESPONDER

1. **"Esse serviço é de quem?"**
   - lia (neutral) "Do backend. Que é... a minha casa. Oi."
   - narrator "Ela levanta a mão pra acenar. Lembra que está cheia de farelo. Abaixa."
2. **"Oferecer outro biscoito."** *(ação, não vira mensagem)*
   - narrator "Ela aceita. Agradece. Põe no bolso da camisa."
   - narrator "Nunca vi a Lia guardar um biscoito."
3. **"Catar os farelos, calado."** *(ação, não vira mensagem)*
   - lia (neutral) "Deixa que eu limpo."
   - narrator "Ela não se mexe. Eu também paro, com três farelos na mão."
- lia (neutral) "É do meu corredor."
- narrator "Foi baixo. Não foi a voz da porteira, nem foi bem a dela."
- yara (neutral) "É do nosso. O serviço é da empresa."
- lia (neutral) "É. Da empresa."
- narrator "É o serviço que dá as boas-vindas. Ela já me disse que ele nunca deu um erro. Com orgulho."
- mc "Então a porta é essa. A gente achou a porta!"
- narrator "Levanto a mão, pra alguém bater. Fica ali um tempo. A Íris, no fim, encosta nela com a prancheta."
- iris (neutral) "Ela recebeu a visita, conferiu o pedido e serviu o presente. Era o que lhe pediram."
- yara "Hoje, às dez pras três da manhã, a gente olha ela trabalhando. Ao vivo."
- lia (neutral) "Pode ser por chamada? Cada um da sua casa. Eu acordo melhor da minha."
- narrator "Ela fala isso já na porta. Sai devagar. Não esbarra em nada."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_data_room`

- narrator "Fim de tarde. Deixei o nome aberto na tela, pra ver se ele ficava menos estranho. Não ficou."
- narrator "No canto da sala, a cadeira de praia continua dobrada. Tem uma tecla solta em cima dela."
- mc "Uma conta nova, um presente de boas-vindas. É essa a regra, não é?"
- yara (neutral) "É essa a regra."
- mc "E quem é que conta?"
- narrator "A Yara olha pra minha tela. Depois pro corredor do backend, que já está de luz apagada."
- narrator "A noite inteira, milhares de vezes, alguém bateu na nossa porta. Por que ela nunca disse 'chega'?"

### Tempo livre · Arquivo, com a Íris

**Cenário:** `pixelneko_archive`

- *Íris +2*
- narrator "A Íris desfez a luta de papelão. No lugar da torre, agora tem uma bandeja com uns duzentos recibos. Ela está cheirando um."
- iris (neutral) "Alho. Trattoria da esquina, mesa de dentro."
- mc "Você separa recibo por cheiro?"
- iris (explaining) "A tinta some em dois anos. O alho resiste. Experimente."
- narrator "Cheiro. Papel. Cheiro de novo, com fé."
- mc "...Peixe?"
- iris (happy) "Mercado municipal. Você tem um bom nariz."
- narrator "Passamos uma hora nisso. Massa, fritura, chuva. Chuva é uma pilha alta. Ela não explica, eu não pergunto."
- narrator "No fim, ela tira do bolso do cardigã um recibo avulso e me entrega sem dizer nada."
- narrator "Cheiro. É pipoca de micro-ondas. De ontem."
- mc "Você não tava comendo pipoca."
- iris (blush) "Não. Mas eu estava lá."

### Tempo livre · Escadaria, com a Maya

**Cenário:** `pixelneko_stairwell`

- *Maya +2*
- narrator "A Maya está sentada no meio da escada, com a cabeça encostada no corrimão. Escutando."
- maya (neutral) "Sente. Vem alguém. Cansado ou triste?"
- narrator "Passos lá embaixo. Arrastados, com pausa no patamar."
- mc "Triste."
- maya "Ele parou para trocar a sacola de mão. Cansado. Quem está triste não troca de mão."
- narrator "Passam mais dois. Erro um, acerto um. O terceiro sobe no ritmo certinho, sem parar, sem barulho. Passa pela nossa porta e continua."
- mc "Esse tava ótimo. Nem ofegou."
- narrator "A Maya não diz se eu acertei."
- maya (neutral) "Quem está cansado faz barulho. Você já reparou no que faz quem está triste?"
- mc "O quê?"
- maya (sad) "Sobe."
- narrator "Ficamos ouvindo. Lá em cima, a porta do terraço abre e fecha com muito cuidado."
