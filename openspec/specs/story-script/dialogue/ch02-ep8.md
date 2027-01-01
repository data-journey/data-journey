# 2.8 · Pizza quente (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch02.md`, episódio 2.8.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** nenhuma escolha paga pontos.
**Quando:** quinta, das 23h às 3h30; o gancho é na sexta, às 9h.

---

## Cena 1 · Y.

**Cenário:** `pixelneko_corridor_night`

- narrator "Quinta, onze da noite. Dentro do elevador tem um entregador. Dentro da caixa dele tem uma pizza."
- narrator "Está paga. No nome de 'Y.'. A nota tem uma observação."
- tela `metade sem azeitona, a Lia separa e suja a mesa`
- lia (panic) "Quem é Y.?! Como Y. sabe da mesa?!"
- narrator "O entregador também quer saber. Ninguém conta pra ele."

**Cenário:** `pixelneko_data_room_night`

- narrator "Ela abre a caixa em cima do teclado. Morde antes de eu achar os guardanapos."
- lia (panic) "Ai! Ai, ai, ai!"
- mc "Queimou?"
- narrator "Ela faz que sim, com os olhos cheios d'água. Não é de dor."
- lia (blush) "Tá quente."
- lia "Pizza quente às onze da noite! Eu nem sei programar nessas condições!"
- narrator "A gente come em pé. Lá embaixo, o prédio vai apagando andar por andar."
- narrator "Aí apaga o nosso."
- *imagem:* `lights_out`
- lia "É o sensor! Se ninguém se mexe por dez minutos, ele acha que a gente morreu!"
- narrator "Levanto um braço. Abano. A luz volta, desconfiada."
- lia (grin) "A gente reveza! Um digita, o outro acena pro teto!"
- narrator "Dez minutos depois, é a minha vez. A Lia exige originalidade."

### RESPONDER

1. **"Aceno de miss."**
   - lia (excited) "Cotovelo, cotovelo, punho, punho! Agora chora e agradece!"
   - mc "Obrigado. Dedico à tomada."
   - narrator "A luz fica. O júri aprovou."
2. **"Me concede esta dança?"**
   - narrator "Ela põe a mão na minha. Um giro. No segundo, pisa no meu pé e no cabo do monitor. A luz fica. A tela morre."
   - lia (panic) "SALVOU?!"
   - mc "Salvou. Eu acho. Não solta ainda."
   - lia (blush) "...É pelo arquivo, né?"
3. **"Invocação de dez giros."**
   - mc "Braço pro alto, pulo, grito e fé."
   - narrator "A lâmpada pisca duas vezes antes de decidir."
   - lia (grin) "Brilhou! É rara! É lâmpada, mas é rara!"

## Cena 2 · Suspeita

- narrator "Meia-noite. Trinta pedaços do script já voltaram pro lugar. O trigésimo primeiro é esquisito."
- narrator "São contas. Têm tudo o que um jogador tem: nome, dias, país. E têm mais. Sem nível. Nascidas às três da manhã. Zero dia de jogo."
- lia (neutral) "Fantasma! Vou chamar de fantasma!"
- mc "Fantasma já morreu. A gente não sabe nem se é culpado."
- mc "Suspeita?"
- narrator "Ela mastiga a palavra junto com a borda."
- mc "Suspeita não é culpada. É só alguém que a gente ainda não perguntou direito."
- lia "Suspeita ainda pode ser inocente."
- lia (grin) "Gostei! Eu também tô nessa categoria!"
- lia "Dez minutos até o próximo número. Pergunta!"

### PERGUNTAR (saída: "Voltar pro código")

- **"O que a ficha filha herda?"**
  - lia (explaining) "Tudo! Nome, data, o jeito de responder! Ela já nasce com a mochila da mãe cheia!"
  - mc "Já nasce equipada. Que inveja. E pode pôr coisa nova?"
  - lia (grin) "Tem que pôr! Se for pra ser igual, usa a mãe!"
- **"Pra que chamar o `super()`?"** (abre `alone`)
  - lia (explaining) "É ligar pra mãe antes de sair de casa! 'Mãe, já pôs meu nome? E a data?'"
  - mc "E se eu pular a ligação, como eu pulo tutorial?"
  - lia (neutral) "Sai com o bolso cheio de motivo e sem documento."
- **"Por que a filha não arruma tudo sozinha?"** (`alone`, só depois de aberta)
  - lia (explaining) "Porque a mãe já sabe! E se um dia ela mudar o jeito, muda num lugar só!"
  - mc "Sem cópia."
  - narrator "Ela para de mastigar. Depois faz que sim, bem devagar."
- **"Você sempre fica até tarde?"**
  - lia (grin) "Eu não fico! Eu só demoro pra ir!"
  - mc "E quem acena pra você?"
  - narrator "Ela olha pro sensor no teto."
  - lia (neutral) "Ninguém, ué. Eu programo no escuro."

- lia (explaining) "Então: a suspeita é um `Player` com um bilhete! A gente não copia o molde. A gente faz ela nascer dele!"

**→ Guia Mangá: `inheritance`**

**→ Desafio `ch02_suspect_account`**

## Cena 3 · A que está esfriando

**Cenário:** `pixelneko_data_room_night`

- *se `ch02_method` for `CH02_METHOD_PAPER`:*
- narrator "Eu desenhei a família no papel antes de digitar. `Player` em cima, `SuspectAccount` embaixo."
- lia (grin) "A Yara te contaminou! Tem até seta!"
- *se `ch02_method` for `CH02_METHOD_RUN`:*
- narrator "Eu rodei antes de pensar. Deu vermelho. Consertei. Rodei de novo."
- lia "Isso! Erra primeiro!"
- *se `ch02_method` for `CH02_METHOD_HALF`:*
- narrator "Metade da tampa da pizza tem regra, com seta. A outra metade tem molho."
- lia "É o nosso método! Meio Yara, meio eu!"
- narrator "Uma e doze. O celular vibra embaixo de um guardanapo."

**NekoSlack:** `yara`

- yara (chat) "A pizza chegou?"

### RESPONDER

1. **"Que pizza?"**
   - yara (chat) "A que está esfriando."
   - narrator "Olho pra porta. Olho embaixo da mesa. Não tem Yara em lugar nenhum."
   - yara (chat) "Come."
2. **"Obrigado, Y."**
   - narrator "O 'digitando' acende e apaga duas vezes."
   - yara (chat) "Não sei do que você está falando. Come."
3. **"A Lia separou as azeitonas e sujou a mesa."**
   - yara (chat) "Eu avisei."
   - narrator "A mensagem some da tela. Chega outra no lugar."
   - yara (chat) "Não sei do que você está falando. Come."

## Tempo livre

## Cena 4 · Sem documento

**Cenário:** `pixelneko_data_room_night`

- narrator "Duas da manhã. A Lia quer que o motivo entre junto, assim que a conta nasce. Ela escreve um `__init__` novo na filha."
- lia (panic) "Cadê o nome dela?! Ela tinha nome agora há pouco!"
- narrator "A conta agora tem um motivo. Não tem mais nome, nem dias. Só o motivo, sozinho no meio do nada."
- mc "A gente tirou o documento dela."
- lia (neutral) "Acusada sem nem saber quem é. Não. Aqui não."

**→ Guia Mangá: `super`**

**→ Desafio `ch02_call_mother`**

**Cenário:** `pixelneko_data_room_night`

- narrator "Duas e quarenta. Sobraram duas fatias, e nenhum dos dois quer ser quem começa o fim."

### PERGUNTAR (saída: "Pegar uma fatia")

- **"Suspeita tem que provar o quê?"**
  - lia (grin) "Ela? Nada! Quem prova é a gente! Ela pode ficar sentadinha comendo pizza!"
  - mc "E se a gente errar? Ser banido por engano é o pior jeito de sair de um jogo."
  - lia (neutral) "Por isso eu gostei do nome. Dá pra voltar atrás."
- **"O que você queria ser antes daqui?"**
  - lia (excited) "Astronauta! Depois sorveteira! Depois sorveteira no espaço!"
  - mc "E o que deu errado?"
  - lia (neutral) "Tinha muita conta. Aí eu vim trabalhar com dados."
- **"Quem é Y.?"**
  - lia (grin) "Yuri! Yolanda! Um iogurte muito rico!"
  - mc "Que sabe das suas azeitonas."
  - narrator "Ela pega a nota do pedido e lê a observação. Já tinha lido duas vezes."
  - lia (neutral) "...Eu não sabia que ela reparava na mesa."
- **"Tá com medo das nove?"** (abre `seventh`)
  - lia (grin) "Eu tô ótima! Tão ótima que já conferi a mesma linha seis vezes!"
  - mc "E tava certa?"
  - lia (neutral) "Nas seis. É isso que tá me assustando."
- **"Quer que eu confira a sétima?"** (`seventh`, só depois de aberta)
  - narrator "Ela vira o notebook pra mim. Leio até o fim, com o dedo na tela, do jeito que a Yara faz."
  - mc "Tá certa."
  - lia (neutral) "...Sete."

## Cena 5 · Três e sete

- narrator "Três da manhã. O script novo roda sozinho, do começo ao fim. Num canto da tela, um contador de suspeitas."
- tela `suspects: 118`
- lia (grin) "Olha ele! Ele conta sozinho! Ele atualiza sozinho! Ele nem pergunta se eu tô bem!"
- narrator "Minha vez de acenar. Levanto o braço. Abaixo o braço."
- tela `suspects: 458`
- lia (panic) "Ué."
- mc "Não era cento e dezoito?"
- narrator "O relógio do canto marca 3h07. Ela procura uma caneta. Procura um papel. Acha a tampa da pizza."
- *imagem:* `pizza_lid_marked`
- narrator "'118 → 458'. Com seta. E uma digital de molho, de assinatura."
- lia (sad) "Pulou? Então sou eu contando dobrado. Quando é estranho, geralmente sou eu."

### RESPONDER

1. **"Amanhã a gente confere."**
   - lia "Amanhã é daqui a seis horas."
   - mc "Amanhã cedo, então."
   - lia (neutral) "...Tá."
2. **"E se não for bug?"**
   - lia "Sempre é. Eu me conheço."
   - narrator "Ela diz isso com carinho. É a pior parte."
3. **"Guardar a tampa sem dizer nada."** *(ação, não vira mensagem)*
   - narrator "Encosto a tampa no meu monitor, de pé. Ela vê."
   - lia (neutral) "É lixo, isso."
   - mc "Tá limpo desse lado."
- narrator "Eu devia pensar melhor nisso. Estou pensando com a parte do cérebro que sobrou, e ela quer uma cama."
- narrator "Falta uma coisa. Ela sobe até o topo do arquivo. `limit = None`. Três palavras depois do `#`."
- narrator "Seleciona. Apaga."
- lia (neutral) "Pronto. Um a menos."

**Cenário:** `pixelneko_data_room_night`

- narrator "Viro pra comemorar."

**Ilustração:** `ch02_cg1`

- narrator "Ela dormiu no meio de um `def`. Terminei a linha por ela. Era só um parêntese, mas eu caprichei."
- narrator "Dez minutos. A luz vai apagar. Se eu acenar com força, a cadeira range."

### RESPONDER

1. **"Acenar a cada dez minutos, bem devagar."** *(ação, não vira mensagem)*
   - narrator "Aceno como quem se despede de um navio. Um navio que está dormindo."
2. **"Deixar no escuro e digitar com a luz da tela."** *(ação, não vira mensagem)*
   - *imagem:* `lights_out`
   - narrator "A luz apaga. Sobra a tela, azul, e o barulho do teclado. Digito as vogais mais baixo."
3. **"Acenar com o pé, sem parar de digitar."** *(ação, não vira mensagem)*
   - narrator "O pé vai. O pé volta. Lá pela sexta vez, ele desenvolve opinião própria."
- narrator "A sala esfria. Ela encolhe um ombro, dormindo."

### RESPONDER

1. **"O meu moletom."** *(ação, não vira mensagem)*
   - narrator "Agora quem treme sou eu. Digito mais rápido, pra fazer atrito."
   - lia "...cinco estrelas..."
   - mc "Dorme, Lia."
2. **"A faixa do evento."** *(ação, não vira mensagem)*
   - narrator "Ela fica embrulhada em `FELIZ 1 ANO`. Parece um presente que ninguém veio buscar."
   - narrator "Ela puxa a faixa até o queixo. Sobra só o `FELIZ`."
3. **"Plástico-bolha."** *(ação, não vira mensagem)*
   - narrator "Esquenta bem. Só tem um defeito."
   - narrator "Ploc."
   - lia "...quem tá estourando pipoca..."
   - narrator "Passo quatro minutos sem mexer nem o rosto."
- narrator "Três e meia. Salvo o arquivo. Salvo de novo, porque a Yara salvaria."

## Gancho

**Cenário:** `pixelneko_data_room`

- narrator "Sexta, nove horas. A Yara entra às oito e cinquenta e nove e espera um minuto do lado da mesa."
- narrator "A Lia tem a marca do próprio punho na bochecha."
- *se `ch02_ep8_light` for `CH02_LIGHT_WAVE`:*
- lia (neutral) "Sonhei com um limpador de para-brisa. Ele era tão educado."
- *se `ch02_ep8_light` for `CH02_LIGHT_DARK`:*
- lia "Sonhei com o fundo do mar. Alguém digitava lá embaixo."
- *senão:*
- lia "Sonhei com um semáforo. Ele tinha chulé."
- narrator "Eu olho pro teto."
- yara (neutral) "Nove horas."
- lia (grin) "Tá pronto! Uma ficha, uma regra, nenhuma lista solta! E o 6.189 morreu!"
- narrator "O script roda. Do começo ao fim. Verde. A Lia segura a minha manga."
- tela `total: 5152`
- yara "A Íris contou quantas?"
- mc "4.812. Recontou hoje, às oito. A lista do relatório fechou na quarta."
- narrator "Quem chegou depois de quarta fica pro próximo relatório. O script sabe disso: ele olha o primeiro dia de jogo de cada um."
- narrator "A Yara faz a conta sem olhar pro papel. Eu faço a conta olhando pra ela."
- yara "Trezentas e quarenta a mais."
- narrator "A Lia solta a minha manga."

### Tempo livre · Copa

**Cenário:** `pixelneko_break_room_dim`

- narrator "A copa está meio apagada. A Lia entra na área proibida, liga a cafeteira e faz uma reverência pra ela."
- narrator "Eu paro na fita. A ponta do tênis encosta no dois."
- lia (grin) "Ninguém tá vendo! Pode pisar!"
- mc "A cafeteira tá."
- narrator "Ela olha pra cafeteira. A cafeteira solta um vaporzinho."
- lia (neutral) "...É. Melhor não."
- narrator "Ela estica o braço com a caneca. Eu estico o meu. Faltam uns três dedos. A gente se inclina até dar."
- lia (blush) "Cabe mais um metro amanhã. Eu falo com a Yara."

### Tempo livre · Janela

**Cenário:** `pixelneko_data_room_night`

- narrator "Da janela dá pra ver a cidade inteira dormindo. Sobraram três luzes."
- lia (explaining) "A da esquerda é um bug de padaria! O forno só assa número par!"
- mc "A do meio perdeu uma vírgula. Tá procurando desde as dez."
- lia (grin) "E a última?"
- narrator "A última é uma janela pequena, lá no alto. Alguém passa na frente da luz, pra lá e pra cá."
- mc "Essa aí já resolveu. Só não sabe ainda."
- narrator "A Lia levanta a mão e acena pra ela. Dez minutos depois, acena de novo. Pra luz deles não apagar."
