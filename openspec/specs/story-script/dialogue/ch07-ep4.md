# 7.4 · Véspera (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch07.md`, episódio 7.4.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** só a escolha da véspera (`ch07_eve`) paga, 2 no total: +2 para Yara, Lia, Íris ou Maya; na mesa grande, Íris +1 e Maya +1.
**Quando:** quinta, das 15h às 21h. O tempo livre é a própria véspera.
**Figurino:** a Yara está sem o fone (`yara_nophones_*`).
**Revisão da Lia:** não cabe.

---

## Cena 1 · Mover custa

**Cenário:** `pixelneko_data_room`

- narrator "Quinta, três da tarde. Tem um arquivo aberto na minha tela faz vinte minutos. Eu ainda não rolei."
- tela `nunca_mais.sql`
- narrator "É a consulta daquela quarta-feira. Eu guardei. O nome é meu também."
- narrator "Alguém bate na minha mesa. É uma cadeira. Embaixo dela está a Yara."
- yara (neutral) "Levanta. Amanhã cada um senta do lado de quem vai precisar."
- mc "Você tá mudando a sala na véspera do evento?"
- yara (neutral) "São cinco mesas."
- narrator "São cinco mesas, nove monitores, um cabo que não chega e a planta do lobby, que ninguém sabe como subiu."
- lia (panic) "Não puxa! Não puxa que tá ligado! ...Puxou. Tudo bem! Era o meu!"
- iris (neutral) "As gavetas vão fechadas. O que está dentro não precisa saber que mudou."

### PERGUNTAR · Yara, com a cadeira na cabeça (saída: "Pegar a outra ponta da mesa")

- **"Por que mover custa tanto?"**
  - yara (explaining) "Porque ninguém trabalha enquanto as coisas atravessam a sala. Olha o corredor."
  - narrator "No corredor, a Lia e a planta estão presas na mesma porta."
  - lia (panic) "Passa você primeiro! Não, eu tô falando com ela!"
- **"O que eu faço antes de agrupar?"**
  - yara (explaining) "Joga fora o que não vai usar. Linha que não interessa, coluna que ninguém lê."
  - mc "É limpar o inventário antes da viagem. Só vai o que sobrou."
  - yara (neutral) "Aí cabe num braço."
- **"Você sempre faz mudança na véspera?"**
  - yara (neutral) "Só quando não consigo ficar parada."
  - narrator "Ela ouve o que disse. A cadeira tapa metade do rosto, e ela não tira a cadeira."

- narrator "Quarenta minutos depois, a sala está igual, só que ao contrário. Eu fiquei entre a Íris e a porta."
- yara (explaining) "As máquinas fazem isso toda vez que você agrupa. Cada uma manda um pedaço pra todas as outras. Mover custa. Por isso a gente pensa antes de levantar o sofá."
- mc "Então eu esvazio o sofá antes."
- yara (neutral) "O que te interessa amanhã?"
- mc "Quem entrou. E só depois das dez da noite."
- yara (explaining) "Uma coisa ou a outra?"
- mc "As duas."
- yara (neutral) "`|` aceita um. `&` exige os dois. Parece detalhe."
- narrator "Ela tira a cadeira da cabeça. O cabelo ficou com a forma do assento. Não sou eu quem vai contar."

**→ Guia Mangá: `shuffle`**

**→ Desafio A · shuffle** *(filtrar com as duas condições e escolher colunas antes de agrupar)*

**Cenário:** `pixelneko_data_room`

- narrator "As seis luzes trocam um tantinho de coisa entre si. Cabe num braço mesmo."
- yara (smug) "Sobrou folga. Amanhã a gente vai gastar."
- narrator "Ela bate duas vezes no tampo da minha mesa nova, como quem confere um melão. Vai embora."
- narrator "Não sobrou mais nada entre mim e a outra parte."

## Cena 2 · Uma linha por conta

- narrator "Desdobro o papel do bolso. 'A lista de quem fica de fora.'"
- narrator "Amanhã eu vou ter duas tabelas. Uma diz quem entrou no jogo. A outra diz quem nasceu em lote. Eu preciso juntar as duas."
- narrator "É um `join`. Eu sei fazer. Já fiz."
- narrator "Nove presentes. Noventa invocações. Oitocentas e dez linhas. Trinta e uma pessoas do lado de fora."
- narrator "Ponho as mãos no teclado. Elas não digitam."
- narrator "Espero. Acho que elas estão esperando por mim também."
- narrator "Uma cadeira encosta do lado da minha. A Íris senta. Não diz nada. Nem 'primeiro'."
- narrator "Tira a régua do bolso do cardigã e prende em cima do meu monitor, com dois clipes."
- narrator "Ela fica ali, reta, embaixo da primeira linha."
- mc "Uma por conta."
- iris (neutral) "Uma por conta."
- narrator "O `nunca_mais.sql` ainda está aberto do outro lado da tela."

### RESPONDER

1. **"Deixar aberto do lado do novo."** *(ação, não vira mensagem)*
   - iris (neutral) "É boa prática. Mas ele está olhando para você."
   - mc "Eu sei. É pra isso."
2. **"Imprimir e dar pra Íris."** *(ação, não vira mensagem)*
   - narrator "A impressora cospe a folha devagar. A Íris dobra sem ler."
   - iris (blush) "Obrigada. Este não vai para a prateleira comum."
3. **"Tentar apagar."** *(ação, não vira mensagem)*
   - iris (panic) "Primeiro: não."
   - narrator "O dedo dela já está em cima do meu, que está em cima da tecla."
   - iris (blush) "Segundo: ...retire o dedo. Eu retiro o meu depois." *(flerte leve)*

*Se ele não imprimiu:*

- narrator "Mais tarde eu vejo uma cópia impressa saindo da impressora. A Íris pega e dobra, como quem não quer acordar ninguém."

- mc "{i}(Da outra vez eu comecei pelo fim.){/i}"
- mc "Antes de juntar. Quantas linhas eu tenho?"
- iris (happy) "Diga você."

**→ Guia Mangá: `spark_join`**

**→ Desafio B · `join`** *(uma linha por conta na lista da direita, com a contagem antes e depois)*

## Cena 3 · Doze mil

**Cenário:** `pixelneko_data_room`

- narrator "É só treino, com as entradas da sexta passada. O dedo treme do mesmo jeito."
- tela `before: 12,000`
- narrator "Aperto. Não olho. Olho."
- tela `after: 12,000`
- mc "Entraram doze mil, saíram doze mil."
- narrator "Conto de novo. Doze mil. Abro uma conta qualquer e sigo com a régua, do começo ao fim. Ela aparece uma vez."
- narrator "Conto de novo."

### RESPONDER

1. **"Conta você agora, Íris."**
   - narrator "Ela conta sem encostar na tela. Só os lábios mexem."
   - iris (happy) "Confere. ...Posso contar de novo?"
   - narrator "Deixo. Depois ela me devolve a cadeira. A lista ainda é minha."
2. **"Tá igual demais. Eu desconfio."**
   - yara (neutral) "Igual demais é igual."
   - mc "Da outra vez eu também achei que tava certo."
   - yara (neutral) "Da outra vez você não contou."
3. **"Soltar o ar."** *(ação, não vira mensagem)*
   - narrator "Solto. Na porta, a Lia solta junto. Ela ainda está com a planta no colo."
   - lia (grin) "Deu certo? Eu parei de respirar na primeira contagem!"
   - iris (panic) "Foram três contagens. Sente-se, Lia. Com a planta."
- iris (neutral) "Conte outra vez. Não porque está errado. Porque é agradável."
- narrator "Conto. É, sim."
- narrator "Só falta salvar. O cursor pisca no nome do arquivo. Eu não tenho um histórico bom com nome de arquivo."

### RESPONDER

1. **"`agora_vai`"**
   - *guarda `ch07_file_name` = "agora_vai"*
   - lia (grin) "Todo `agora_vai` que eu já fiz não foi!"
   - mc "E o que você fez?"
   - lia (neutral) "`agora_vai_2`. Esse foi."
2. **"`confere_de_novo`"**
   - *guarda `ch07_file_name` = "confere_de_novo"*
   - narrator "A Íris lê. Tira os óculos, limpa, põe de volta e lê outra vez."
   - iris (blush) "O senhor não pode escrever essas coisas sem avisar."
3. **"`sexta`"**
   - *guarda `ch07_file_name` = "sexta"*
   - yara (neutral) "Só isso?"
   - mc "É o dia. Ainda não sei o resto."
   - narrator "Ela pensa um pouco. Faz que sim."
- narrator "O celular vibra. É uma mensagem direta."

**NekoSlack:** `zeca`

- zeca (chat) "amanha é nois. ja comprei salgadinho"

### RESPONDER

1. **"Que sabor?"**
   - zeca (chat) "cebola. teve votacao"
   - mc (chat) "E quem votou contra?"
   - zeca (chat) "ta comendo cebola"
2. **"Amanhã eu não jogo. Tô do outro lado."**
   - zeca (chat) "eu sei. a gente joga por ti"
   - narrator "Leio três vezes. Guardo o celular no bolso de dentro, que é o bom."
3. **"Guarda um pra mim."**
   - zeca (chat) "vai murchar"
   - narrator "Três pontinhos. Um minuto inteiro de três pontinhos."
   - zeca (chat) "guardei"

## Cena 4 · Ninguém vai para casa

**Cenário:** `pixelneko_data_room_night`

- narrator "Dezenove horas. A Yara apaga a luz da sala. É o jeito dela de dar boa noite."
- yara (neutral) "Expediente encerrado. Vão dormir."
- narrator "Ouço cinco pares de pés não saindo do lugar. Raid minha nunca teve essa presença."
- iris (neutral) "Esqueci uma pasta. Devo procurá-la até umas nove."
- maya (neutral) "Eu vou perder o ônibus. Ele ainda não passou, mas dá para sentir, não dá?"
- lia (neutral) "Eu não pensei em desculpa. Ainda dá tempo?"
- yara (neutral) "Eu fico porque alguém precisa apagar a luz."
- mc "Já tá apagada."
- narrator "No escuro, alguém abre um pacote de bolacha com um cuidado enorme."
- yara (smug) "Lia."
- lia (panic) "Foi a Íris!"
- iris (blush) "Primeiro: foi."
- lia (excited) "Ninguém vai pra casa, né? Ótimo! Eu trouxe escova! Uma só! Não é pra dividir!"
- yara (neutral) "Duas horas. Cada um no seu canto. E alguém janta de verdade."
- narrator "Elas somem, cada uma pra um lado. Fico no corredor, com a lista no bolso e as portas acesas."
- mc "{i}(Eu já virei noite por esse jogo. É a primeira vez que o jogo sabe.){/i}"

### RESPONDER

1. **"Sala de servidores. Dá pra ouvir monitor desligando."**
   - *guarda `ch07_eve` = `CH07_EVE_YARA`*
   - *Yara +2*
2. **"Copa. Tem alguém conversando com o sofá."**
   - *guarda `ch07_eve` = `CH07_EVE_LIA`*
   - *Lia +2*
3. **"Arquivo. A impressora está trabalhando."**
   - *guarda `ch07_eve` = `CH07_EVE_IRIS`*
   - *Íris +2*
4. **"Terraço. A porta lá de cima ficou aberta."**
   - *guarda `ch07_eve` = `CH07_EVE_MAYA`*
   - *Maya +2*
5. **"Mesa grande. Cheiro de pizza."**
   - *guarda `ch07_eve` = `CH07_EVE_TABLE`*
   - *Íris +1, Maya +1*

*O jogador vê só a versão escolhida. Nas cinco, as perguntas são as mesmas e a roda fecha com "Ficar mais um pouco".*

### Véspera · Yara

**Cenário:** `pixelneko_server_room`

- narrator "A Yara está desligando os monitores, um de cada vez. Espera o primeiro apagar de todo antes de ir pro segundo."
- mc "Eles tão cansados?"
- yara (neutral) "Amanhã não vão poder piscar."
- narrator "Ela senta no chão, encosta na parede e desembrulha um sanduíche. Parte no meio. Sai torto. Ela olha os dois pedaços e fica com o menor."
- yara (neutral) "Come. Amanhã eu não vou lembrar."

#### PERGUNTAR · Yara (saída: "Ficar mais um pouco")

- **"Uma linha por conta basta?"**
  - yara (explaining) "Basta, se a contagem de antes bater com a de depois."
  - mc "Bateu. Contei quatro vezes."
  - yara (smug) "Quatro. ...Eu parei na terceira."
- **"Do que você tem medo amanhã?"**
  - narrator "Ela desliga mais um monitor. Sobram três."
  - yara (sad) "De ter que religar tudo isso à mão. Só eu sei a ordem."
  - yara (neutral) "Eu devia ter ensinado alguém. Come."
- **"E se eu errar de novo?"**
  - yara (neutral) "Aí erramos dois. Eu vou ler."
  - narrator "Ela empurra a metade maior do sanduíche três centímetros pro meu lado."

- narrator "O último monitor apaga. Ficam só as seis luzes verdes, lá no fundo."
- narrator "Ela não levanta. Eu também não. Não tem cadeira vazia entre a gente. Não tem nem cadeira."

### Véspera · Lia

**Cenário:** `pixelneko_break_room_dim`

- narrator "A Lia está deitada no sofá, com a camisa xadrez puxada até o queixo. De olho fechado. Falando."
- lia (neutral) "Agora eu tô quase dormindo. Agora é o pé que dormiu. Agora eu tô pensando no pé. Estraguei."
- mc "Quer que eu saia?"
- lia (neutral) "Não! Sem plateia eu não consigo! Senta aí e boceja alto!"
- narrator "Sento no chão, encostado no braço do sofá. Bocejo. Saiu um verdadeiro."

#### PERGUNTAR · Lia (saída: "Ficar mais um pouco")

- **"Uma linha por conta basta?"**
  - lia (neutral) "Basta. Se vier mais, alguém se multiplicou no caminho. Conta na entrada, conta na saída."
  - mc "Você não tava dormindo?"
  - lia (neutral) "Tô. Isso é o automático."
- **"Do que você tem medo amanhã?"**
  - lia (sad) "De dar tudo certo e eu achar que foi sorte."
  - narrator "Ela puxa a camisa xadrez até o nariz."
  - lia (grin) "E de acabar o café! Anota esse na frente do outro!"
- **"E se eu errar de novo?"**
  - lia (neutral) "Você me chama. Eu acordo rápido. Eu acordo até caindo."
  - narrator "Ela boceja no meio de 'caindo'. Eu bocejo junto. Ninguém cai."

- lia (neutral) "Sabe o que é engraçado? É que, quando a gente..."
- narrator "O resto não vem. A respiração dela ficou comprida. A caneca está na beirada da mesinha, ainda quente."
- narrator "Ponho um pires em cima, bem devagar."
- lia (blush) "...Isso foi gambiarra de carinho?"
- narrator "O olho dela está fechado. Não respondo. Ela sorri dormindo, ou quase."

### Véspera · Íris

**Cenário:** `pixelneko_archive_night`

- narrator "A Íris está imprimindo o plano de amanhã. Inteiro. As folhas saem quentes, uma por cima da outra."
- mc "Pra que tudo isso em papel?"
- iris (neutral) "Para o caso de o mundo acabar só na parte elétrica."
- narrator "Ela me dá o grampeador e um banquinho. Ela empilha, eu grampeio. Depois de umas dez, a gente já está no mesmo ritmo."
- iris (happy) "Você bate com o canto. Eu também."

#### PERGUNTAR · Íris (saída: "Ficar mais um pouco")

- **"Uma linha por conta basta?"**
  - iris (explaining) "Basta. Imprimi as duas contagens e pus uma de frente para a outra."
  - mc "Pra quê?"
  - iris (happy) "Para se verem."
- **"Do que você tem medo amanhã?"**
  - iris (sad) "De dar certo. Ninguém escreve relatório do que deu certo. Fica sem registro."
  - mc "Eu escrevo."
  - narrator "Ela passa o polegar no grampeador. É o bom, o que tem nome. Não pede de volta."
- **"E se eu errar de novo?"**
  - iris (neutral) "Primeiro: desta vez dá para desfazer. Segundo: a tabela pede duas assinaturas. Terceiro: a outra é a minha."
  - narrator "Meu próximo grampo sai torto. Ela não corrige."

- narrator "Última folha. Ela tira a caneta do cordão e escreve no canto, pequeno."
- tela `21h04. Íris e [player_name].`
- mc "É pra constar?"
- iris (blush) "É para mim."

### Véspera · Maya

**Cenário:** `pixelneko_rooftop_night`

- narrator "A Maya está encostada no parapeito. O prédio da frente tem umas vinte janelas acesas."
- maya (neutral) "Terceiro andar: ela tem prova amanhã. Quinto: ele brigou e já se arrependeu. Aquele ali só gosta de geladeira aberta."
- narrator "Ela vai passando, janela por janela. Ninguém dorme. Todo mundo tem um motivo."
- narrator "O vidro do prédio da frente reflete o nosso. Dá pra ver duas pessoas num terraço. O dedo dela chega nelas."
- narrator "Para. E vai pra próxima."

#### PERGUNTAR · Maya (saída: "Ficar mais um pouco")

- **"Uma linha por conta basta?"**
  - maya (neutral) "Basta. Se a mesma pessoa vier em três linhas, qual delas você vai barrar?"
  - mc "Da outra vez, barrei as três. Era um amigo meu."
  - maya (neutral) "Então você já sabe por que é uma."
- **"Do que você tem medo amanhã?"**
  - maya (neutral) "Sessenta por cento das pessoas respondem 'altura'."
  - narrator "Ela conta as janelas acesas. Perde a conta. Recomeça. Perde no mesmo lugar."
  - maya (sad) "De alguém me perguntar uma coisa, e não haver dado."
- **"E se eu errar de novo?"**
  - maya (neutral) "Você já está com a cara de depois. Não quer guardar para amanhã?"
  - narrator "Tento guardar a cara. Ela me olha tentando e quase ri."

- narrator "Uma janela apaga. Depois outra. Ela acompanha cada uma como quem fecha um livro."
- mc "E aqueles dois do terraço? O que você leu?"
- maya (blush) "...Está ventando. Você não acha?"
- narrator "Não está ventando. Chego um pouco mais perto, por causa do vento."

### Véspera · Mesa grande

**Cenário:** `pixelneko_meeting_room_night`

- narrator "A pizza está quente. A Íris pôs um porta-copo embaixo da caixa. Espalho na mesa um jogo de cartas de Starlight que só eu sei jogar."
- mc "É simples. Você tem quatro elementos, sete fases e uma pilha de descarte que não é descarte."
- iris (neutral) "Consta na página doze. Salvo em noite de lua."
- mc "...Você leu o manual?"
- iris (happy) "Enquanto você abria a caixa."

#### PERGUNTAR · Íris e Maya (saída: "Ficar mais um pouco")

- **"Uma linha por conta basta?"**
  - iris (panic) "Por conta, basta. Já Dragões, há dois nesta mesa, e o baralho só tem um."
  - maya (neutral) "O outro está na manga dele. Você ia contar?"
  - mc "Depois de ganhar."
- **"Do que vocês têm medo amanhã?"**
  - iris (neutral) "Do elevador. Ele hesita."
  - maya (neutral) "Ela não quer falar de amanhã. E eu desviei para você não reparar em mim. Funcionou?"
  - narrator "A Íris põe a última fatia no centro exato da mesa, à mesma distância dos três."
- **"E se eu errar de novo?"**
  - iris (happy) "Contamos antes e contamos depois. Agora jogue. É a sua vez."
  - narrator "Jogo a carta errada. Ninguém comenta. A Maya empurra o salgadinho pra mim."

- narrator "Três anos de jogo. Ranking, guilda, print grampeado. Perco pra Íris em onze minutos."
- iris (blush) "Foi sorte."
- maya (neutral) "Ela contou as cartas. Os lábios mexem, você não viu?"
- narrator "A gente joga mais uma. Perco de novo. Peço outra."

## Gancho

**Cenário:** `pixelneko_data_room_night`

- narrator "Nove da noite. Passo na minha mesa pra pegar a mochila. A régua continua presa no monitor, embaixo da primeira linha."
- narrator "Embaixo dela não tem nome nenhum. Ainda."
- narrator "Amanhã vai ter. Alguém vai estar do lado de fora porque eu escrevi que era pra estar."
- mc "{i}(Quem?){/i}"
- narrator "Deixo a régua onde está."
