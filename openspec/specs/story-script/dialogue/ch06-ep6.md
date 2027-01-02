# 6.6 · Responsável(is) (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch06.md`, episódio 6.6.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** só `ch06_signature` paga, com total de 2 em qualquer opção: assinar primeiro dá Yara +1 e Lia +1; por último, Lia +2; ao lado da Yara, Yara +2.
**Quando:** sexta, das 17h às 18h55.
**Sprites:** a Yara usa `yara_*` só até tirar o fone, na cena 1. Dali em diante, neste episódio e nos seguintes, usa `yara_nophones_*`.
**Cuidado:** ninguém pergunta do passado dela.

---

## Cena 1 · Pela fresta

**Cenário:** `pixelneko_corridor`

*Sem música.*

- narrator "Cinco da tarde. Sexta. Estamos os quatro sentados no chão do corredor, de frente pra uma porta."
- narrator "A folha está no meio da roda. 'Responsável: Yara.' Falta uma hora e doze."
- narrator "A Lia se ajoelha. Bate três vezes, com o nó do dedo."
- lia (neutral) "É a Dona Nanci. Tem quatro pessoas aqui embaixo e nenhuma quer ir embora."
- narrator "Ela não faz a voz. Diz o recado e espera, com a mão ainda na madeira."
- narrator "Nada."
- narrator "Ela levanta a palma pra gente: esperem. Chega mais perto. Encosta a boca na fresta."
- *se `ch05_copa` for `CH05_COPA_SILENCE` (ele sentou em silêncio no 5.5):*
- narrator "Não diz nada. Vira de costas, senta e encosta o ombro na porta."
- narrator "Foi assim que eu sentei, na copa. Ela lembra. Passa um minuto. Do outro lado, alguma coisa encosta também."
- *se `ch05_copa` for `CH05_COPA_COFFEE` (ele levou café no 5.5):*
- lia (sad) "Trouxe café. Era quente quando começou."
- narrator "É o copo das sete da manhã. Ela põe no chão, bem na frente da fresta, e espera."
- *se `ch05_copa` for `CH05_COPA_CODE` (ele mostrou o código no 5.5):*
- lia (sad) "Vou ler pra você a pior coisa que eu já escrevi. Tem quarenta linhas. Você conhece até a vinte."
- narrator "Ela lê. Vinte e um. Vinte e dois. Na vinte e seis a voz falha, e ela lê a vinte e seis mesmo assim."
- *em todos os casos:*
- narrator "O trinco gira."
- narrator "A Yara está de pé, de fone. Olha pra baixo. Quatro pessoas, um prato, dois copos frios, um clipe torto."
- lia (sad) "Eu ainda tô brava, tá? Fico na segunda. Hoje eu assino."
- narrator "A Yara respira. Leva a mão ao pescoço. Tira o fone pela cabeça e põe em cima da mesa."
- narrator "O cabo solto balança um pouco e para."

*Daqui em diante, `yara_nophones_*`.*

- narrator "Sem ele, parece que ela saiu de casa sem casaco."
- yara (sad) "Podem perguntar."

## Cena 2 · Cinco telefones

- narrator "Tem uma pergunta no corredor. Todo mundo sabe qual. Ela também. Está esperando de ombro duro."
- narrator "A Íris ajeita os óculos."
- iris (neutral) "Como vamos saber da próxima vez?"
- narrator "A Yara pisca."
- yara (neutral) "...O quê?"
- iris (explaining) "Na quarta, quem descobriu o erro foi um ônibus. Eu preferiria que fosse um de nós."
- narrator "O ombro dela desce. Só um pouco. Ela olha pra Lia. A Lia bate no piso, do lado dela, duas vezes."
- narrator "Ela senta. No chão, com as costas no batente. A gente abre a roda."
- mc "Pra quem o alarme toca hoje?"
- yara (neutral) "Pra mim."
- maya (neutral) "E quando você está no banho?"
- yara (neutral) "Eu levo o celular."
- narrator "Ninguém ri. Ela ouve a própria resposta, com as quatro caras em volta."
- yara (sad) "Está bem. Muda isso."
- narrator "O notebook vai pro meu colo. É onde está quem digita."

### PERGUNTAR · Yara, no chão do corredor (saída: "Continuar digitando")

- **"Quando é que o alarme tem que tocar?"**
  - yara (explaining) "Quando alguém precisa levantar da cama. Se ninguém tem o que fazer, é barulho."
  - mc "E a falha que se cura sozinha, sem chamar o healer?"
  - yara (neutral) "Vai pro registro. Alguém lê de manhã, de banho tomado."
- **"E o que vai escrito no log?"**
  - yara (explaining) "Etapa. Hora. Quantas linhas entraram, quantas saíram. Deu certo ou não."
  - lia (grin) "E um recadinho!"
  - yara (neutral) "Sem recadinho."
  - narrator "A Lia digita uma coisa bem rápido. A Íris lê e deixa passar."
- **"Se toca pra cinco, não vai cada um achar que o outro atende?"**
  - iris (explaining) "Primeiro. Existe uma ordem. Segundo. Quem atende avisa. Terceiro. Se não avisou, toca no próximo."
  - maya (neutral) "Yara, você se pôs em quinto?"
  - yara (neutral) "Pus."
  - narrator "Olho a tela. Do lado do nome dela, o 1 ainda está lá. Ela apaga e digita 5, devagar."
- **"Cadê o fone?"**
  - narrator "Ela leva a mão ao pescoço e não encontra nada. Olha pra mesa, dentro da sala."
  - yara (sad) "Ali."
  - narrator "Ninguém se oferece pra buscar. Ela não pede."

- iris (neutral) "Falta a escala. Quem fica com o primeiro plantão?"

### RESPONDER · O primeiro plantão

1. **"Eu."**
   - yara (smug) "Tocou às três da manhã. O que você faz?"
   - mc "Caio da cama e atendo do chão."
   - iris (neutral) "Local de atendimento: chão. Vou pôr um tapete na lista de compras."
2. **"A Lia."**
   - lia (panic) "Eu? De primeira?"
   - yara (neutral) "Você acha a linha antes de o alarme terminar."
   - narrator "A Lia não faz piada. Escreve o próprio nome no alto, em letra de forma."
3. **"Quem tiver jantado melhor."**
   - maya (neutral) "Então muda toda noite. Você percebe que isso quase funciona?"
   - iris (happy) "Eu faço a tabela. Com coluna para sobremesa."
- yara (explaining) "Cada etapa escreve o que fez. Se falhar e voltar sozinha, só escreve. Se acabarem as tentativas, toca."

**→ Guia Mangá: `log_alert`**

**→ Desafio A · log e alerta** *(registrar cada etapa e avisar o plantão, com regra clara de quando tocar)*

- tela `on call: 5 people`
- narrator "Cinco nomes. Um embaixo do outro. A Yara lê a lista até o quinto."
- narrator "O relógio no canto da tela diz 17h31."

## Cena 3 · De novo

*Música: `friday_incident`.*

- mc "Só que falta a prova. Os investidores vão perguntar se acontece outra vez."
- lia (neutral) "A gente fala que não."
- iris (neutral) "Falar já falamos. Precisamos quebrar na frente deles."
- narrator "No servidor de teste, a semana inteira está pronta pra rodar. Chegada, bronze, prata, ouro. Com a noite de quarta no meio."
- narrator "A Íris enfia a mão embaixo da mesa da sala e volta com um cabo. Estende pra Lia, com as duas mãos."
- iris (neutral) "Primeiro. Puxe o cabo. Segundo. Puxe o cabo."
- lia (panic) "...Sério? Posso? De verdade?"
- iris (happy) "Quando eu disser. No meio do pagamento. Com vontade."

**→ Desafio B · incidente das 17h** *(rodar tudo, da chegada ao quadro final, com queda no meio e uma segunda execução)*

- tela `gift_run   RUNNING`
- iris (neutral) "Agora."
- narrator "A Lia puxa. A tela apaga. O corredor inteiro prende a respiração com a mão no joelho de alguém."
- tela `CRASHED   retry 1 of 3`
- maya (neutral) "Ela está se levantando. Vocês também estão ouvindo?"
- narrator "É a ventoinha. Sobe um tom. A tarefa volta, lê as marcas, pergunta ao parceiro pela que ficou no meio e continua."
- tela `SUCCESS\nplayers: 148000   spins each: 5`
- narrator "Cinco. Nem um a mais. A Lia ainda está com o cabo na mão, no alto, como quem pescou alguma coisa."
- mc "Uma vez pode ser sorte."
- narrator "Tiro o notebook do colo. Ponho no da Yara."
- mc "De novo."
- narrator "Ela olha o botão. Da última vez que essa tarefa rodou duas vezes, foi ela que tinha aprovado."

### RESPONDER · O que dizer no "De novo"

1. **"Pode apertar."**
   - yara (sad) "Você não sabe se pode."
   - mc "Não sei. Por isso a gente vai olhar."
2. **"Eu também tô com medo."**
   - yara (neutral) "De quê?"
   - mc "De a minha linha ser a errada."
   - narrator "Ela olha a minha linha. 'Três.' Depois olha pra mim, sem pressa nenhuma."
3. **"Empurrar o teclado."** *(ação, não vira mensagem)*
   - narrator "Empurro mais dois centímetros. Ela não empurra de volta."
- narrator "Ela chega pro lado. Abre um espaço no batente, do tamanho de uma pessoa. Sento ali."
- narrator "Aperta."
- narrator "Os números passam. Jogador, `done`, pula. Ela acompanha com o dedo no ar."
- tela `SUCCESS\nplayers: 148000   spins each: 5`
- narrator "Nada se mexeu."
- narrator "A Yara aperta outra vez. Ninguém pediu."
- tela `SUCCESS\nplayers: 148000   spins each: 5`
- yara (shock) "...Cinco."
- iris (happy) "Cinco."
- yara (happy) "Continua cinco."

## Cena 4 · Faltava um plural

- narrator "17h52. A Íris volta da impressora com o formulário. Põe no meio da roda. Um campo só."
- tela `Responsável: ______________`
- yara (neutral) "É o meu. Fui eu que aprovei. A etapa era minha."
- maya (neutral) "O desenho era meu. Está chovendo em todo mundo. Você percebeu?"
- iris (neutral) "A hora é minha. Duas e doze. Tem as minhas iniciais."
- lia (neutral) "O pagamento é meu. E tá com o meu nome, que agora eu ponho."
- mc "A nova tentativa é minha. 'Quem assina, conserta.' Foi você que me disse."
- narrator "Ela se lembra. Dá pra ver o lugar exato do rosto em que ela se lembra."
- narrator "A Íris apoia a régua no papel. Destampa a caneta. Depois do 'Responsável', escreve quatro sinais, bem pequenos."
- tela `Responsável(is):`
- iris (neutral) "Faltava um plural no formulário. Corrigi."
- narrator "Ela traça cinco linhas. A régua não treme."

**Ilustração:** `ch06_cg2`

### RESPONDER · Onde você assina

1. **"Primeiro."**
   - *guarda `ch06_signature` = `CH06_SIGN_FIRST`*
   - *Yara +1, Lia +1*
   - narrator "Pego a caneta antes que eu pense. A mão treme, e o meu nome sai torto, descendo."
   - narrator "A Yara assina logo embaixo. Ela poderia ter feito reto. Alinha pelo meu."
   - lia (grin) "Agora eu também tenho que entortar. Olha o que vocês fizeram."
2. **"Por último."**
   - *guarda `ch06_signature` = `CH06_SIGN_LAST`*
   - *Lia +2*
   - narrator "Tiro a mão da caneta. A Lia puxa a folha, desenha uma setinha do lado da última linha e põe o dedo em cima."
   - lia (blush) "Essa eu tô guardando pra você. Tem gente de olho."
   - narrator "A gente é cinco. São cinco linhas. Ela não tira o dedo. A Yara assina do lado, desviando dele."
3. **"Ao lado da Yara."**
   - *guarda `ch06_signature` = `CH06_SIGN_BESIDE`*
   - *Yara +2*
   - narrator "Ela começou a escrever no meio da linha. Para. Vê a minha caneta chegando."
   - narrator "Aperta a letra. O nome dela fica fininho, encostado na margem. O meu cabe."
   - yara (blush) "Sobrou uma linha."
   - iris (happy) "Linha em branco também consta."
- narrator "A Lia faz um rabisco e cola um adesivo de gatinho do lado. Confere se ele está olhando pro rabisco."
- narrator "A Íris põe data, hora e cidade. Sopra."
- narrator "A Maya para na frente de duas canetas. Uma azul. Uma preta. A folha espera. Todo mundo espera."
- narrator "A Lia estica o braço e tira a preta do caminho, olhando pro outro lado."
- maya (blush) "...Obrigada."
- *se `ch06_signature` for `CH06_SIGN_LAST`:*
- narrator "A folha chega em mim. A Lia tira o dedo. Assino bem na pontinha da seta."
- *em todos os casos:*
- mc "{i}(Quarenta caracteres, vaga pra um jogador só. A gente entrou em cinco.){/i}"

**Cenário:** `pixelneko_corridor`

- narrator "Cinco nomes na folha. Cinco nomes no registro. Rodo o teste de hoje cedo."
- tela `authors: PASS`

**NekoSlack:** `general`

- bento (chat) "Posso assinar também? 🖊"
- bento (chat) "Fui eu que pedi os giros."

### RESPONDER · "Posso assinar também?"

1. **"Pode. Traz caneta."**
   - bento (chat) "Que cor? 🖊"
   - iris (neutral) "Azul. Documento se assina de azul."
   - bento (chat) "Só tenho roxa com brilho. 🌟"
   - narrator "A Íris fecha os olhos. Abre. Concorda com a cabeça. É o maior sacrifício do dia."
2. **"Você leu o que tá escrito?"**
   - bento (chat) "Li até o fim."
   - narrator "A Yara lê a frase no meu celular. Depois lê de novo."
   - yara (neutral) "Abre espaço pra ele."
3. **"Mandar uma foto da folha."** *(ação, não vira mensagem)*
   - narrator "Na foto saem cinco nomes, um gatinho e o joelho da Lia. Parece print de guilda que venceu."
   - bento (chat) "O gatinho também assinou? 🐱"
   - lia (grin) "Ele é testemunha!"
- narrator "A Íris encosta a régua embaixo da quinta linha. Traça a sexta."
- narrator "18h11. A Yara segura o mouse. Olha pra gente. Um por um."
- mc "Manda."
- tela `Report sent. 18:11`

## Cena 5 · Quatro pedaços

*A música abaixa.*

- narrator "Ninguém levanta. A Yara tira a carta de dentro da jaqueta. Desdobra. Lê o começo."
- narrator "Rasga no meio. Junta. Rasga de novo."
- narrator "A Íris recolhe os quatro pedaços, põe em ordem e guarda no bolso do cardigã."
- narrator "A Yara viu. Deixa."
- yara (sad) "...Retiro a promessa."
- mc "Boa. Essa eu também não ia cobrar."
- narrator "A boca dela se mexe. Os dois cantos."
- yara (neutral) "Lia."
- narrator "A Lia para de enrolar o cabo."
- yara (sad) "Eu não olhei pra você. Na sexta. Eu devia ter olhado."
- narrator "Ela está olhando agora. Não tem monitor. Não tem fone. A mão sobe até a gola, não acha nada e desce."
- lia (sad) "...Tá. Isso ajuda. Continua brava até segunda, mas ajuda."
- lia (neutral) "Você comeu o sanduíche todo?"
- yara (neutral) "Comi."
- lia (neutral) "Então levanta. Sanduíche não é janta."

## Tempo livre

*Não há mapa. A cena é com os cinco, para todo jogador, e não paga pontos.*

**Cenário:** `pixelneko_lobby_blank_night`

- narrator "Lobby. Pizza no chão, caixa aberta, Dragão Estelar por testemunha. Sai fumaça."
- lia (excited) "Gente. Está QUENTE. Eu quero que fique registrado que esta pizza está quente."
- iris (happy) "Dezoito e quarenta. Quente. Registrado."
- narrator "A Yara come sentada no degrau. De vez em quando a mão dela vai até o pescoço. Cada vez demora mais pra ir."

### PERGUNTAR · Às quatro, com a pizza (saída: "Comer")

- **"Como a gente sabe que não vai acontecer de novo?"**
  - iris (happy) "Derrubamos no meio, e ela voltou. Rodamos outra vez, e o número não se mexeu."
  - lia (grin) "Teve uma rodada a mais! A Yara apertou sem ninguém pedir!"
  - yara (blush) "O botão estava perto."
- **"Maya, foi difícil escolher a caneta?"**
  - maya (neutral) "A Lia tirou uma do caminho. Isso conta como escolha minha?"
  - lia (neutral) "Eu tirei a que você não tava olhando."
  - maya (blush) "...Eu estava olhando para uma?"
- **"O Bento pode assinar também?"**
  - iris (neutral) "A linha já está traçada. Ele pediu sem ponto de exclamação. Fiquei preocupada."
  - narrator "O nome dele tem cinco letras. A linha dá pra quinze. Ela deixou espaço pro emoji."
- **"Lia, você ainda tá brava?"**
  - lia (neutral) "Tô. Até segunda. Já pus na agenda."
  - narrator "Ela arranca a borda da própria fatia e põe no prato da Yara, sem olhar. A Yara come, sem olhar."

- yara (neutral) "[player_name]."
- mc "Oi."
- yara (smug) "Retiro os dez giros."
- narrator "Foi o que eu disse pra ela no primeiro dia. Ela guardou a frase esse tempo todo. Devolveu no estado em que recebeu."
- mc "Tá bom, Tech Lead."

## Gancho

**Cenário:** `pixelneko_lobby_blank_night`

- narrator "18h54. Sobrou uma fatia."

### RESPONDER · A última fatia

1. **"É da Yara."**
   - narrator "Ela olha a fatia, olha a gente e corta em cinco com a régua da Íris."
   - iris (panic) "Primeiro. Isso é um instrumento. Segundo. ...Continue. Está muito reto."
2. **"Par ou ímpar?"**
   - maya (neutral) "Eu já sei o que cada um vai pôr. Vocês ainda jogam?"
   - narrator "Ninguém joga. A Maya fica com a fatia, espantada, como quem ganhou um cachorro."
3. **"Pegar antes que alguém pense."** *(ação, não vira mensagem)*
   - yara (smug) "Rápido. Conferiu?"
   - mc "Tô conferindo. De boca cheia."
   - lia (excited) "Sem recibo! Íris, ele pegou sem recibo!"

*Som: cinco telefones vibram quase juntos.*

- narrator "Os cinco telefones tocam. Juntos. Pela primeira vez."
- narrator "A Yara já está meio de pé. Olha em volta. Todo mundo está com o seu na mão. Ela senta de novo."
- tela `welcome_service: blocked requests`
- narrator "Alguém está batendo na porta que a gente fechou. Uma vez. Mil. Dez mil."
- lia (neutral) "Segura. Ela tá segurando."
- narrator "Aí para. De repente, e tudo ao mesmo tempo."
- maya (neutral) "Não desistiram. Quem desiste vai parando aos poucos."
- mc "Então o que foi isso?"
- yara (neutral) "Mediram."

**NekoSlack:** `zeca`

- zeca (chat) "mano olha isso. a feirinha ta anunciando"
- tela `Gemas à vontade. Entrega na noite do aniversário.`
- narrator "Cinco cabeças em cima de um celular. A pizza esfria sem ninguém registrar."
- mc "A porta tá fechada. De onde eles vão tirar?"
