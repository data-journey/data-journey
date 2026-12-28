# 1.1 · Bom dia, VISITOR (diálogo completo)

**Situação:** amostra, versão 2, para o criador aprovar o ritmo, a quantidade de diálogo e o jeito de perguntar. Segue `ch01.md`, episódio 1.1. A análise e as contagens estão em `review.md`.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única. Nada aqui paga pontos.

---

## Cena 1 · Três metros

**Segunda, 8h44. Lobby.**

- narrator "Oito e quarenta e quatro. O prédio ainda está bocejando. Metade das luzes acesa, a outra metade pensando no assunto."
- narrator "No chão do lobby tem um semicírculo de fita isolante em volta da cafeteira. Uma etiqueta diz: `3 m`."
- narrator "Alguém mediu três metros exatos.{w=0.4} Alguém usou uma régua pensando em mim."

**Se `ch00_first_impression` = café**
- mc "Eu ofereci café uma vez. Uma."

**Nos outros casos**
- mc "Eu nem encostei nela. A gente só trocou olhares."

- narrator "Encosto a ponta do tênis na fita. Do lado de dentro, a Lia enche um copo devagar, como quem dá mamadeira pra uma onça."
- lia (grin) "Shhh. Ela acordou agora. Se você falar alto, sai descafeinado."
- mc "Isso é possível?"
- lia (neutral) "Aconteceu com o Bento. Ele nunca mais foi o mesmo."

**Se `ch00_farewell` = Lia**
- lia (excited) "E você VEIO! Eu tinha apostado comigo mesma! Ganhei! Perdi também, mas foco no ganhei!"

**Se `ch00_farewell` = Yara**
- lia (grin) "Dormiu bem? Soube que a chefe falou mais de duas frases com você ontem. Seguidas!"
- mc "Como você soube?"
- lia "O ar-condicionado me contou."

**Se `ch00_farewell` = as duas**
- lia (excited) "Sobrevivente! Dormiu? Eu não! Vamos nessa!"

- narrator "Ela estica o braço por cima da fita. O café atravessa a fronteira. Eu, não."
- mc "Obrigado. Cadê a aula?"
- narrator "Ela aponta com o queixo. A aula é um banquinho de plástico, com um notebook em cima e um calço de guardanapo."
- mc "Não era melhor na copa?"
- lia (neutral) "Copa tem testemunha."

### RESPONDER · Quinze minutos até a Yara chegar
1. **"Me ensina a parecer que eu sei."**
   - lia (grin) "Fácil! Franze a testa e fala 'estranho, ontem funcionava'."
   - mc "Só isso?"
   - lia "Eu tô nessa há anos!"
2. **"Me ensina de verdade. Do zero."**
   - narrator "Ela para com o copo no ar."
   - lia (neutral) "...Do zero eu sei. Do zero é onde eu moro."
   - lia (grin) "Senta! Tem um banquinho só, então senta no espírito!"
3. **"Tô com medo de quebrar alguma coisa."**
   - lia (neutral) "Você não quebra. Você só descobre onde já tava rachado."
   - mc "E se for caro?"
   - lia (grin) "Aí a gente chama de teste!"

---

## Cena 2 · Visitante

- narrator "Abro o notebook. Ele acende, pensa e me cumprimenta."
- tela `Good morning, VISITOR`
- narrator "Rio um segundo atrasado."
- mc "Ele me chamou de visitante."
- lia (neutral) "Ele chama todo mundo assim. Chamou a moça do RH. Ela trabalha aqui desde a fundação."
- narrator "O crachá no meu peito também diz provisório. Pelo menos os dois combinaram a versão."
- mc "Então ele não errou."
- lia (panic) "Errou SIM! Você tem nome! Seu nome só não tá guardado em lugar nenhum ainda!"

### PERGUNTAR · À Lia, antes de digitar
- **"Antes de tudo: o que é Python?"**
  - lia (explaining) "É dar ordem pro computador por escrito! Ele lê de cima pra baixo e faz igualzinho ao que você escreveu!"
  - mc "E não ao que eu quis dizer?"
  - lia (panic) "Nunca! É a maior dor da minha vida!"
  - → abre **"E ele responde como?"**
    - lia (explaining) "Com `print`! É a boca do programa! O que você puser ali, ele fala na tela!"
    - lia (neutral) "Na tela. Eu esperei vinte minutos do lado da impressora. Pra você não precisar."
- **"Como assim, guardar um nome?"**
  - lia (explaining) "Variável é etiqueta em pote! Você escreve o nome no pote e ninguém come o seu iogurte!"
  - mc "Funciona?"
  - lia (grin) "Comem. Mas aí é crime!"
  - → abre **"E se eu trocar o que tem no pote?"**
    - lia (excited) "Pode! A etiqueta fica, o recheio muda! Hoje iogurte, amanhã pudim!"
    - lia (neutral) "...Bate uma culpa. Mas pode."
  - → abre **"Pra que servem as aspas?"**
    - lia (explaining) "Com aspas é texto. Sem aspas, o Python acha que é a etiqueta de um pote e sai procurando!"
    - lia (grin) "Se não achar, ele grita. Mas isso é a aula das duas da tarde!"
- **"Como é trabalhar com a Yara?"**
  - lia (neutral) "Sabe chefão que não tem segunda fase? A primeira já é a segunda."
  - narrator "Ela olha pra porta. Depois pro teto. Depois pro copo."
  - lia (grin) "Mas ela lê tudo o que eu escrevo. Ninguém lia antes."
  - → abre **"E isso é bom?"**
    - lia (neutral) "É ótimo!"
    - narrator "Demorou um segundo a mais do que uma resposta da Lia costuma demorar."
- **"E você? O que faz quando não tá salvando visitante?"**
  - lia (excited) "Jogo Starlight! Eu saio do jogo às seis e entro no jogo às seis e dez!"
  - mc "Então a gente já pode ter caído na mesma raid."
  - lia (grin) "Se alguém te curou sem querer, mirando no chefe, fui eu!"
- **"E o tal do Ctrl+V?"** *(só se `ch00_lia_reply` = curioso)*
  - lia (panic) "Olha a hora! Oito e cinquenta! Como o tempo voa quando a gente muda de assunto!"
  - mc "Você olhou pro pulso. Você não usa relógio."
  - lia "É mental!"
- **[Vamos digitar]**

- lia (excited) "Agora a melhor parte! Faz ele falar! Escreve `print`, abre parêntese, aspas, e o que você quiser!"
- narrator "O cursor pisca. Está esperando. É muita pressão pra um risquinho."

### RESPONDER · O primeiro `print` da vida
1. **"Hello, PixelNeko"**
   - tela `Hello, PixelNeko`
   - lia (grin) "Clássico! O prédio não respondeu, mas ele é tímido!"
   - mc "Ele obedeceu. Uma máquina me obedeceu."
2. **"Starlight Dragon is Light"**
   - tela `Starlight Dragon is Light`
   - lia (excited) "Isso! Agora é oficial! Tá na tela, é lei!"
   - mc "O fórum discute isso há meses. Eu resolvi em uma linha."
3. **"help"**
   - tela `help`
   - lia (neutral) "Sincero. Eu começo o dia assim também."
   - mc "E alguém responde?"
   - lia (grin) "Hoje respondeu!"

- lia (explaining) "Agora o de verdade. Bota o seu nome num pote. O pote chama `player_name`. E manda ele falar o pote, não o visitante!"
- narrator "Oito e cinquenta e dois. Digito com dois dedos. Um deles é corajoso."

**→ Guia Mangá: variável e texto. → DESAFIO A.**

- narrator "Aperto Enter e fecho um olho."
- tela `Good morning, [player_name]`
- narrator "A máquina não perguntou se eu sou daqui.{w=0.4} Ela só leu o que eu escrevi."
- narrator "Tiro uma foto da tela. Percebo que quem tira foto é turista. Guardo o celular.{w=0.5} Pego de novo."
- lia (neutral) "A minha primeira saiu com o meu nome errado. Eu guardei mesmo assim."

### RESPONDER · A foto
1. **"Errado como?"**
   - lia (grin) "'Lai'! Fui Lai por dois dias!"
   - lia (neutral) "A Lai era mais organizada."
2. **"Tira uma comigo?"**
   - lia (excited) "Vem! Encolhe! Não encosta na fita!"
   - narrator "Na foto saem meia Lia, meia testa minha e, bem no meio, o bico da cafeteira. Ela saiu melhor que a gente."
   - lia (neutral) "Manda pra mim? ...É pra conferir a resolução."
3. **"Vou mandar pra minha mãe."**
   - mc "Ela já respondeu: 'lindo filho. que é isso'."
   - lia (excited) "Fala que é Python!"
   - mc "Agora ela perguntou se morde."

---

## Cena 3 · Nove em ponto

- narrator "O relógio da recepção vira para nove horas. A porta abre no mesmo instante. Não sei qual dos dois obedeceu ao outro."
- lia (panic) "A gente nunca se viu. O café veio sozinho."
- yara (neutral) "Bom dia. O café veio sozinho?"
- narrator "A Lia olha para o café como se ele tivesse confessado."
- yara (smug) "Muito perto da borda. Nota quatro."
- mc "O código?"
- yara "O copo."
- narrator "Ela afasta o copo dois dedos com a ponta da caneta. Depois aponta para cima. No canto do teto, uma câmera pisca uma luzinha vermelha."

### RESPONDER · "Você viu tudo pela câmera?"
1. **"Desde quando?"**
   - yara "Desde o elevador. Você ensaiou o bom-dia."
   - mc "...Qual versão ficou melhor?"
   - yara "A terceira. Você usou a primeira."
2. **"Viu a parte em que deu certo?"**
   - yara "Quatro segundos. Eu contei."
   - narrator "Ela contou.{w=0.4} Vou pensar nisso até o almoço."
3. **"Então você viu a Lia ajudando."**
   - yara (neutral) "Vi. Ela explicou variável com iogurte."
   - lia (panic) "É didático!"
   - yara "Eu não disse que estava errado."
   - narrator "A Lia abre a boca. Não sai nada. Ela põe café dentro."

**Se ele imprimiu "Starlight Dragon is Light"**
- yara (smug) "Aliás. A frase do dragão ficou registrada em log. Infelizmente."

- yara (neutral) "Até sexta é teste. Sexta sai contrato."
- mc "Ou?"
- yara "Ou não sai."

### RESPONDER · Cinco dias
1. **"Cinco dias te vendo às nove? Fechado."**
   - narrator "A Yara procura alguma coisa na prancheta. A prancheta está vazia."
   - yara "...Nove em ponto. Não é um passeio."
   - lia (grin) "Oito e quarenta e cinco comigo, hein! Eu cheguei primeiro!"
2. **"E se até sexta eu ainda não souber nada?"**
   - yara "São nove e três de segunda. Você já digitou."
   - lia (excited) "Com dois dedos! Os dois foram ótimos!"
3. **"O copo tirou quatro. Quanto eu preciso?"**
   - yara (smug) "Cinco."
   - lia (excited) "Dá! É só ficar longe da borda!"

- yara "Uma regra. Travou dez minutos, chama. Travou uma hora, foi teimosia."
- yara (explaining) "Você ensinou a máquina a dizer um nome. O seu. Agora faz isso pra quem não é você."
- narrator "Ela vira a tela. É a mensagem que todo jogador novo recebe. Está lá, igual para todos: `Welcome, player!`"
- mc "Eu recebi essa. No beta. Achei fria."
- yara "Abriu chamado?"
- mc "Abri reclamação."
- yara (smug) "Eu li. Tinha rima."

### PERGUNTAR · À Yara, sobre a mensagem
- **"Quem recebe isso?"**
  - yara (explaining) "Toda conta nova. O serviço de boas-vindas manda a mensagem e um bônus de gemas."
  - mc "O meu bônus durou dois minutos."
  - yara "Todo mundo gasta."
  - → abre **"Ele manda pra qualquer um?"**
    - yara (neutral) "Pra qualquer conta nova. É pra isso que ele existe."
    - narrator "Ela responde olhando para outra janela, uma cheia de números. Fecha antes de eu ler."
- **"E se eu errar com jogador de verdade?"**
  - yara "Não vai. Primeiro sai pra três contas de teste. Se as três vierem certas, eu libero."
  - mc "E se vierem erradas?"
  - yara (smug) "Três contas de teste vão ficar muito magoadas."
- **"Eu não posso escrever o nome de cada um?"**
  - yara "Pode. Começa agora, termina quando o jogo fechar."
  - lia (explaining) "Você escreve a frase uma vez só e deixa um buraco no lugar do nome! Aí cada um cai no seu buraco!"
  - yara (neutral) "...A frase tem um `f` na frente. Usa chaves no buraco. Ninguém cai."
- **"E se eu tiver vergonha de chamar?"**
  - yara "Chama com vergonha."
  - mc "Você chamava, no começo?"
  - yara (neutral) "Digita, [player_name]."
- **[Pode deixar comigo]**

- narrator "Ela tira a cadeira do caminho da Lia e a gira pra mim. Tem rodinhas. É a primeira coisa aqui dentro que vem na minha direção."
- yara "Uma frase só. Um lugar vago pro nome. Nove e seis, digita."

**→ Guia Mangá: f-string. → DESAFIO B.**

- tela `Welcome, Test_01!`
- tela `Welcome, Test_02!`
- tela `Welcome, Capivara!`
- mc "Quem é Capivara?"
- lia (grin) "Uma conta de teste muito querida."
- yara (smug) "Três certas. Manda pra todos."
- mc "Todos... todos?"
- lia (excited) "Todos os novos! Pode mandar! O serviço de boas-vindas é um amor, nunca disse não pra ninguém!"

### RESPONDER · O dedo em cima do Enter
1. **Apertar de uma vez.**
   - narrator "Aperto antes que o medo termine de subir a escada."
   - yara "Rápido. Conferiu?"
   - mc "Com você olhando, eu conferi até o batimento."
2. **"Confere comigo?"**
   - narrator "A Yara chega perto da tela. Lê a linha inteira. É uma linha. Ela lê duas vezes."
   - yara (neutral) "...Manda."
3. **"Aperta comigo, Lia."**
   - lia (excited) "No três! Um—{w=0.2}{nw}"
   - narrator "Ela aperta no um."
   - lia (grin) "Eu fico ansiosa!"

---

## Cena 4 · A fila

- narrator "No canto da tela, um contador começa a subir. Dez. Cinquenta. Duzentos."
- mc "Isso tudo é gente recebendo o próprio nome?"
- lia (excited) "Pelo seu código! Sente o PODER!"
- narrator "Quatrocentos. Setecentos. A Lia para de comemorar pra respirar. O contador, não."
- mc "Quantos jogadores novos entraram desde ontem?"
- narrator "A Yara demora. Ela nunca demora."
- yara (neutral) "...Mais do que eu esperava."

### PERGUNTAR · Às duas, na frente do contador
- **"Isso é bom, né?"**
  - yara "Devia ser."
  - narrator "A Lia abre um pacote de bolacha bem devagar, pra não fazer barulho em cima do 'devia'."
- **"Quanto você esperava?"**
  - yara "Numa segunda? Um terço disso."
  - lia (grin) "O fim de semana foi animado, ué!"
  - → abre **"Dá pra saber quem são?"**
    - yara "Eu sei quantos. Quem, ainda não."
    - narrator "Ela anota o número num papel. Tem quatro monitores na sala dela, e ela anota num papel."
- **"Como ele conta sozinho?"**
  - lia (explaining) "Saiu uma mensagem, soma um! É o placar do auto-battle de ontem!"
  - yara "Sem zerar a cada round. Alguém aprendeu."
- **"Yara, você dormiu?"**
  - yara "Ficou fora do escopo."
  - narrator "A Lia empurra o próprio copo pra perto dela. A Yara bebe sem ver de quem é."
- **[Ficar olhando o número]**

- narrator "Olhamos os três. Ninguém me manda sair. O contador passa de mil."
- narrator "O NekoSlack apita. Minha conta de visitante sumiu. No lugar dela tem um nome. O meu."

**NekoSlack · `#geral`**
- Bento "Temos gente nova! 🎉 Bem-vindo, VISITOR! 🚀"

### RESPONDER · No `#geral`, na frente da empresa inteira
1. **"Oi! É [player_name]. Consertei hoje cedo."**
   - Bento "Adorei! Que nome diferente era aquele! 😄"
   - lia (grin) "Ele quis dizer 'bem-vindo'. Eu acho."
2. **"Obrigado! Feliz de estar aqui!"**
   - Bento "A gente também, VISITOR! 💛"
   - lia (neutral) "Ele digita com o polegar e com o coração. Com o olho, nunca."
3. **"Obrigado! Ass.: ex-VISITOR"**
   - narrator "A Lia reage com um gatinho. A Yara reage com um ponto."
   - mc "Dá pra reagir com um ponto?"
   - lia (neutral) "Só ela consegue."

---

## Tempo livre · Dez minutos até a próxima tarefa

*O jogador escolhe um dos dois lugares.*

### Lobby, com a Lia
- lia (neutral) "Vem. Vou te ensinar a negociar com ela. De longe."
- lia (explaining) "Regra um: elogia. Regra dois: nunca fala a palavra 'cápsula' perto dela."

**PERGUNTAR**
- **"Quem pôs a fita?"**
  - lia (grin) "Eu colei. A Yara mediu. Ela refez duas vezes."
  - mc "Três metros até qual parte de mim?"
  - lia "Ela usou o nariz!"
- **"Um dia eu vou poder usar?"**
  - lia (neutral) "Tem um caminho. É longo. Passa por uma xícara."
- **"E se amanhã eu esquecer tudo?"**
  - lia (grin) "Vai esquecer! Eu esqueço as aspas toda semana!"
  - mc "E faz o quê?"
  - lia (neutral) "Erro, leio o grito e ponho as aspas. Ninguém decora. A gente só volta mais rápido."
- **"Por que você chegou cedo por mim?"**
  - narrator "Ela mexe num adesivo solto do notebook."
  - lia (neutral) "No meu primeiro dia, eu fiquei uma hora parada nessa porta. Ninguém vinha."
  - lia (grin) "Aí eu fiz amizade com a cafeteira!"
  - → abre **"Amanhã eu chego cedo por você."**
    - narrator "Ela ri dentro do copo. É a primeira risada dela hoje que não faz barulho."
    - lia (neutral) "...Bebe, que esfria."
- **[Voltar]**

### Corredor, com a Yara
- narrator "Ela anda rápido. Conversar com a Yara é um esporte."
- yara (neutral) "Tem uma pergunta. Dá pra ouvir daqui."

**PERGUNTAR**
- **"Fui bem?"**
  - yara "Funcionou."
  - mc "Isso é um sim?"
  - yara (smug) "É um fato. Sim é outra coisa."
- **"Variável e f-string são a mesma coisa?"**
  - yara (explaining) "Não. Uma guarda o nome. A outra põe o nome na frase."
  - mc "Só isso?"
  - yara "Posso enrolar, se você preferir."
- **"A outra metade da queda. O que é?"**
  - narrator "O passo dela falha. Meio degrau, num corredor sem escada."
  - yara (neutral) "Não sei."
  - yara "Quando eu souber, vira relatório. Até lá você não ouviu."
- **"Você leu mesmo a minha reclamação do beta?"**
  - yara "Essa e as três do chapéu. A segunda tem argumento."
  - narrator "Ela anda mais rápido. Eu quase corro."
- **"Você sorriu. Na hora do 'três certas'."**
  - yara (blush) "Era o brilho da tela."
  - mc "Tela sorri?"
  - yara "Aquela, sim. Próxima pergunta."
- **[Voltar]**

---

## Gancho

- narrator "Chega a primeira resposta de um jogador. Meu primeiro leitor. Eu me ajeito na cadeira."
- tela `por que vocês estão GRITANDO meu nome?`
- narrator "Olho a mensagem que saiu pra essa pessoa."
- tela `Welcome,    LuNaStArR   !`
- mc "Lia."
- lia (panic) "Vi."
- mc "A Yara viu?"
- narrator "Atrás de nós, alguém afasta um copo da borda da mesa."
