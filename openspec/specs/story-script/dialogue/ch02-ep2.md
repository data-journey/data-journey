# 2.2 · O empate (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch02.md`, episódio 2.2.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** só a primeira escolha (`ch02_method`) paga, 2 pontos em qualquer opção. O 2.8 e o 6.1 lembram dela.
**Quando:** segunda, das 15h às 16h46; tempo livre no fim da tarde.

---

## Cena 1 · Papel e teclado

**Cenário:** `pixelneko_data_room`

- narrator "Três da tarde. A lista da Dora está na minha tela, e o primeiro lugar tem quarenta pontos."
- tela `1st place: 40`
- narrator "O segundo tem oito mil. Já consigo ouvir o abaixo-assinado."
- narrator "Uma folha de papel aparece na minha frente. Em branco. A Yara põe uma caneta em cima, alinhada com a borda."
- yara (neutral) "Primeiro a regra. Quem ganha, e por quê. Depois o código."
- narrator "Do outro lado, alguém já está digitando no meu teclado. Por cima do meu braço."
- lia (excited) "Primeiro roda! Aí a gente vê o que saiu e descobre o que tava perguntando!"
- yara (neutral) "Você começa pela resposta e sai procurando a pergunta."
- lia (grin) "E acho! Toda vez! Às vezes acho até outra, melhor!"
- narrator "As duas explicam ao mesmo tempo. Uma em cada ouvido."
- narrator "Concordo com a cabeça para a esquerda. Concordo para a direita. De longe deve parecer um tique."

### RESPONDER

1. **"Começar pela regra, no papel."**
   - *guarda `ch02_method` = `CH02_METHOD_PAPER`*
   - *Yara +2*
   - narrator "Escrevo: 'Ganha quem fez mais pontos'. Sublinho. Parece óbvio, agora que está escrito."
   - yara (smug) "Óbvio é o que ninguém anota."
   - narrator "Ela pega a folha de volta, dobra em quatro e guarda no bolso da jaqueta. Era só um rascunho."
2. **"Rodar primeiro e ver no que dá."**
   - *guarda `ch02_method` = `CH02_METHOD_RUN`*
   - *Lia +2*
   - narrator "Aperto. Sai uma coisa torta. A Lia aplaude a coisa torta."
   - lia (excited) "Olha! Já sabemos uma coisa que não é!"
   - narrator "Ela empurra a própria cadeira pra mim e continua em pé, pulando de um pé pro outro. A cadeira está quente."
3. **"Meio a meio: uma linha de regra, uma rodada."**
   - *guarda `ch02_method` = `CH02_METHOD_HALF`*
   - *Yara +1, Lia +1*
   - narrator "Escrevo meia regra. Rodo meio código. Nenhuma das duas metades fica de pé sozinha."
   - yara (neutral) "Faltou metade da regra."
   - lia (neutral) "Faltou metade da graça."
   - narrator "Elas se olham. Acho que acabaram de concordar. Ninguém comenta."
- narrator "Uma em cada ouvido. Faço as perguntas olhando pro monitor, que é neutro."

### PERGUNTAR (saída: "Pegar o papel e o teclado")

- **"O que é `lambda`, em uma frase?"** (abre `no_name`)
  - yara (explaining) "Função sem nome, de uma linha. Nasce, responde e some."
  - lia (explaining) "É um bilhetinho pro Python: 'dessa ficha aqui, olha só isso!'"
  - mc "Vocês disseram a mesma coisa?"
  - yara (neutral) "Infelizmente."
- **"Por que ela não tem nome?"** (`no_name`, só depois de aberta)
  - lia (grin) "Porque é freela! Fez o bico, foi embora!"
  - yara (explaining) "Se for usar duas vezes, dá nome."
- **"Quem ensinou vocês?"**
  - lia (excited) "Um vídeo de quarenta minutos! O moço tossia no meio! Até hoje eu leio `sorted` e me dá tosse!"
  - yara (neutral) "Um manual."
  - mc "Inteiro?"
  - yara "Tem outro jeito de ler?"
- **"Vocês sempre discordam?"**
  - yara (neutral) "Não."
  - lia (grin) "Sempre!"
  - narrator "As duas viram pra mim, esperando o desempate. Descubro um interesse enorme pelo teto."
- **"E se eu quiser ficar com as duas?"**
  - narrator "O teclado para. O papel para. No corredor, até o bebedouro para de gelar."
  - mc "As duas formas. De ordenar. Formas."
  - lia (grin) "Eu entendi na primeira! Eu só queria ver você chegar no fim da frase!"
  - yara (blush) "...Escreve a regra."

- yara (explaining) "Começa pequeno. Só os pontos, sem as fichas. Põe em ordem."

**→ Guia Mangá: `sorted`**

**→ Desafio `ch02_sort_points`**

- narrator "Lindo. Nove mil no topo, o resto descendo atrás. Uma escada."
- tela `[9120, 8790, 8450, 8450, 40]`
- mc "Pronto. O primeiro lugar é o... 9120."
- lia (neutral) "Parabéns, 9120. Sobe aqui pra pegar o seu prêmio, 9120."
- narrator "Ninguém sobe. Um número não sobe em lugar nenhum."

## Cena 2 · O post-it

- narrator "Abro as fichas de verdade, com nome. Dois jogadores têm 8450. Os dois querem o terceiro lugar, e só tem um."
- narrator "Leio o primeiro nome. Não conheço."
- narrator "Leio o segundo."
- tela `ZecaPudim: 8450`
- narrator "Levanto a mão. Na minha própria mesa. Como na escola."
- yara (neutral) "Fala."
- mc "Preciso me declarar. O empatado me deve uma poção."
- lia (excited) "O do gato gigante? O do ônibus?!"
- mc "Três anos de guilda. Se eu escrever a regra, eu sou suspeito. Se eu não escrever, também."
- narrator "A Yara destaca um post-it amarelo. Cola no meio do meu monitor, em cima da coluna dos nomes. Alisa com o polegar."
- yara (explaining) "Então escreve a regra sem olhar o nome. Se ela só é justa com o nome à vista, não é regra."
- narrator "A Lia vai buscar café, de costas, pra não ver os nomes também. Bate na porta. Pede desculpa pra porta."
- narrator "O post-it tapa os nomes. Sobram os pontos, a ordem de chegada e a Yara, de braços cruzados."

### PERGUNTAR (saída: "Escrever a regra")

- **"Ordenar muda a lista de verdade?"**
  - yara (explaining) "Depende do pedido. `sort` arruma a própria lista. `sorted` te entrega outra e deixa a primeira em paz."
  - mc "Qual eu uso?"
  - yara (neutral) "Alguém ainda vai precisar da lista do jeito que chegou?"
- **"E se dois empatarem até na chegada?"**
  - yara (explaining) "O Python deixa os dois na ordem em que já estavam. Ele não tem favorito."
  - mc "E a gente?"
  - yara (neutral) "A gente escreve mais uma linha de regra. Antes de saber quem são."
- **"Você já teve que decidir contra um amigo?"** (abre `worth_it`)
  - yara (neutral) "Já reprovei código da Lia numa sexta."
  - mc "E ela?"
  - yara "Trouxe bolo na segunda. Sorrindo. Eu tive que comer."
- **"E valeu a pena?"** (`worth_it`, só depois de aberta)
  - narrator "Ela pensa com a tampa da caneta entre os dentes. Percebe. Guarda a tampa."
  - yara (neutral) "O código ficou bom. O bolo era de cenoura."
- **"O post-it é pra mim ou pra você?"**
  - yara (neutral) "Pra quem abrir isso daqui a um ano. Essa pessoa também vai ter amigos."
  - mc "E se não tiver?"
  - yara (smug) "Vai ter uma regra. E um post-it."

- narrator "Pego a caneta. A minha, a da tampinha dourada. É a primeira coisa que ela escreve."
- narrator "'Ganha quem tem mais pontos. No empate, quem chegou primeiro.'"
- narrator "Não é um contrato. Mas eu assino embaixo."
- yara (neutral) "A lista já vem em ordem de chegada. Não estraga essa parte."
- narrator "A Lia volta com três copos e senta na beira da mesa."
- lia (grin) "Agora a ficha inteira! Com um bilhetinho pro `sorted`, dizendo onde olhar!"

**→ Guia Mangá: `lambda`**

**→ Desafio `ch02_sort_cards`**

- tela `P31 · P25 · P12 · P40 · P04`
- narrator "O `P12` e o `P40` têm os mesmos pontos. O `P12` chegou antes. Está em terceiro. Não fui eu que decidi. Fui eu que escrevi quem decide."
- yara (neutral) "Pode tirar."
- narrator "Puxo o post-it. Ele faz um barulhinho de curativo."
- tela `P40 = ZecaPudim`
- mc "{i}(Quarto.){/i}"
- narrator "Três anos de guilda. Eu derrubei o Zeca do pódio com uma linha. Uma linha bonita, ainda por cima."

### RESPONDER

1. **"Regra é regra."**
   - narrator "Digo isso com a voz firme. A segunda palavra sai mais fina que a primeira."
   - yara (smug) "É. E você escreveu antes de saber."
2. **"Ele vai me matar."**
   - lia (grin) "Em qual servidor? Eu levo cura!"
   - yara (neutral) "Ele vai reclamar. É diferente. Dá pra responder."
3. **"Posso colocar o post-it de volta?"**
   - narrator "A Yara me entrega o post-it. Já perdeu a cola. Cai do monitor sozinho, devagar, de frente pra mim."
   - lia (neutral) "Até ele desistiu."
- narrator "Dezesseis e quarenta e seis. Envio. Um minuto de sobra, e eu não sei o que fazer com ele."

## Cena 3 · Uau

- dora (chat) "ficou ótimo! dá pra ser mais *uau*?"

### RESPONDER

1. **"Me dá um exemplo de *uau*?"**
   - dora (chat) "bandeirinha de país!"
   - mc "De qual país?"
   - dora (chat) "todos"
2. **"Posso pôr bandeirinha de país."**
   - dora (chat) "amei!! põe"
   - narrator "Fui eu que ofereci. Ninguém me empurrou. Pergunto quais países."
   - dora (chat) "todos"
3. **"O *uau* vai no número ou em volta dele?"**
   - dora (chat) "em volta! com bandeirinhas! de todos os países!"
   - narrator "Olho pra tabela. Em volta dela não tem nada. Até agora isso não era um defeito."
- narrator "Bandeirinhas. Pego um papel e um lápis. Como eu desenho uma coisa que o país inteiro sabe de cor?"

### RESPONDER

1. **"A do Brasil, de memória."**
   - narrator "O losango sai bom. O círculo sai bom. As estrelas, eu chuto."
   - yara (smug) "Você inventou um estado."
   - lia (excited) "Eu moraria lá!"
2. **"A do Japão. É uma bola."**
   - narrator "É uma bola. Preciso de quatro tentativas."
   - lia (grin) "Essa terceira tá ótima! É a bandeira da batata!"
   - mc "Ninguém vai notar."
   - yara (neutral) "O Japão vai."
3. **"A da guilda."**
   - mc "Dragão, duas espadas e uma coxinha."
   - yara (neutral) "Qual é o país?"
   - mc "Servidor 7."
   - narrator "Ela não ri. Mas pede pra ver de perto."

## Cena 4 · Quarto

- narrator "O celular treme em cima da mesa. Ele anda sozinho uns dois centímetros, de tanta raiva."
- tela `ZecaPudim: quarto??`
- tela `ZecaPudim: QUEM fez essa regra`
- narrator "Na quarta passada eu escrevi uma resposta pra ele e apaguei. De trás pra frente, letra por letra."
- narrator "Escrevo de novo. O dedo para em cima do botão.{w=0.5} Desce."
- tela `Eu. Eu trabalho aqui.`
- narrator "Digitando."
- narrator "Parou."
- narrator "Digitando."
- tela `ZecaPudim: vc trabalha NO JOGO`
- tela `ZecaPudim: e me conta me TIRANDO do podio`
- narrator "Não respondo. Não tem resposta. Um minuto inteiro. Eu já matei chefe em menos."
- tela `ZecaPudim: q orgulho. te odeio`

### RESPONDER

1. **"Quer a regra por escrito?"**
   - tela `ZecaPudim: quero o nome do 3o`
   - tela `Chegou antes de você. É só o que eu posso dizer.`
   - tela `ZecaPudim: antes QUANTO`
   - tela `ZecaPudim: nao. nao me conta`
2. **"Também te odeio. Abismo hoje?"**
   - tela `ZecaPudim: 21h. tu cura`
   - tela `Eu nunca curo.`
   - tela `ZecaPudim: agora cura. é a multa`
3. **"Desculpa não ter contado antes."**
   - narrator "Digitando. Parou. Digitando."
   - tela `ZecaPudim: cara vc sumiu 1 semana. eu achei q era namorada`
   - tela `Era tutorial.`
   - tela `ZecaPudim: PIOR`
- narrator "Viro o celular com a tela pra baixo. Estou sorrindo pra uma mesa."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_data_room`

- mc "As bandeirinhas. Onde fica o país de cada jogador?"
- narrator "As fichas do evento têm nome, pontos e hora. País, não."
- yara (neutral) "No banco de dados."
- mc "E quem cuida do banco?"
- narrator "A Lia para de girar na cadeira. A cadeira dá mais meia volta sem ela querer."
- lia (neutral) "A Íris."
- narrator "Ela falou baixo. A Lia."
- mc "O Bento chama ela de quê? Ele põe apelido em todo mundo. Ele chama o roteador de Robertinho."
- yara (neutral) "De Íris."
- narrator "Olho pra bandeirinha torta na minha mão. De repente ela parece um pedido muito pequeno."

### Tempo livre · Copa, com a Lia

**Cenário:** `pixelneko_break_room`

- narrator "A Lia está com a gaveta da copa aberta. Dentro, garfos e colheres dormem abraçados."
- lia (grin) "Aposto um bolinho que a Yara ordena os talheres da casa dela!"
- mc "Por tamanho ou por tipo?"
- lia (excited) "Os dois! Com empate por ordem de compra!"
- narrator "Ela pega um garfo, olha, e põe do lado de outro garfo. Depois mais um."
- lia (neutral) "...Ficou bonito. Não conta pra ela."
- narrator "Saímos da copa. Na porta ela volta correndo e bagunça uma colher, por segurança."

### Tempo livre · Mesa da Yara

**Cenário:** `pixelneko_data_room`

- narrator "A Yara abre a gaveta de baixo pra pegar um clipe. Eu não queria olhar. A gaveta é que se mostrou."
- narrator "Um garfo. Uma faca. Uma colher. Uma colherzinha. Deitados do maior pro menor, em cima de um guardanapo dobrado."
- mc "É `reverse=True`?"
- narrator "A gaveta fecha. Sem barulho. Ela tem gaveta que fecha sem barulho."
- yara (blush) "São quatro. Quatro coisas cabem em qualquer ordem."
- mc "E estão nessa."
- yara (smug) "Empate é que dá trabalho. Por isso só tem um garfo."
