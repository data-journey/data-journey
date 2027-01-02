# 7.5 · Fotos (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch07.md`, episódio 7.5.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** Íris +1 e Maya +1 na escolha da asa do bolo, em qualquer opção. Mais nada paga, e daqui até o fim do capítulo não há mais pontos.
**Quando:** sexta, das 14h às 17h20; tempo livre no fim da tarde; gancho às 19h55. Não há Bond Event hoje.
**Figurino:** a Yara está sem o fone (`yara_nophones_*`).
**Revisão da Lia:** não cabe.

---

## Cena 1 · Não tocar

**Cenário:** `pixelneko_lobby_blank`

- narrator "Sexta, duas da tarde. No meio do lobby tem um bolo de um metro, em forma de Dragão Estelar."
- narrator "Ele brilha. Tem escamas de açúcar. Tem um cílio. Na frente, uma plaquinha com a letra da Dora."
- tela `NÃO tocar. Nem com o *olhar*.`
- narrator "O dragão tem uma asa direita magnífica. E só."
- mc "Ele veio assim?"
- iris (panic) "Às treze e quarenta havia duas."
- maya (neutral) "Às treze e cinquenta havia uma e meia. Alguém passou por aqui com muita calma."
- narrator "A Lia chega de mãos nos bolsos, assobiando. Tem glitter dourado no queixo dela."
- lia (neutral) "Nossa. Um dragão. Que novidade."
- narrator "No prato sobrou um pedaço da asa. Do tamanho de um polegar. Ele já não serve pra voar."

### RESPONDER

1. **"Deixar."** *(ação, não vira mensagem)*
   - *Íris +1, Maya +1*
   - narrator "Ponho um guardanapo por cima, com respeito. A Íris põe do lado um papelzinho: o recibo do bolo, com a asa discriminada."
   - maya (happy) "Você contou até três antes de tirar a mão. Eu não vi nada."
2. **"Comer."** *(ação, não vira mensagem)*
   - *Íris +1, Maya +1*
   - narrator "É baunilha. Abro os olhos. A Íris está na minha frente, com um recibo."
   - iris (neutral) "A asa custou à parte. Vou anotar 'vento'."
   - maya (neutral) "Ventou, sim. Ventou de boca cheia."
3. **"Dividir."** *(ação, não vira mensagem)*
   - *Íris +1, Maya +1*
   - *se `ch07_eve` for `CH07_EVE_YARA`:* narrator "Levo metade num guardanapo pra Yara. Ela come em pé, olhando pro corredor, e limpa o canto da boca com a manga."
   - *se `ch07_eve` for `CH07_EVE_LIA`:* narrator "Dou metade pra Lia. Ela faz cara de quem nunca provou aquilo na vida."
   - *se `ch07_eve` for `CH07_EVE_IRIS`, `CH07_EVE_MAYA` ou `CH07_EVE_TABLE`:* narrator "Divido com a Íris e a Maya. Sai um farelo pra cada um. Ninguém reclama do tamanho."
   - iris (blush) "O recibo do bolo está comigo. Ele não precisa saber disto."
   - maya (neutral) "Ninguém viu. Eu estava olhando, e ninguém viu."
- narrator "O telão está logo atrás do dragão. Desde a semana passada, ele só conta gente conferida. A linha está parada."
- narrator "Às oito, abre. Faltam seis horas."

## Cena 2 · Nove minutos

**Cenário:** `pixelneko_data_room`

- tela `9 min 04 s`
- mc "Nove minutos. Pra perguntar se quem tá entrando nasceu em lote."
- yara (neutral) "À meia-noite o presente cai. Em nove minutos, ele já caiu, já foi vendido e já tem troco."
- mc "Mas a lista dos lotes é pequena! Trezentas e doze linhas. Cabe em três folhas!"
- yara (explaining) "E o jogo inteiro atravessa a sala pra chegar até ela. Cada máquina levanta, anda, confere e volta."
- narrator "Ela não precisava ter dito 'levanta'. A Lia levantou."
- narrator "Ouço a impressora. Ouço de novo. Ouço seis vezes. Ela volta com um bolo de papel e um rolo de durex na boca."
- lia (excited) "Pronto! Uma pra você! Uma pra você! Uma pra parede, que ela também ajuda!"
- narrator "Ela cola a lista no monitor da Íris. No da Maya. No da Yara. No meu."
- lia (grin) "Agora ninguém levanta! Trezentas e doze linhas em cada monitor! Isso é tecnologia de ponta! A ponta é durex!"

### RESPONDER

1. **"Lia, eu não vejo mais a tela."**
   - lia (excited) "Mas vê a lista!"
   - mc "E eu trabalho onde?"
   - lia (grin) "Atrás dela!"
2. **"A minha tá de cabeça pra baixo."**
   - lia (neutral) "É pra quem senta do outro lado."
   - narrator "Não tem ninguém do outro lado. Ela dá a volta, senta lá e começa a ler."
   - iris (happy) "Funciona. Ninguém precisou se levantar, exceto quem inventou."
3. **"Cola uma em mim também."**
   - narrator "Ela cola. Na testa. O papel ainda está quente da impressora."
   - maya (happy) "Agora você leva a resposta aonde for. Está mais leve?"
- narrator "Era uma piada. A gente ri. A Yara, não."
- narrator "Ela olha pro papel no monitor dela. Olha pro monitor. Olha pro papel. Para de piscar."
- yara (neutral) "Faz isso."
- lia (neutral) "Já fiz."
- yara (explaining) "No código. A pequena vai pra todo mundo. A grande não sai do lugar."
- lia (panic) "A minha piada vai pra produção?"

**→ Guia Mangá: `broadcast`**

**→ Desafio A · `broadcast`** *(mandar uma cópia da tabela pequena para cada máquina)*

**Cenário:** `pixelneko_data_room`

- tela `40 s`
- narrator "Quarenta segundos. Ninguém levantou."
- narrator "A Yara arranca o papel do monitor dela, com cuidado pra não rasgar o canto. Dobra. Guarda no bolso de dentro da jaqueta."
- yara (neutral) "Foi uma boa ideia, Lia."
- lia (blush) "Foi sem querer."
- yara (smug) "Eu sei. Vou pôr 'de propósito' no relatório."

## Cena 3 · Excursão

- narrator "O celular vibra. Vibra de novo. Vibra como quem tem coisa pra contar."

**NekoSlack:** `zeca`

- zeca (chat) "juntei a guilda. 63 pessoa. cada um ta olhando a lista de amigo atras de conta falsa"
- zeca (chat) "ja achamo 11. denuncio onde"
- narrator "Mostro pra sala. A Lia aplaude. A Íris pergunta se existe formulário."

*Uma fala do Zeca, conforme `ch03_apology`:*

- *`CH03_APOLOGY_NAME`:* zeca (chat) "'meu código, meu nome', neh? hj eh teu codigo tb?"
- *`CH03_APOLOGY_FACTS`:* zeca (chat) "vc me falou o que ia mudar. mudou. eu vi"
- *`CH03_APOLOGY_LISTEN`:* zeca (chat) "vc perguntou o que eu perdi. perdi nada nao. to aqui"

- narrator "Quatro semanas atrás ele ficou cinco horas do lado de fora por minha causa. Hoje ele está fazendo plantão."

### RESPONDER

1. **"Obrigado. Só com motivo, tá?"**
   - narrator "Os três pontinhos aparecem. Somem. Ficam um minuto inteiro decidindo."
   - zeca (chat) "blz, funcionario"
2. **"Você devia estar jogando."**
   - narrator "Os três pontinhos aparecem. Somem. Quase guardo o celular."
   - zeca (chat) "to jogando. isso aqui eh o jogo. blz, funcionario"
3. **"Se errar o nome de alguém, me chama primeiro."**
   - narrator "Ele para de digitar. Um minuto. É tempo de lembrar de uma quarta-feira."
   - zeca (chat) "chamo. blz, funcionario"
- mc (chat) "Cada denúncia com um motivo escrito. Uma linha basta."
- zeca (chat) "ok. entrego na chamada"
- mc (chat) "Que chamada?"
- zeca (chat) "todo dia. 23h em ponto entra os 63. eh lindo. parece excursao"
- mc "Sessenta e três pessoas entrando juntas, todo dia, na mesma hora. Ele manda até lista de presença."
- lia (grin) "Que fofo! Será que tem lanche?"
- narrator "Anoto no caderno: 'denúncia, só com motivo'. Fecho o caderno."

### PERGUNTAR · ZecaPudim, por mensagem (saída: "Voltar pra sala")

- **"Como você organiza 63 pessoas?"**
  - zeca (chat) "grito em caps lock"
  - mc (chat) "E funciona?"
  - zeca (chat) "c 60 funciona. os outros 3 eu ligo pra mae"
- **"Como você sabe que uma conta é falsa?"** (abre `shy_one`)
  - zeca (chat) "eu falo oi. gente responde errado. bot n responde"
- **"E quem é só tímido?"** (`shy_one`, só depois de aberta)
  - zeca (chat) "timido demora. aparece os 3 pontinho e some"
  - narrator "Os três pontinhos aparecem. Somem. Acho que ele está demonstrando."
- **"A gente vai se ouvir um dia?"**
  - narrator "Três pontinhos. Somem. Voltam."
  - zeca (chat) "minha voz eh feia"
  - mc (chat) "A minha também."
  - zeca (chat) "entao ta marcado"

- narrator "Mal largo o celular, ele vibra outra vez. Agora é itálico."

**NekoSlack:** `general`

- dora (chat) "pessoal. cadê a *asa*?"

### RESPONDER

1. **"Ele voou um pouco."**
   - dora (chat) "Dragões voltam *inteiros*. Até as 19h40."
   - narrator "A Lia cola um biscoito no lugar. De longe, é uma asa. De perto, é um biscoito nervoso."
2. **"Foi controle de qualidade."**
   - dora (chat) "E passou?"
   - mc (chat) "Cinco estrelas. Raridade máxima."
   - dora (chat) "Então podem ter *menos* qualidade."
3. **"Que asa?"**
   - dora (chat) "A do *recibo*. Eu tenho uma via."
   - narrator "Olho pra Íris. A Íris olha pro teto. No teto não tem nada."

## Cena 4 · Dezessete horas

**Cenário:** `pixelneko_data_room`

- narrator "Quatro e quarenta. Falta uma coisa só. A lista das trinta e oito mil que dormem."
- mc "Toda vez que eu pergunto quem tá dormindo, ele conta tudo de novo. Desde o começo. Mesmo que eu tenha acabado de perguntar."
- yara (explaining) "Ele não lembra. Se você quer que ele lembre, manda guardar."
- mc "Então eu guardo a lista. Aí a noite inteira é só olhar."
- yara (neutral) "É. Fica rápido."
- narrator "Ela para, com a caneta encostada no queixo. Acho que vai dizer mais alguma coisa. Diz depois."

**→ Guia Mangá: `cache`**

**→ Desafio B · `cache`** *(escolher o que vale guardar em memória e pedir a contagem logo depois, para a cópia nascer)*

**Cenário:** `pixelneko_data_room`

- tela `17:00   asleep: 38,214   cached`
- mc "Pronto. Trinta e oito mil, duzentas e quatorze. Agora responde na hora."
- yara (neutral) "Cache é foto. Não é janela. Foto não pisca."
- mc "Anotado."
- narrator "Digo 'anotado' do jeito que a gente diz pra quem já está indo embora. O caderno está fechado."
- narrator "Ela puxa a cadeira pra frente do meu código. Ajeita o encosto. Começa pela primeira linha."
- narrator "Lê em voz alta. Cada palavra. Cada parêntese. Passa da linha vinte e não diminui. Passa da vinte e seis."
- narrator "A Lia para de digitar. A Íris para de grampear. Ninguém olha pra ninguém."
- yara (neutral) "...Fim do arquivo. Aprovado."
- narrator "Ninguém bate palma. A Lia enxuga a mesa com a manga, num lugar que estava seco."
- narrator "O relógio da parede faz 'tec'."
- iris (neutral) "São dezessete horas."
- narrator "De uma sexta-feira."
- narrator "Os cinco seguram em alguma coisa. Eu seguro a mesa. A Lia segura a Maya."
- narrator "Nada."
- iris (panic) "São 17h01. Eu não confio em 17h01."

### RESPONDER

1. **"Vai ver a sexta cansou."**
   - iris (panic) "Sexta não cansa. ...17h02."
   - lia (neutral) "Ninguém senta. Se alguém sentar, cai."
2. **"Bater na madeira."** *(ação, não vira mensagem)*
   - narrator "Procuro madeira, como antes de todo giro no gacha. A sala inteira é de plástico. Bato na régua da Íris."
   - iris (happy) "Nela, você pode. Uma vez só."
3. **"Alguém quer jantar?"**
   - maya (neutral) "São cinco da tarde. Isso é fome ou é medo?"
   - mc "Tem que escolher um?"
   - lia (grin) "Eu nunca escolhi! Traz pão!"
- mc "Alguém mais tá achando isso calmo demais? Parece a sala antes do chefão."
- narrator "As quatro viram a cabeça. Bem devagar."
- yara (neutral) "Nunca mais fale essa frase nesta sala."

### PERGUNTAR · Yara, depois do cache (saída: "Voltar pra tela")

- **"Quando vale mandar cópia pra todo mundo?"**
  - yara (explaining) "Quando a lista cabe na mão. Trezentas e doze linhas cabem."
  - mc "E se eu copiar a grande?"
  - yara (smug) "Aí você tem seis máquinas com o mesmo problema."
- **"E a lista guardada, se atualiza sozinha?"**
  - yara (neutral) "Foto não pisca."
  - mc "Você já disse essa."
  - yara (neutral) "Vou dizer até alguém ouvir."
  - narrator "Faço que sim com a cabeça. Eu ouvi. Tenho quase certeza de que ouvi."
- **"Você tá calma?"** (abre `celebrate`)
  - yara (neutral) "Estou."
  - narrator "Ela abre a garrafa de água. Fecha. Abre. A garrafa continua cheia."
- **"Se der tudo certo, como você comemora?"** (`celebrate`, só depois de aberta) *(flerte leve)*
  - yara (neutral) "Eu sento."
  - mc "Só isso?"
  - yara (blush) "Numa cadeira boa. São duas."

- narrator "17h20. Continua não acontecendo nada. A gente começa a falar baixo de novo."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_data_room_night`

- narrator "Sete e cinquenta e cinco. Cinco cadeiras, cinco telas, um pote de café com uma carinha na tampa."
- narrator "No canto, o monitor de vigilância. Ele não muda faz três horas."
- tela `asleep: 38,214`
- mc "Continuam dormindo."
- maya (neutral) "Continuam."
- narrator "Não ouço ponto de interrogação. Também não ouço um ponto final."
- narrator "Sete e cinquenta e nove. A Yara põe a mão no botão que abre as portas."
- mc "{i}(O que é que uma foto não mostra?){/i}"

### Tempo livre · Lobby, sozinho

**Cenário:** `pixelneko_lobby_blank`

- narrator "O telão, o bolo e eu. A linha atravessa a tela sem fazer esforço nenhum."
- narrator "No primeiro dia ela caía, e eu disse uma besteira na frente dela. Depois ela ficou lisa. Depois tremeu. Na semana passada subiu feito foguete, e era mentira."
- narrator "Chego perto. O dragão de açúcar me olha com um olho só. O outro é um confeito que escorregou."
- mc "Hoje, só se for gente. Combinado?"
- narrator "A linha não responde. O confeito escorrega mais um pouco."
- narrator "Ponho de volta no lugar. Tecnicamente, toquei."

### Tempo livre · Terraço, com a Yara

**Cenário:** `pixelneko_rooftop`

- narrator "A Yara está no parapeito, contando alguma coisa com o dedo."
- yara (neutral) "Quarenta e sete."
- mc "O quê?"
- yara (neutral) "Janelas acesas. Às oito, umas dez vão abrir o jogo. À meia-noite, todas."
- mc "Você calculou por janela?"
- yara (neutral) "Eu sempre calculei por servidor. Hoje eu quis ver."
- narrator "Uma janela acende no prédio da esquina. O dedo dela vai até lá e volta."
- yara (sad) "É muita gente pra deixar na mão."
- mc "São dez mãos. Eu contei também."
- narrator "Ela olha as próprias. Depois as minhas. Recomeça a contagem do zero, e desta vez me deixa fazer o lado esquerdo."
