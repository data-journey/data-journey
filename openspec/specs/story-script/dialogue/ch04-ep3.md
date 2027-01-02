# 4.3 · Cinquenta e dois mil (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch04.md`, episódio 4.3.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** nenhuma escolha paga.
**Quando:** quarta, das 10h às 21h; gancho às 23h40.
**Tom:** comédia até a soma. Da leitura do total ao fim da cena 3, sem piada. A cafeteira devolve o ar.

---

## Cena 1 · Uma coisa maluca

**Cenário:** `pixelneko_meeting_room`

- narrator "Quarta, dez da manhã. Os celulares vibram na mesa da sala de reunião, um atrás do outro."

**NekoSlack:** `general`

- bento (chat) "Pensei numa coisa maluca: e se a gente desse DEZ GIROS GRÁTIS? 🎁"
- narrator "Silêncio. As quatro levantam a cabeça. As quatro olham pra mim."
- narrator "Dez giros grátis. Correio de todo mundo. Moleza de arrumar. Eu conheço essa frase. Eu conheço o idiota que falou essa frase."
- narrator "Quatro semanas. Sinto vontade de pedir desculpa à Yara, ao servidor e ao cartão de crédito dela."

### RESPONDER

1. **"Tenho experiência com essa ideia."**
   - mc (chat) "Bento, tenho experiência com essa ideia."
   - bento (chat) "Que bom! Foi um sucesso? 🎉"
   - yara (smug) "Conta pra ele. Foi um sucesso?"
2. **"Quem paga o servidor?"**
   - mc (chat) "E quem paga o servidor?"
   - narrator "A Yara começa a tossir. Vira pra parede. Os ombros dela tossem muito."
   - lia (grin) "Ela tá RINDO! Ela tá rindo pela parede!"
3. **"Ficar quieto."** *(ação, não vira mensagem)*
   - narrator "Ponho o celular na mesa, com a tela pra baixo. Cruzo os braços."
   - yara (smug) "Cresceu."
- yara (chat) "Hoje não, Bento."
- bento (chat) "Hoje não! Anotado! Então outro dia! 📝"
- narrator "Na parede, a capa da sexta. Duzentos mil jogadores, em dourado. Embaixo, um espaço vazio."
- maya (neutral) "Aqui entra a linha do crescimento. Quanto cada semana subiu sobre a anterior."
- mc "Eu tenho o total de cada semana. Uma embaixo da outra."
- maya "E como uma semana sabe o que houve na outra?"
- narrator "Olho a tabela. Cada linha só sabe de si. Parece gente no elevador."
- yara (explaining) "Manda ela olhar pra trás."

**→ Guia Mangá: `lag`**

**→ Desafio A · `LAG`** *(cada semana ao lado da anterior)*

- narrator "Cada semana ganhou uma vizinha. A diferença aparece na terceira coluna."
- narrator "Sobe um pouco. Desce um pouco. Sobe. Aí dá um salto. Anda reto. Outro salto, do mesmo tamanho."
- maya (neutral) "Você também está vendo uma escada?"
- mc "Tô. E eu já vi essa escada."
- narrator "Ponho as madrugadas da Feirinha do lado. Os saltos caem em cima delas. Todos."
- lia (neutral) "Então o crescimento bonito..."
- yara (neutral) "Era entrega."
- narrator "A Maya olha o espaço vazio da capa. Ela ia pôr uma seta ali. Pra cima."

## Cena 2 · Com a outra mão

- mc "Tá. A linha tem degrau. Mas o total continua, né? Duzentas mil. A Yara falou isso no meu primeiro dia."
- narrator "'Isso numa mochila. A gente tem duzentas mil.' Eu olhei pros meus dedos. Eram dez."
- narrator "A Yara põe a mão no bolso da jaqueta. Acha um papel. Abre em cima da mesa."
- tela `refazer o total`

### PERGUNTAR · Íris e Yara, antes de somar (saída: "Somar tudo de novo")

- **"Por que a primeira semana ficou em branco?"**
  - iris (explaining) "Ela olhou para trás e não havia ninguém. Em branco. Não é zero."
  - mc "Igual à caixa lacrada."
  - iris (happy) "Ela ficaria contente de ser lembrada."
- **"O `LAG` olha pra trás de quê?"**
  - yara (explaining) "Da ordem que você der. Por data, vem a semana passada. Sem ordem, vem qualquer uma."
  - mc "E dá pra olhar pra frente, como quem caça spoiler de banner?"
  - yara (neutral) "Dá. Outro dia. Uma notícia ruim por vez."
- **"Esses degraus são normais?"**
  - yara (neutral) "Gente chega em bando no sábado e some na segunda. Faz barriga. Faz buraco."
  - iris (neutral) "Estes têm todos a mesma altura. Medi com a régua. Depois medi a régua."
  - narrator "A Yara cobre as semanas de bot com a mão. O que sobra é torto, irregular e muito menor."
- **"Yara, de quando é esse papel?"**
  - yara (neutral) "Terça passada."
  - narrator "Tem dobra, tem café e tem uma lista de compras por cima. 'Refazer o total' ficou espremido entre pilha e detergente."
  - yara "Eu ia fazer na quarta."
  - narrator "Na quarta passada eu bloqueei trinta e uma pessoas. Ela não diz isso. Eu também não."

- yara (explaining) "Do começo do jogo até hoje. Cada semana somada em cima das anteriores. Duas vezes: com tudo, e só com gente."
- maya (neutral) "O que você espera encontrar?"
- mc "Duzentas mil. Um pouquinho menos. Umas cento e noventa."
- narrator "Falo isso com a voz de quem está negociando."
- lia (neutral) "Vai dar. Eu fecho o olho e torço."

**→ Guia Mangá: `running_sum`**

**→ Desafio B · soma acumulada** *(o total desde o começo, com bots e sem bots)*

- narrator "Conto as linhas antes. Conto as linhas depois. Iguais."
- narrator "Aí eu leio."
- tela `all accounts: 200000`
- mc "Duzentas mil! Tá vendo? Fech—"
- tela `people: 148000`
- narrator "..."
- mc "Cento e quarenta e oito mil."
- narrator "Ninguém se mexe. Dá pra ouvir a televisão ligada."
- yara (neutral) "Sai. Deixa eu."
- narrator "Ela faz do zero, com a própria letra. Não olha pra minha. Leva seis minutos."
- tela `people: 148000`
- lia (sad) "Refaz com a outra mão!"
- narrator "A Yara põe a mão esquerda no teclado. Refaz."
- tela `people: 148000`
- narrator "A Íris não olha pra tela. Está com uma folha quadriculada, somando a lápis. Apaga uma vez. Chega embaixo."
- iris (sad) "Primeiro: são cento e quarenta e oito mil. Segundo: eu queria estar errada. Terceiro: não estou."
- narrator "Faço a conta que falta. Duzentos menos cento e quarenta e oito. Essa dá pra fazer na mão."
- mc "Cinquenta e duas mil contas."
- mc "Dá pra lotar um servidor inteiro com gente que não existe."
- narrator "Na primeira sexta, eu contei quarenta mil numa semana. O Bento chamou de semana fraca."
- narrator "Não era fraca. Era o jogo inteiro, visto por uma fresta."
- lia (neutral) "Quem sabe disso?"
- yara (neutral) "Agora, nós cinco."

## Cena 3 · Tamanho oito

- narrator "Cinco. Conto outra vez. A quinta está em pé, na ponta da mesa. Faz tempo que ela não pergunta nada."
- narrator "A Maya abre um arquivo antigo. 'Relatório aos investidores.' O gráfico é lindo. Azul, limpo, uma seta pra cima."
- narrator "Ela desce a página. Aproxima. Aproxima mais. Embaixo de tudo tem um risquinho cinza. São letras."
- tela `contas, não pessoas`
- mc "Quem fez esse relatório?"
- narrator "Ela põe a mão aberta em cima da página, do lado do gráfico."
- maya (sad) "Eu."
- narrator "Sem pergunta. É a primeira fala dela que não tem uma por perto."
- maya "Eu escrevi. Só não escrevi de um tamanho que alguém lesse."

### RESPONDER

1. **"Você avisou."**
   - maya (sad) "Em tamanho oito."
   - narrator "Ela diz do mesmo jeito que diria a temperatura. Mas a mão não sai da folha."
2. **"Por que tão pequeno?"**
   - maya (neutral) "Notas de rodapé têm, em média, oito pontos. O mais comum é..."
   - narrator "Ela para. Olha a própria frase, parada no ar."
   - maya (sad) "Não. Não foi pela média."
3. **"Sentar ao lado dela."** *(ação, não vira mensagem)*
   - narrator "Puxo uma cadeira. A ponta da mesa é estreita. Meu cotovelo encosta na página."
   - narrator "Leio as três palavras com ela. Demoro o tempo que elas pediam."
- iris (neutral) "A nota estava correta."
- maya (sad) "Estava."
- narrator "Nenhuma das duas acha que isso ajuda."
- lia (neutral) "E o Bento? O Bento acha que são duzentas mil. Ele fala 'duzentas mil' como quem fala nome de filho."

### RESPONDER

1. **"Eu conto. Já dei notícia ruim pra ele."**
   - yara (neutral) "Sozinho, não. Você soma bem e respira mal."
   - lia (neutral) "Eu fico do lado da caixa de som. Se ele chorar, eu abaixo o volume."
2. **"E se a gente mandar por escrito?"**
   - maya (sad) "Em que tamanho de letra?"
   - narrator "Ninguém ri. Acho que nem ela sabe se era piada."
   - mc "...Falando, então."
3. **"Quem viu primeiro?"**
   - iris (neutral) "Primeiro: eu, no papel. Segundo: a Yara, na tela. Terceiro: você, em voz alta. Foi no mesmo minuto."
   - lia (neutral) "Eu tava de olho fechado, torcendo. Conta?"
   - yara (neutral) "Conta."
- yara (neutral) "Amanhã, nove em ponto. O Bento ouve da gente."
- narrator "Ela diz isso pra porta. A porta está fechada. Ela continua olhando."

## Cena 4 · Um botão

**Cenário:** `pixelneko_meeting_room_night`

- narrator "Sete e quarenta da noite. Somamos de novo. De trás pra frente. Por país. Por dia da semana. Ele não muda."

**NekoSlack:** `zeca`

- zeca (chat) "guilda as 20h? vc falou quarta"

### RESPONDER

1. **"Hoje não dá. Tá feio aqui."**
   - zeca (chat) "feio tipo servidor ou feio tipo gente"
   - mc (chat) "Ainda não sei."
   - zeca (chat) "blz. pelo menos vc avisou"
2. **"Chego 20h30."**
   - narrator "Entro às 20h30, pelo celular, embaixo da mesa. Morro às 20h34."
   - zeca (chat) "4 min"
   - zeca (chat) "mas veio"
3. **"Você me deve uma poção. Desconta a falta."**
   - zeca (chat) "isso é chantagem"
   - narrator "Digitando. Parou. Digitando."
   - zeca (chat) "descontado. agora eu nao devo nada e vc deve quarta q vem"
- narrator "Em algum lugar entre os cento e quarenta e oito mil tem um ZecaPudim. Um só. Eu conferi."
- narrator "Nove da noite. Uma mão me puxa pela manga."
- lia (neutral) "Vem. Não pergunta."

**Cenário:** `pixelneko_break_room_dim`

- narrator "A copa está no escuro. A cafeteira cromada brilha sozinha no fundo, como item lendário em pedestal."
- narrator "A Lia passa por cima da fita dos dois metros. Para. Estende a mão pra mim."
- mc "Eu só posso segurar a xícara."
- lia (neutral) "Hoje foi um dia ruim. Em dia ruim, a pessoa aperta um botão."
- mc "A Yara sabe disso?"
- lia "A Yara mandou eu não contar que ela sabe."
- narrator "Cruzo a fita. De perto, a cafeteira tem onze botões. A Lia cobre dez com as mãos e os cotovelos. Descobre um."
- lia (explaining) "Este. Um. Uma vez. Antes, diz umas palavras. Ela é das antigas."

### RESPONDER

1. **"Eu venho em paz."**
   - narrator "A cafeteira solta um fio de vapor. Não sei se é um aceite ou a segunda fase do chefão."
   - lia (neutral) "Ela te cheirou. Agora vai, com o dedo menos ansioso."
   - mc "Qual é?"
   - lia (grin) "Nenhum. Vai o mindinho!"
   - narrator "Vai o mindinho. Clica."
2. **"Dedico este botão à minha professora."**
   - narrator "A Lia segura a tampa da cafeteira com as duas mãos. A tampa não estava caindo."
   - lia (blush) "Já me dedicaram um bug. Botão é a primeira vez."
   - lia (grin) "Aperta logo, que ela tá ficando com ciúme!"
   - narrator "Aperto. Clica."
3. **"Apertar sem dizer nada."** *(ação, não vira mensagem)*
   - narrator "Encosto. Clica. Quatro semanas de fita no chão por causa de um clique."
   - lia (neutral) "...Nem tremeu. Ontem mesmo ele ficava atrás da fita."
   - narrator "Ela enxuga uma lágrima que não existe com um guardanapo que existe."
- narrator "A máquina respira. Estala. Um fio transparente cai no copo."
- mc "É água."
- lia (neutral) "Quente."
- mc "Eu esperei quatro semanas e invoquei água."
- lia (blush) "Você apertou lindo. Era o botão da água, mas você apertou LINDO."
- narrator "Ela fica olhando o copo encher. Depois empurra ele pra mim, com as costas da mão."
- lia (neutral) "Leva pra Maya. Ela não comeu nada hoje. Ficou olhando o cardápio."

**Cenário:** `pixelneko_meeting_room_night`

- narrator "A Maya está do mesmo jeito. Ponho o copo na frente dela. Ela segura com as duas mãos e não bebe."

### PERGUNTAR · Maya, com o copo d'água (saída: "Ficar ali do lado")

- **"Uma soma que só cresce esconde o quê?"**
  - maya (explaining) "A semana ruim. Ela entra, soma pouquinho, e a linha sobe do mesmo jeito."
  - mc "É nível de conta, então. Só sobe, mesmo na semana em que eu jogo mal."
  - maya (sad) "Por isso ficou tão bem na capa."
- **"O que você sentiu quando escreveu a nota?"**
  - maya (neutral) "Oito em cada dez leitores não chegam ao rodapé."
  - narrator "Espero. Ela gira o copo meia volta."
  - maya (sad) "...Alívio. Estava escrito. Ninguém podia dizer que eu não avisei."
  - narrator "Ela olha pra palavra como se outra pessoa a tivesse esquecido em cima da mesa."
- **"O Bento sabe?"**
  - maya (neutral) "Do rodapé? Ele elogiou as cores."
  - mc "E do número?"
  - maya "Ainda não. Amanhã ele acorda com duzentos mil. A que horas se tira isso de alguém?"
- **"Quer que eu troque essa água?"**
  - maya (neutral) "Ela já está na temperatura da sala. Foi a única aqui que conseguiu."
  - mc "Eu busco outra. Agora eu tenho prática. É um botão."
  - narrator "Ela quase sorri. Lá da copa, a Lia avisa que era um botão por noite."

- narrator "Ela segura o copo até ele parar de soltar fumaça. Depois continua segurando."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_lobby_night`

- narrator "Onze e quarenta. O lobby está apagado. O telão, não."
- tela `200 MIL`
- narrator "Letras enormes. O chão inteiro fica dourado. Eu atravesso em cima do número."
- narrator "No meu primeiro dia, eu parei aqui e dei um palpite. Alto. Com gente ouvindo."
- narrator "Hoje eu sei a resposta certa e estou falando baixo."
- narrator "O elevador chega. Não entro ainda."
- mc "{i}(Como é que se conta isso pro homem mais otimista do prédio?){/i}"

### Tempo livre · Sala de servidores, com a Yara

**Cenário:** `pixelneko_server_room`

- narrator "A Yara está em pé, com o notebook apoiado no rack. Somando."
- mc "De novo?"
- yara (neutral) "Podia ter mudado."
- narrator "Não mudou. Ela fecha. Abre. Começa pela última semana desta vez."
- mc "O papel tava no seu bolso desde a semana passada."
- yara (sad) "Estava."
- narrator "Ela para numa linha qualquer, que não tem nada de errado."
- yara "Eu passo por aquele telão todo dia. Duas vezes."
- narrator "Fico encostado no rack do lado. O ar frio sobe pela minha calça. Ela soma até o fim, e eu conto as linhas com ela."
- yara (neutral) "Igual."
- mc "Igual."

### Tempo livre · Corredor, com a Íris e a Maya

**Cenário:** `pixelneko_corridor_night`

- narrator "No corredor de vidro, uma cadeira. A Íris está sentada nela, com as costas retas. A Maya está em pé, com a mão no encosto."
- narrator "Ninguém fala. Passo devagar, pra não pisar no silêncio."
- narrator "Um minuto depois, a Íris se levanta. A Maya se senta na beirada. Agora é a Íris quem segura o encosto."
- iris (neutral) "É a sua vez."
- maya (neutral) "De quê?"
- iris "Ainda não estabelecemos."
- narrator "Na parede, a folha comprida com a linha azul. Alguém dobrou a ponta onde ela subia."
- maya (sad) "Você teria lido o rodapé?"
- iris (neutral) "Eu começo por ele."
- narrator "A Maya fica mais um minuto. Levanta. Devolve o lugar, com o assento ainda morno."
