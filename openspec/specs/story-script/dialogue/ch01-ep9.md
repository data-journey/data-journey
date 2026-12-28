# 1.9 · Ninguém queria (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch01.md`, episódio 1.9.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única. Nada aqui paga pontos.
**Tom:** a cena 5 (elevador) é quase muda. Sem piada em sequência, sem roda de perguntas e sem flerte. A música para no "ok" do Bento e só volta quando a Lia chega.

---

## Cena 1 · Cinquenta mil

**Sexta, 16h10. Sala de dados.**

- narrator "Do outro lado do vidro tem uma fileira de balões dourados. `50 MIL`. O zero está murchando."
- narrator "Quatro e dez. A semana fechou às quatro. A função começa a passar pelos nove servidores, um de cada vez."
- narrator "Hoje sai o contrato. Tô de camisa passada. Minha mãe passou por vídeo, me dando ordens."
- lia (excited) "Vai, [ch01_function_name]! Cinquenta mil! Cinquenta mil!"
- tela `active_this_week = 40112`
- narrator "A Lia continua com os braços pra cima. Eles descem um de cada vez."
- lia (neutral) "...Falta carregar o resto, né?"
- yara (neutral) "Não tem resto. São nove."

### RESPONDER · Quarenta mil
1. **"Eu quebrei. Onde foi que eu quebrei?"**
   - narrator "Já tô rolando a tela. Nove linhas. Rolo de novo, como se pudesse aparecer uma décima com a culpa."
   - yara (neutral) "Tira a mão do teclado. Lê primeiro."
2. **"A função funcionou ontem com vocês duas olhando."**
   - lia (neutral) "Funcionou. Eu chorei de pimenta e tudo."
   - mc "Então ela tá certa. Eu odeio essa frase."
3. **Olhar pros balões.**
   - narrator "O Bento escolheu dourado. Alguém subiu numa cadeira pra pendurar. Alguém soprou aquele zero."
   - narrator "A Lia vem pro meu lado e olha também. Ela segurou a escada, eu acho. Ela sempre segura a escada."

- mc "Eu queria muito que tivesse um bug."
- yara (neutral) "Eu também."
- narrator "Ela não está surpresa. Está cansada, como quem recebe uma carta que já sabia que vinha."
- lia (panic) "Dez mil a menos! Isso é um ginásio! Um ginásio que comprou ingresso e não tem ninguém sentado!"
- yara (explaining) "Antes de falar o que ninguém quer ouvir, prova pra você."
- mc "Como se prova uma conta?"
- yara "Com uma pequena. Cinco fichas que você conhece. Você decide a resposta à mão, antes. Depois roda."

### PERGUNTAR · Às duas, antes do teste
- **"Por que escolher a resposta antes de rodar?"**
  - yara (explaining) "Se você olha o resultado primeiro, vai achar que sempre concordou com ele."
  - mc "Eu faço isso com roupa."
  - lia (grin) "Eu faço com franja!"
- **"E se o teste der errado, o que acontece?"**
  - lia (explaining) "O `assert` para tudo e fica vermelho! Ele é aquele amigo que não deixa você sair com a blusa do avesso!"
  - mc "E se der certo?"
  - lia (neutral) "Aí ele não fala nada. É o silêncio bom."
- **"Lia, dez mil é muito mesmo?"**
  - narrator "Ela começa a desenhar cadeirinhas no quadro. Enche um canto. Enche outro. Olha pro quadro. Olha pra caneta."
  - lia (neutral) "Vai faltar quadro."
- **"Yara, você já sabia?"**
  - yara (neutral) "Desconfiar não é saber."
  - mc "Desde quando você desconfia?"
  - narrator "Ela puxa da gaveta um papel dobrado. São números, com data. O de cima é de domingo. O papel já está mole nas dobras."
  - yara "Agora tem uma conta. Antes, tinha só isso."
  - → abre **"Por que você não falou?"**
    - yara (neutral) "Eu ia falar o quê? 'Eu acho'?"
    - narrator "Ela dobra o papel pelas mesmas linhas."
- **[Escolher as cinco fichas]**

- narrator "Escolho as minhas testemunhas. A primeira é o ZecaPudim. Cinco e quarenta, todo dia. Se alguém joga nesse mundo, é ele."
- lia (neutral) "Põe a minha. Eu joguei ontem. Perdi, mas joguei."
- narrator "A Yara digita uma conta nível 12 e não diz de quem é. A gente também não diz."
- narrator "A quarta é a `StarLuna_01`."
- mc "E a quinta sou eu."
- narrator "Preencho a minha ficha. Partidas nesta semana: zero. Passei cinco dias aprendendo a contar jogadores e não fui um."
- narrator "Faço a conta nos dedos e anoto num papel. Viro o papel pra baixo."

**→ Guia Mangá: escrever um teste (o do Cap. 0). → DESAFIO A.**

- tela `1 passed`
- narrator "Desviro o papel. Três. A tela diz três. Zeca, Lia e a conta de ninguém."
- narrator "Teste verde. Nunca odiei tanto uma cor."
- lia (neutral) "Então é isso mesmo."
- yara (neutral) "É isso mesmo. Quatro e trinta e um. Agora escreve."

---

## Cena 2 · Dezesseis e cinquenta e oito

- narrator "Limpar os nomes. Separar quem jogou. Contar. Escrever. É tudo o que eu fiz nesta semana, só que em fila e sem respirar."
- lia (explaining) "Você já fez cada pedaço! Agora é só uma raid com os cinco dias de uma vez!"

**→ DESAFIO B (fechamento, sem conceito novo).**

- narrator "O relatório tem quatro partes. Falta a primeira linha. É a única que o Bento vai ler."

### RESPONDER · A primeira linha do relatório
1. **Só o número.**
   - tela `Active players this week: 40,112.`
   - yara (neutral) "Cabe na tela. Bom."
   - narrator "Parece pequeno, sozinho ali. Deixo mesmo assim."
2. **O número e um pedido de desculpas.**
   - tela `Active players this week: 40,112. We are sorry.`
   - narrator "A Yara põe o dedo no `backspace` e segura. As desculpas vão embora de trás pra frente."
   - yara (neutral) "Você não fez os dez mil sumirem. Você contou."
3. **O número e uma pergunta.**
   - tela `Active players this week: 40,112. Who are the others?`
   - narrator "O dedo da Yara vai até o `backspace`. Fica em cima dele. Sai."
   - yara (neutral) "Deixa."

- narrator "A impressora solta a folha. Dezesseis e cinquenta e oito."
- yara (neutral) "É esse. Não muda nem uma vírgula daqui até lá."
- lia (neutral) "Quer que eu entre com você ou quer que eu entre na frente?"
- mc "Do lado tá bom."

---

## Cena 3 · Dezessete horas

**17h00. Sala de reunião.**

- narrator "A mesma mesa de terça. A caixinha de som no centro ganhou um laço de fita. A sala está cheia, e o pessoal de Arte trouxe apito."
- Bento (voz) "Boa tarde, família! Prontos pra gritar? Yara, [player_name], cadê o meu número?"

**Se `ch01_bad_news` = na lata**
- Bento (voz) "Ih, silêncio. É o [player_name] que vai falar, né? Tá. Já tô sentado."
- mc "{i}(Terça ele disse que doeu. Mesmo assim, sentou.){/i}"

**Se `ch01_bad_news` = com piada**
- Bento (voz) "Vai, [player_name]! Manda aquela sua! A das velas foi ótima!"
- narrator "Ele espera a piada. Eu procuro uma. Tem um balão murcho, tem um laço na caixinha. Não falta material."
- mc "Hoje eu não trouxe."

**Se `ch01_bad_news` = em particular**
- Bento (voz) "...Você quer me levar pro corredor de novo?"
- narrator "Ele perguntou baixinho. A sala inteira ouviu, porque ele é uma caixa de som."
- mc "Não. Desta vez é pra todo mundo."

- narrator "A Yara abre a boca. Ela ia dizer. Ela ia pôr o nome dela na frente do meu."
- mc "Quarenta mil."
- narrator "O zero do balão termina de murchar. Leva quatro segundos e faz barulho o tempo todo."
- mc "O número é quarenta mil. Eu conferi de dois jeitos. Desculpa pelos balões."
- Bento (voz) "Quarenta... Mas a gente encomendou cin—{nw}"
- narrator "A caixinha chia e desliga. Ninguém encostou nela."

---

## Cena 4 · "ok"

- narrator "O telefone da Yara acende em cima da mesa. Depois o da Lia. Depois todos."
- tela `Bento está digitando...`
- narrator "Um minuto. Alguém de Arte guarda o apito no bolso."
- narrator "Quatro minutos."

**NekoSlack · `#geral`**
- Bento "ok"

- narrator "Minúsculo. Sem ponto. Sem emoji."
- narrator "A sala inteira relê duas letras, procurando a terceira."

### RESPONDER · Sem emoji
1. **Escrever alguma coisa.**
   - narrator "Escrevo 'desculpa'. Apago. Escrevo 'obrigado'. Apago. Mando um ponto, sem querer."
   - narrator "A Yara reage ao meu ponto com um ponto. Hoje eu entendo o que ele quer dizer."
2. **Virar o celular pra baixo.**
   - narrator "A tela encosta na madeira. O silêncio continua do mesmo tamanho."
   - lia (neutral) "Ele nunca esqueceu o emoji. Nem no dia em que o prédio alagou."
3. **Levantar e soltar os balões da parede.**
   - narrator "Ninguém pediu. Desço o cinco. Desço o zero murcho. Alguém de Arte vem e pega o `MIL` do outro lado."
   - narrator "A gente dobra o `MIL` ao meio, feito lençol. Ele não olha pra mim. Também não vai embora."

- narrator "As pessoas saem de lado, em silêncio."
- narrator "A Lia foi chamada no telefone. A Yara ficou relendo a folha. Ninguém está olhando pra mim."
- narrator "Hoje saía o contrato."

---

## Cena 5 · O elevador

*Ritmo lento. Pausa de verdade entre as caixas. Sem música.*

- narrator "Tiro o crachá provisório do pescoço. Ponho na mesa, alinhado com a borda. O RH cobra."
- narrator "O gato do crachá continua sorrindo. Ele não leu o relatório."
- narrator "Desço sem casaco. Só percebo no meio do lobby."
- narrator "Aperto o botão do elevador. No domingo eu apertei esse mesmo botão torcendo pra ele demorar."
- narrator "Ele vem rápido."
- narrator "Entro. Não olho pro telão. A porta começa a fechar."
- narrator "Um pé."

**CG 2 · A porta do elevador.**

- narrator "A porta bate no sapato da Yara e abre de novo. Ela veio pela escada. Dá pra ouvir a respiração. Ela não quer que dê."
- narrator "O meu crachá está numa mão. Na outra, um papel."
- yara (neutral) "Você trouxe o número certo."
- narrator "{w=0.6}..."
- yara "Ninguém queria."
- narrator "Ela estende o papel. A porta tenta fechar outra vez. Ela não tira o pé."
- narrator "'Contrato de estágio.' O meu nome, inteiro, sem erro. Embaixo, uma assinatura curta, que não perde tempo. A dela."

**Se `ch00_first_impression` = me testa agora**
- yara (neutral) "Você pediu pra ser testado. Acabou o teste."

**Nos outros casos**
- yara (neutral) "Até sexta era teste. É sexta."

### RESPONDER · Com o contrato na mão
1. **"Isso é pena?"**
   - yara (neutral) "Pena não tem cláusula de vale-transporte."
   - narrator "Procuro. Cláusula sete. Tem."
   - narrator "Ela conferiu o preço do meu ônibus. Os centavos estão certos."
2. **"Posso ler antes?"**
   - narrator "Ela não esperava essa. O pé dela quase sai da porta."
   - yara (neutral) "...Até o fim. Quase ninguém lê."
   - narrator "Leio. Ela fica ali. A porta bate no sapato dela mais três vezes, e ela não me apressa nenhuma."
3. **"Achei que eu era turista."**
   - yara (neutral) "Turista não assina ponto."
   - narrator "Ela passa o cordão do crachá por cima da minha cabeça, rápido, e recolhe a mão como se o plástico queimasse."
   - yara "Segunda. Nove."

- narrator "No rodapé tem uma linha pequena, dessas que a impressora põe sozinha. A data de hoje. A hora: 8h12."
- narrator "Oito e doze. Antes da festa. Antes do número. Antes de eu bater no vidro."
- mc "Foi impresso às 8h12."
- narrator "Ela olha o papel. Olha o Dragão. Não tem ar-condicionado perto pra culpar."
- yara (blush) "A impressora adianta."

---

## Cena 6 · Dia zero

- narrator "Saio do elevador. Crachá de volta no pescoço."
- narrator "Assino na parede, embaixo do Dragão, porque o balcão ficou longe de repente. A caneta falha no sobrenome."

**Se `ch00_lobby_focus` = pôster**
- mc "{i}(Domingo eu vim ver a asa. Hoje ela segurou a folha pra mim.){/i}"

- lia (panic) "Não vai EMBORA! Eu trouxe— ele já foi?— você tá aqui!"
- narrator "A Lia freia no piso com um prato na mão. Em cima, a última fatia do bolo de quinta. Na cobertura ainda dá pra ler `TA!`."
- lia (neutral) "Eu fui buscar isso. Aí voltei e tinha só a sua cadeira. E o seu casaco."
- narrator "Ela estava com o meu casaco nos ombros. Veste ele em mim, torto, com o prato na outra mão."
- mc "Eu assinei, Lia."
- narrator "Ela lê a assinatura. Lê de novo. Procura alguma coisa no bolso da camisa."
- narrator "É uma vela. Tem um pouco de cobertura velha na base. Terça-feira, 30050. O zero que ela tirou do bolo."
- lia (excited) "Dia zero! Igual lista!"
- mc "Você guardou."
- lia (grin) "Eu disse que uma hora faltava um zero!"
- narrator "Ela acende. A chama treme com o ar-condicionado. Nós três fazemos uma parede em volta, sem combinar."

### RESPONDER · Antes de soprar
1. **Fazer um pedido em silêncio.**
   - narrator "Fecho os olhos. Era pra pedir um SSR. Peço segunda-feira."
   - lia (excited) "Pediu o quê? Não conta! Conta!"
   - yara (smug) "Se foi a cafeteira, foi negado."
2. **"Soprem comigo."**
   - narrator "A Lia sopra com o corpo inteiro. A Yara inclina a cabeça cinco graus e solta o ar pelo nariz."
   - lia (grin) "Ela participou! Eu vi! Você viu!"
   - yara (blush) "Eu respirei."
3. **"Esse zero é por quem não estava na cadeira do ginásio."**
   - narrator "Ninguém ri. A Lia segura o prato mais alto."
   - lia (neutral) "...Tá. Mas o próximo é por você."

- narrator "Fumaça. Cheiro de aniversário. A Yara vai até o painel atrás do telão e tira um cabo do lugar."
- yara (neutral) "Essa linha mostra a semana. Até hoje, ela lia do sistema antigo. Agora lê da sua conta."
- yara "Você quer apertar ou eu aperto?"
- narrator "A gente olha os três. Tem gente de Arte parada na porta. O segurança. A moça do RH."
- narrator "Aperto."
- narrator "A linha vermelha despenca. Desce, desce, passa por onde eu achava que era o chão e continua."
- mc "{i}(É a primeira vez que ela diz a verdade. Ela é feia.){/i}"
- lia (neutral) "Oi, linha."
- narrator "Em cima dela, em letras grandes, o total de jogadores não se mexeu. `200 MIL`. Azul, com sombra, muito bem vestido."
- yara (neutral) "É uma semana. Uma semana não é o jogo inteiro."
- narrator "Ela disse isso pra mim. Olhando pro telão. Por um segundo a mais. Depois, põe o cabo antigo no bolso. Hoje ninguém mexe naquele número."

### PERGUNTAR · Às duas, dividindo um garfo
- **"Um teste prova que tá tudo certo?"**
  - yara (explaining) "Prova que está certo pras cinco fichas que você imaginou."
  - mc "E pras que eu não imaginei?"
  - yara (neutral) "Essas aparecem sozinhas. Em geral, segunda."
- **"Por que a linha caiu, se ninguém saiu hoje?"**
  - lia (explaining) "Ninguém saiu! A gente que parou de contar cadeira vazia! O ginásio sempre teve esse tanto de gente!"
  - mc "Então a gente não perdeu dez mil jogadores."
  - lia (neutral) "Não. Foi isso que eu não consegui explicar pro pessoal do apito."
- **"Por que 8h12?"**
  - narrator "A Yara corta um pedaço de bolo com muita precisão. Não come."
  - yara (neutral) "Às 8h10 eu terminei de ler a sua função."
  - narrator "Às 8h50 ela me mostrou um sol, uma nuvem e a palavra 'sábado'."
- **"O Bento vai ficar bem?"**
  - lia (neutral) "Ele tá relendo o próprio 'ok'. Eu aposto. Ele deve ter estranhado também."
  - yara (neutral) "Ele abriu o relatório às 17h09. Está na página três. Ninguém nunca chegou na página três."
- **[Guardar a vela]**

- narrator "Dezoito e vinte e sete. Todos os celulares do lobby acendem de uma vez."

**NekoSlack · `#geral`**
- Bento "Obrigado por me contar. Foi só uma semana fraca! 40 mil é MUITA gente! 🥹"
- narrator "Um emoji. A Lia abraça o celular."

### RESPONDER · Ao Bento
1. **"40.112. Eu contei."**
   - Bento "E DOZE! Eu adorei os doze! 💛"
   - narrator "A Yara lê a minha mensagem e a dele. Dá um ponto só na minha."
2. **"Desculpa pelo silêncio de quatro minutos."**
   - Bento "Era eu que tava digitando! Escrevi dezesseis versões! Fiquei com a menor 😅"
   - lia (neutral) "Eu queria ler a número sete. Aposto que tinha gatinho."
3. **"Obrigado por ter sentado pra ouvir."**
   - Bento "Depois eu levantei! Depois sentei de novo! 🪑"
   - narrator "Imagino o Bento sozinho numa sala que eu nunca vi, com uma cadeira e um apito que ele não usou."

---

## Tempo livre · Sexta, depois

*O jogador escolhe um dos dois lugares.*

### Lobby, com a Lia
- narrator "Dividimos a fatia no chão, encostados no pedestal do gato. Um garfo só. Ela insiste que é o da gaveta de cabos."
- lia (neutral) "Metade, metade. E o `!` é meu, que eu gritei mais."

**PERGUNTAR**
- **"E o outro zero? Eram dois."**
  - narrator "Ela bate no bolso da camisa. Faz um barulhinho de cera."
  - lia (grin) "Reserva! Você acha que esse foi o último dia zero?"
- **"Você ficou com medo de eu ir embora?"**
  - lia (grin) "Eu? Eu corri por esporte!"
  - narrator "Ela separa a cobertura do bolo com o garfo. Separa bem direitinho."
  - lia (neutral) "Aquela porta fecha rápido. Eu só não queria que ela fechasse e eu tivesse ido buscar bolo."
- **"Por que você chama de dia zero?"**
  - lia (explaining) "Porque é o único dia em que ninguém errou ainda! Ele tá procurando o outro pé do tênis!"
  - mc "E esta semana?"
  - lia (neutral) "Foi a porta de casa."
- **[Voltar]**

### Terraço, com a Yara
- narrator "Um pregador ficou esquecido no varal. Ela passa por ele, volta e o alinha com a parede."
- narrator "Lá embaixo, a rua acende. Encostamos no parapeito, com um metro entre os cotovelos."

**PERGUNTAR**
- **"Segunda vai ser mais fácil?"**
  - yara (neutral) "Segunda vai ser pior."
  - narrator "Ela fala olhando a rua. Do jeito que os outros dizem 'aparece lá em casa'."
  - mc "Nove em ponto?"
  - yara (smug) "Oito e cinquenta e nove também serve."
- **"Você ia falar o número no meu lugar."**
  - yara (neutral) "Ia."
  - mc "Por quê?"
  - yara "Você não tinha contrato."
  - narrator "Ela tinha. No bolso. Desde as 8h12."
- **"Dá pra ficar parado aqui sem ninguém perguntar?"**
  - yara "Dá."
  - narrator "Ficamos."
  - narrator "Quando esfria, o metro entre os cotovelos já não é um metro. Não vi quem mediu."
- **[Voltar]**

---

## Gancho

- narrator "Oito da noite. O lobby está vazio. No pedestal do gato, uma vela apagada em forma de zero."
- narrator "A luz apaga. Levanto o braço."
- narrator "No telão, a linha continua no fundo do gráfico."
- mc "Dez mil contas entram e ninguém joga."
- narrator "Penso na caixa de sapato. No barbante."
- mc "Se não são jogadores... quem são?"

**Se `ch01_dalva_rule` não está vazia** *(ele foi ao café na quarta)*
- mc "{i}(Uma eu sei. Ela manda pão.){/i}"
