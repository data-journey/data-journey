# 5.5 · Quem É Que Tá Aí? (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch05.md`, episódio 5.5.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** `ch05_copa` paga Lia +2 em qualquer opção. Íris +1 para todo jogador, na cena da cadeira. Nada mais paga.
**Quando:** sexta, das 17h às 3h04 da madrugada; gancho logo depois.
**Tom:** no chão da copa não há roda nem piada em cima da dor. O riso volta pela Lia, no desafio A.
**Segredo:** a Yara lembra que aprovou o arquivo velho e cala. Ninguém nota nem comenta; só o post-it aparece.

---

## Cena 1 · Três recusas

**Cenário:** `pixelneko_data_room`

- narrator "Sexta, cinco da tarde. Passei o dia consertando a porta. Três tentativas. Três devoluções."
- tela `#3   status: rejected   by: Yara`
- narrator "Às três e quatro da manhã a fila chega de novo. Eu queria que ela desse com a cara na porta."

### RESPONDER

1. **"O que falta nesta?"**
   - yara (neutral) "Não falta. Sobra. Você fechou a porta pra todo mundo."
   - mc "Mas os bots não entram. É um nerf e tanto."
   - yara "Nem quem chegou hoje pra jogar. Recusado."
2. **"Eu só queria deixar pronto antes de ela chegar."**
   - narrator "A Yara olha a cadeira vazia. A caneca limpa continua na frente dela."
   - yara (neutral) "A casa é dela. Ela vai ter opinião sobre a fechadura."
3. **"Quarta tentativa: beber água."**
   - yara (smug) "Essa eu aprovo."
   - narrator "Primeira aprovação do dia. Desço com o copo vazio, como quem leva um troféu pequeno."
- narrator "Vou até a copa, beber água. O notebook da Lia continua na mesa dela. Passo por ele e chamo o elevador."

## Cena 2 · O chão da copa

**Cenário:** `pixelneko_break_room_dim`

*Sem música. Depois da escolha, `quiet_night`, bem baixo.*

- narrator "A luz da copa está apagada. Procuro o interruptor. Paro antes de achar."
- narrator "A cafeteira está fora da tomada. O fio foi enrolado com cuidado e preso com um elástico."
- narrator "A Lia está no chão, encostada no armário. Joelhos dobrados, mangas puxadas até cobrir as mãos."
- narrator "Ela voltou pra buscar o notebook. Não passou daqui."
- narrator "Ela sabe que eu estou na porta. Não levanta a cabeça. Não diz nada."
- narrator "Eu tenho um ranking de silêncios. Esse vai pro primeiro lugar. Não vou contar isso pra ninguém."

### RESPONDER

1. **"Sentar em silêncio."** *(ação, não vira mensagem)*
   - *guarda `ch05_copa` = `CH05_COPA_SILENCE`*
   - *Lia +2*
   - narrator "Ponho o copo vazio na pia. Sento do lado, com espaço pra mais um no meio. O chão é gelado."
   - narrator "A geladeira liga. Trabalha. Desliga. A chuva de ontem ainda pinga em algum cano."
   - narrator "Depois de um tempo, o ombro dela encosta no meu. Fica."
2. **"Levar café."** *(ação, não vira mensagem)*
   - *guarda `ch05_copa` = `CH05_COPA_COFFEE`*
   - *Lia +2*
   - narrator "Saio sem barulho. Corro até a padaria. Corro de volta, com um copo de papel e a mão em cima da tampa."
   - lia (sad) "Isso é café?"
   - mc "Era quente quando começou."
   - narrator "Ela segura o copo com as duas mangas. Bebe tudo. Eu sento."
3. **"Mostrar o código."** *(ação, não vira mensagem)*
   - *guarda `ch05_copa` = `CH05_COPA_CODE`*
   - *Lia +2*
   - narrator "Abro no celular a consulta da quarta-feira das trinta e uma pessoas. A minha. Nunca mais tinha aberto. Ponho na mão dela."
   - narrator "Ela lê. Rola. Lê até o fim."
   - lia (sad) "Nossa. Tá horrível."
   - *se `ch00_lia_reply` for `CH00_LIA_REPLY_KIND`:*
   - lia (neutral) "No primeiro dia você falou 'então imagina o meu'. ...Imaginei melhor."
   - narrator "Ela chega pro lado. Pra caberem dois."

**Ilustração:** `ch05_cg2`

- narrator "{w=0.6}..."
- lia (sad) "Eram dois arquivos."
- narrator "Ela fala sem subir a voz. Eu não conhecia esse volume."
- lia "Naquela noite. Dois arquivos, um prazo e uma pizza fria. Eu colei no relatório. Funcionou. Aí eu colei no outro."
- lia "Do serviço eu lembrava. Eu falava bem dele. De ter colado nele, eu não lembrava."
- mc "Desde quando você..."
- lia "Terça. Quando apareceu o nome. Fiquei com medo de abrir. Aí você abriu."
- narrator "Ela puxa um fio da manga. Enrola no dedo. Solta."
- lia (sad) "A Yara escreve. Eu colo. Aí você olha o que eu colei e fica quieto daquele jeito."
- mc "Eu não sabia onde ficava a tecla."
- narrator "Não era isso que ela tinha perguntado. Tento de novo."

*Se `ch02_credit` for `CH02_CREDIT_LIA`:*

- mc "Eu falei 'da Lia' e não falei mais nada. Era isso mesmo."

*Se `ch02_credit` for `CH02_CREDIT_EVIDENCE`:*

- mc "Eu ainda tenho a tampa. Tá lá, com a tua letra."

*Se `ch02_credit` for `CH02_CREDIT_FLOOR`:*

- mc "Você contou isso pra sala inteira. A voz firmou na terceira linha."

*Em todos os casos:*

- mc "Quem achou o segundo foi você. Eu só tava lá quando cê achou."
- narrator "Ela não responde. Mas parou de puxar o fio."
- narrator "Devia bastar. Só que eu quero que passe logo. Levanto a mão, pra pôr no ombro dela."
- mc "Não foi culpa sua, Lia. Qualquer um ia—"
- lia (neutral) "Foi. Um pouco foi."
- narrator "Minha mão para no ar."
- lia "Não me dá tapinha. Me dá o teclado."
- narrator "Recolho a mão. Ela olha pra parede da frente. Não está vendo a parede."
- lia (neutral) "A Dona Nanci pergunta 'quem é que tá aí?'. Só isso, o emprego dela."
- narrator "Ela diz 'Dona Nanci' com a voz dela mesma. Fica parecendo o nome de uma pessoa que existe."
- lia (sad) "Eu fiz um porteiro que nunca perguntou."
- narrator "Levanto. Estendo a mão. Ela usa a mão. Usa o armário também."
- narrator "Na saída, ela para na frente da cafeteira. Não liga. Só endireita o fio."

## Cena 3 · Quatro frases

**Cenário:** `pixelneko_data_room`

- narrator "Da copa até a sala é um lance de escada. No sexto degrau ela para, amarra um tênis que já estava amarrado e continua."
- narrator "A Íris e a Maya levantam os olhos. Nenhuma das duas corre. Dá pra ver o esforço."
- narrator "A Yara está de pé, no canto. Ela também não corre."
- lia (sad) "Fui eu que fiz o serviço de boas-vindas."
- lia "Eu colei um pedaço nele e esqueci que colei."
- lia "É por ali que eles entram."
- narrator "Ela está contando nos dedos. Falta um. O dedo fica no ar."
- lia "Eu vou fechar, e eu não queria fechar sozinha."
- narrator "A Íris levanta, atravessa a sala e volta empurrando uma cadeira. Só para quando as rodinhas encostam nas da Lia."
- iris (neutral) "Primeiro. A cadeira é sua. Segundo. Não há segundo."
- *Íris +1 (para todo jogador)*
- maya (neutral) "Você prefere a porta aberta ou fechada?"
- lia (neutral) "Dá pra... encostar?"
- narrator "A Maya encosta. Testa a fresta com dois dedos. Deixa um pouco mais aberta."
- maya "Assim não range, se você precisar sair."
- narrator "A Lia senta. Vê a caneca limpa na frente dela. Vira a asa. Olha pra Yara."
- yara (neutral) "Estava sobrando."
- narrator "A Lia sopra uma migalha do teclado. Olha a migalha."
- lia (neutral) "...Essa é minha também."

## Cena 4 · Pergunta e anota

- narrator "Ela abre o arquivo. Desta vez ninguém tenta fechar. Puxo a cadeira pro lado e leio junto."
- mc "Eu passei a semana na portaria dos outros. Posso ditar o que eu aprendi?"
- lia (neutral) "Pode. Vai."
- mc "Primeiro, ela tem que saber quem tá pedindo. Depois—"
- narrator "Ela já está três linhas na frente. Percebe. Volta com a setinha e me espera."

### PERGUNTAR · Lia, escrevendo junto (saída: "Próxima linha")

- **"Como a porta vai saber que já pagou?"**
  - lia (explaining) "Cada pedido vem com um código. Esta conta, este presente. Quando a gente paga, o código fica anotado."
  - mc "E se chegar um igual, como código de brinde já usado?"
  - lia (neutral) "Já tá na lista. Ela mostra o recibo de novo e não paga. Sem gritar com ninguém. Eu faço questão."
- **"E o novato de verdade?"**
  - lia (neutral) "Vem sozinho. Entra, ganha o presente e o nome certo. Sem fila."
  - narrator "A mensagem com o nome. Foi a primeira coisa que eu mandei pra alguém, aqui dentro."
- **"Quer que eu digite ou que eu fique?"**
  - narrator "Ela pensa. As mãos já estão no teclado."
  - lia (blush) "Fica. Desse lado, que... tem mais luz."
  - narrator "A janela é do outro lado. Mudo a cadeira sem corrigir."
- **"Você dormiu?"**
  - lia (neutral) "Deitei. Fiquei lembrando de tudo que eu já colei na vida."
  - mc "Era muita coisa?"
  - lia "Fui até a sexta série. Tinha um cartaz de vulcão."

- lia (explaining) "Até agora a gente só perguntava coisa pro sistema dos outros. Era `GET`. Aqui a conta manda um pedido pra gente fazer: `POST`."
- mc "E a gente fez vinte vezes, porque ele mandou vinte vezes."
- lia (neutral) "Esse pedaço eu já escrevi. Falta o código. O que faz um pedido ser o mesmo pedido?"

**→ Guia Mangá: `post_key`**

**→ Desafio A · código único do pedido** *(montar o código com a conta e o presente; o `POST` já vem escrito e explicado)*

- narrator "Rodo o mesmo teste da madrugada de quarta. A mesma conta de teste. O mesmo presente."
- tela `request 1: 200   gift sent`
- tela `request 2: 200   receipt already issued`
- narrator "Três. Quatro. Cinco. Ela mostra o mesmo recibo, com toda a paciência. E não dá mais nada."
- tela `requests: 20   gifts: 1`
- narrator "A Lia ri."
- narrator "Curto. Baixo. Pelo nariz. Não era pra ninguém ouvir."
- narrator "A Íris estava com a caneta no ar. Desce a caneta bem devagar, pra não fazer barulho."
- lia (neutral) "Ela falou 'o senhor já passou por aqui'. Ouviu?"
- mc "Ouvi. Com a voz certa."

## Cena 5 · A calçada

- narrator "Oito da noite. Alguém acendeu as luzes. Faltam sete horas pras três e quatro."
- lia (neutral) "Conta repetida a gente já barra. Só que bot não repete conta. Cada um chega com uma nova."
- mc "Então contar por conta dá sempre um."
- lia (explaining) "Dá. Mas eles saem todos do mesmo lugar. Cem do mesmo lugar, no mesmo segundo, esperam na calçada."
- mc "E a gente avisa quanto tempo?"
- lia (grin) "Avisa! A portaria do vizinho avisou a gente. Eu achei chique."
- narrator "Saiu uma exclamação. Pequena. Finjo que não vi."
- yara (explaining) "Cada pedido chega com a origem anotada. Coluna `origin`. O contador por segundo já está pronto. Passou de cinco, cai no `if`."
- yara (neutral) "Decidam por quem contar. E o que dizer pra quem passou."
- mc "Sem fechar pra quem chegou hoje."
- yara (neutral) "Foi por isso que eu devolvi três."

**→ Desafio B · incidente** *(escolher a coluna da contagem e a resposta a quem passou do limite; mil bots de uma origem, vinte novatos de vinte lugares)*

- tela `bots: 50 in, 950 told to wait (429)\nnew players: 20 in`
- mc "Os vinte entraram. Todos."
- iris (happy) "Cada um com o nome certo na mensagem. Eu conferi os vinte."
- maya (happy) "E os outros, na chuva. Alguém quer levar um guarda-chuva para eles?"
- lia (grin) "Não!"
- narrator "Ela volta pro começo do arquivo. Falta um campo. Está vazio desde o dia em que ela fez."
- tela `author:`
- narrator "Ela digita três letras. Uma por vez."
- tela `author: Lia`
- lia (neutral) "Pronto. Agora se quebrar tem nome."
- lia (panic) "...Ai, que horrível. Deixa."
- narrator "Mais embaixo, a linha velha continua lá. Ela seleciona. `# depois eu arrumo`. O dedo desce."
- iris (neutral) "Um momento. Eu gostaria de arquivar uma cópia."
- lia (neutral) "Disso?"
- iris (neutral) "É uma peça de época."
- narrator "A Íris copia as três palavras à mão, com a data. Sopra a tinta. Faz que sim com a cabeça. A Lia apaga."
- lia (neutral) "Ficou um buraco. O que eu ponho aqui?"

### RESPONDER

1. **"'arrumado'."**
   - tela `# arrumado`
   - narrator "Ela olha. Vai até o fim da linha. Põe um ponto. Depois do ponto, 'Lia'."
   - tela `# arrumado. Lia`
2. **"'arrumado. Lia'."**
   - tela `# arrumado. Lia`
   - lia (blush) "Duas vezes o meu nome no mesmo arquivo? Vão achar que eu moro aqui."
   - mc "Você falou que era a sua casa."
3. **"Você decide."**
   - narrator "Ela escreve. Apaga. Escreve. Eu olho pra janela, pra não ler antes da hora."
   - tela `# era aqui. Lia`
   - narrator "Não comento. A Íris já está copiando."
- lia (neutral) "Yara? Dá pra você... ler?"

## Cena 6 · Trinta e um minutos

**Cenário:** `pixelneko_data_room_night`

- narrator "A Yara puxa o código pro monitor dela. São quarenta linhas. Ela lê um currículo em dois segundos."
- narrator "No outro monitor dela tem o histórico antigo do serviço. Só ela tem acesso a ele. Ela vira essa tela um pouco pra parede."
- narrator "Cinco minutos. Dez. A Lia senta em cima das mãos."
- lia (neutral) "Ela tá demorando porque tá ruim."
- mc "Ela tá demorando porque tá lendo."

### PERGUNTAR · Íris e Maya (saída: "Levar uma água pra Yara")

- **"Por que mostrar o recibo de novo, em vez de dar erro?"**
  - iris (explaining) "Porque às vezes a pessoa não ouviu. A ligação caiu, e ela pergunta outra vez."
  - iris "O recibo se repete quantas vezes ela precisar. O presente, não."
- **"Vocês ficaram bravas com ela?"**
  - iris (neutral) "O pires dela continua no lugar. Lavei hoje de manhã, sem saber de nada."
  - maya (sad) "Eu a vi quieta desde terça. Disse que era o tempo. Isso é estar brava com quem?"
- **"Ela tá lendo há vinte minutos. Isso é normal?"**
  - iris (neutral) "Primeiro. Não."
  - narrator "Espero o segundo. Ela também parece estar esperando."
- **"Maya, você já secou?"**
  - maya (neutral) "O casaco, sim. Eu ainda conto duas vezes quem está na sala."
  - mc "E quantos deu? A raid tá completa?"
  - maya (happy) "Cinco. Nas duas."

- narrator "Encho um copo. Levo até a mesa da Yara."
- narrator "No monitor virado pra parede tem um post-it amarelo, colado no canto de baixo da tela. Olho. Está em branco."

### RESPONDER

1. **"Pôr o copo longe da borda."** *(ação, não vira mensagem)*
   - narrator "Escolho o centro exato da mesa. Ela mede com os olhos, sem parar de ler."
   - yara (neutral) "Nove."
   - narrator "É a maior nota que um copo já tirou aqui. Ela disse isso sem achar graça nenhuma."
2. **"Quer que eu leia junto?"**
   - yara (neutral) "Não."
   - narrator "Saiu rápido. Ela bebe metade da água de uma vez."
   - yara (sad) "...Obrigada. Eu leio até o fim."
3. **"Ficar ali um pouco, em pé."** *(ação, não vira mensagem)*
   - narrator "O cursor dela desce uma linha. Espera. Desce outra."
   - narrator "Do outro lado da sala, a Lia finge que organiza canetas. São duas canetas."
- narrator "Aos trinta e um minutos, o teclado dela faz um clique só."
- tela `status: approved`
- yara (neutral) "Boa, Lia."
- narrator "As mesmas duas palavras. Da outra vez, a Lia desaprendeu a ter braços. Agora ela procura o rosto da Yara."
- narrator "A Yara está olhando pro copo."
- lia (neutral) "...Valeu."
- mc "{i}(Ela lê um currículo em dois segundos. Quarenta linhas, trinta e um minutos.){/i}"

## Cena 7 · Três e quatro

- narrator "Ninguém foi pra casa. A Íris trouxe cobertores. Com etiqueta. A Maya conta quem está na sala. Cinco."
- narrator "Três da manhã. Na tela da Lia, o registro da porta. Na do meio, a linha do lobby. Ela cai um pouco toda madrugada, a esta hora."
- narrator "Três e dois. Três e três. A mão da Lia está em cima da mesa. Ponho a minha do lado. Não em cima."
- tela `03:04:02   new accounts: 5   gifts: 5`
- lia (sad) "Entraram."
- yara (neutral) "Cinco. É o que a gente deixou. Espera."
- tela `03:04:02   429   retry after: 30\n03:04:02   429   retry after: 30\n03:04:02   429   retry after: 30`
- narrator "'Espera na calçada.' 'Espera na calçada.' 'Espera na calçada.'"
- narrator "A fila bate na porta e para. Do lado de fora. No meio dela, uma linha diferente. Outro lugar. Uma conta só."
- tela `03:04:09   new account   gift: sent`
- mc "Esse aí é gente."
- lia (neutral) "São três da manhã. Quem é que começa um jogo às três da manhã?"
- mc "Eu comecei."
- narrator "Ela dá uma risada, a segunda de hoje, e cobre a boca com a manga."
- narrator "Olho a tela do meio. A linha do lobby não sobe. Mas não cai. É a primeira madrugada em que ela fica onde está."

**NekoSlack:** `general`

- bento (chat) "A linha parou! 🎉 Parar é o novo subir? 📈"
- dora (chat) "obrigada, Lia"

### RESPONDER

1. **"Hoje é, Bento."**
   - bento (chat) "Então vou comemorar parado! 🎉"
   - narrator "Ele não escreve mais nada por cinco minutos. Acho que está mesmo parado."
2. **"Dora, faltou o prazo."**
   - narrator "Digitando. Parou."
   - dora (chat) "Não faltou."
   - lia (neutral) "...Guarda essa conversa pra mim?"
3. **"Virar a tela para a Lia."** *(ação, não vira mensagem)*
   - narrator "Ela lê. Põe o dedo em cima do 'Lia', como quem confere o destinatário."
   - lia (blush) "É comigo."
   - iris (happy) "É. Entregue em mãos."
- maya (happy) "A maré parou. Vocês ouviram?"
- narrator "Ouvimos. É o barulho de ninguém digitando."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_data_room_night`

- narrator "Quase quatro. Antes de desligar, olho o arquivo mais uma vez. Gosto de ver o nome dela ali."
- tela `author: Lia\napproved by: Yara`
- narrator "Não tinha reparado na segunda linha. Todo código da casa passa por alguém. Um escreve. Outro lê e assina embaixo."

**Cenário:** `pixelneko_corridor_night`

- narrator "Aperto o botão do elevador. Ele vem subindo. Um. Dois."
- mc "{i}(O arquivo velho também passou por alguém. Quem foi que aprovou aquele?){/i}"

### Tempo livre · Copa, com a Lia

**Cenário:** `pixelneko_break_room_dim`

- narrator "A Lia acendeu só a luz da pia. Ela lava, eu seco. Cinco canecas da madrugada, uma por uma, sem pressa."
- lia (neutral) "A da Íris tem etiqueta até embaixo."
- mc "O que diz?"
- lia (neutral) "'Se você está lendo isto, derramou.'"
- narrator "Seco a da Yara. Seco o copo de papel da Maya, que ela pediu pra não jogar fora. Sobra uma."
- narrator "É a de ontem. Ficou na minha mesa a noite e o dia inteiros. O café fez um anel lá dentro, na altura em que ela parou."
- narrator "A Lia segura a caneca embaixo da água. Não esfrega ainda."
- lia (sad) "Eu não esqueci, tá? Eu deixei. Eu queria que tivesse alguma coisa minha aqui se eu não conseguisse voltar."
- narrator "Ela esfrega. O anel sai. Ela me passa."
- narrator "Seco por dentro, por fora e a asa. Guardo na frente de todas. É a primeira que alguém vai pegar na segunda."

### Tempo livre · Arquivo, com a Íris

**Cenário:** `pixelneko_archive_night`

- narrator "A Íris está guardando o papelzinho com as três palavras. Escolheu uma pasta nova. Na etiqueta: 'Lia, antes de arrumar'."
- mc "Você vai pra casa agora?"
- iris (neutral) "Ainda não. Estou procurando o histórico antigo do serviço. Quem pediu. Quem leu. Quem assinou."
- mc "Pra quê? Já tá fechado."
- iris (explaining) "Na semana que vem alguém vai fazer essa pergunta aos gritos. Eu gostaria de já ter a resposta, em voz baixa."
- narrator "Ela passa o dedo pelas lombadas. A caixa daquele mês está mais funda do que as outras. Ela não pede pra eu puxar."
- iris (neutral) "É para proteger quem estiver nele."
- mc "E se for alguém que a gente gosta?"
- narrator "Ela para o dedo numa lombada. Pensa com cuidado, como quem escolhe a cola."
- iris (sad) "Então eu levo um envelope."
