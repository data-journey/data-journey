# 4.2 · As canecas que não voltam (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch04.md`, episódio 4.2.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** só a disputa entre a Íris e a Maya paga, 2 pontos em qualquer opção: Íris +2, ou Íris +1 e Maya +1.
**Quando:** terça, das 14h às 17h30; tempo livre no fim da tarde; gancho às 19h.

---

## Cena 1 · Quem bebeu aqui

**Cenário:** `pixelneko_break_room_day`

*Som: `soft_rain`.*

- narrator "Terça, duas da tarde. Chove. A Maya abre o guarda-chuva na janela da copa e não diz 'eu avisei'."
- narrator "Ela só gira o cabo um pouquinho. É o mais perto de um 'eu avisei' que ela tem."
- narrator "No balcão, uma fila de canecas pra cada semana. Na primeira fila, quem chegou primeiro. Na última, quem chegou ontem."
- maya (neutral) "Quem chegou nesta semana põe a caneca aqui. Quando voltar à copa, ganha a caneca de volta na fila."
- mc "É um tabuleiro?"
- maya "É uma praia. Você está vendo as pegadas?"
- narrator "Ontem à noite ela perguntou quem costuma voltar aqui. Dormi com isso. Entra gente toda semana, e a linha entorta mesmo assim."
- narrator "A porta abre. A moça de Arte. Ela para, acha a caneca dela numa fila antiga, enche e sai. A fila se refaz."
- narrator "Entra o rapaz do som. Fila antiga. A moça do café gelado. Fila antiga."
- narrator "A fila antiga parece ônibus às seis. A fila nova parece ônibus às seis da manhã de domingo."
- maya (neutral) "Quando alguém vai embora, a caneca sabe antes. Você não acha?"

### PERGUNTAR · Maya, no balcão (saída: "Alinhar a última caneca")

- **"Qual destas é a sua caneca?"**
  - maya (neutral) "A azul tem a asa mais confortável. A branca esfria mais devagar."
  - mc "Eu perguntei qual é a sua."
  - narrator "Ela olha pras próprias mãos. Está segurando um copo de papel."
- **"Por que as filas novas ficam vazias?"**
  - maya (neutral) "As canecas delas estão ali, no escorredor. Alguma tem marca de café?"
  - narrator "Viro uma. Viro outra. Limpas. São contas que não passaram do tutorial."
  - maya "Quem não bebeu nada esteve aqui?"
- **"Por que dar nome a cada etapa?"** (abre `name_lasts`)
  - maya (explaining) "'A água que veio do rio que encheu com a chuva que caiu ontem.' Você chegou ao fim da frase?"
  - mc "Cheguei. Molhado."
  - maya "Chuva. Rio. Água. Cada uma ganha um nome antes, e a última frase fica curta."
- **"E o nome fica guardado pra amanhã?"** (`name_lasts`, só depois de aberta)
  - maya (neutral) "Só enquanto a pergunta está sendo feita. Depois ele evapora."
  - mc "Isso não dá aflição em ninguém?"
  - narrator "Lá da mesa, sem levantar a cabeça, a Íris ergue a mão."
- **"Você e a Íris sempre se desentendem assim?"**
  - maya (neutral) "Ela diz 'terça, 14h03'. Eu digo 'depois do almoço'. Nós chegamos juntas."
  - narrator "Ela põe a colher da Íris paralela à borda do balcão. Exatamente do jeito que a Íris gosta."

- narrator "Um barulho de gole. Outro. Outro. São três goles ao mesmo tempo."
- narrator "A Lia está atrás de mim com três canecas. Uma em cada mão. A terceira, ela segura com o queixo."
- lia (grin) "Tô ajudando a retenção!"
- iris (neutral) "As três têm o seu nome."
- lia (excited) "Eu sou TRÊS pessoas! Fiéis! Hidratadas!"

*Se `ch00_lia_reply` for `CH00_LIA_REPLY_COVER`:*

- mc "Lia, a do queixo tá vazando."
- lia (neutral) "Que caneca?"
- mc "...Não vi caneca nenhuma."
- lia (grin) "Esse eu treinei bem!"

*Em todos os casos:*

- iris (neutral) "Declaro aberto o julgamento."

### RESPONDER

1. **"Culpada. Uma pessoa, uma caneca."**
   - lia (panic) "Mas as três estavam com sede de verdade!"
   - maya (neutral) "Voltar três vezes é uma pessoa fiel. Três canecas é uma multidão. Você se sente uma multidão?"
   - lia (neutral) "Até o meio-dia, sim."
2. **"Inocente. Falta de provas."**
   - iris (neutral) "As três canecas dizem 'Lia'. A letra é a mesma, só muda o humor."
   - lia (grin) "Letra de família!"
   - narrator "A Íris pede documento das três. A Lia apresenta três adesivos de gatinho, um mais sério que o outro."
3. **"Eu voltaria à copa por qualquer uma das três."**
   - narrator "A Lia ia responder. Bebe da primeira caneca. Bebe da segunda. A terceira está vazia, e ela bebe mesmo assim."
   - lia (blush) "As três agradecem. A do meio pediu licença."
   - maya (neutral) "A do meio está de orelha vermelha. As outras também ficam?"
- iris (neutral) "Sentença: desclassificada por fraude. Duas canecas ficam apreendidas."
- lia (sad) "Eu vou sentir falta de mim."

## Cena 2 · Ondas e etapas

- narrator "A Maya molha o dedo na borda do copo e desenha no balcão. Uma onda. Depois outra, menor."
- maya (explaining) "Chega uma onda de gente. A água volta. Quem ficou na areia?"
- iris (explaining) "Não há areia. Há chegada, visita e retorno. Três etapas, nesta ordem."
- maya (neutral) "Você já viu o mar parar entre uma etapa e outra?"
- iris (neutral) "Já vi muita gente se afogar por falta de numeração."
- narrator "As duas sorriem com educação. Parece aula de etiqueta num navio afundando."
- narrator "Elas se viram pra mim. De novo eu sou o júri."

### RESPONDER

1. **"Etapas numeradas."**
   - *Íris +2*
   - iris (happy) "Obrigada. Vou registrar a data."
   - narrator "A Íris ganhou. Olha pra Maya, em pé com o copo de papel. Vai até o corredor e volta com a cadeira 14."
   - iris (blush) "É um empréstimo. Sem prazo."
2. **"Ondas, com etapa por dentro."**
   - *Íris +1, Maya +1*
   - iris (happy) "Etapas, então. Como eu dizia."
   - maya (happy) "Ondas. Você também ouviu?"
   - narrator "As duas acham que venceram. Não mexo um músculo. É assim que se sobrevive a boss duplo."
3. **"Cada uma explica o jeito da outra."**
   - *Íris +1, Maya +1*
   - iris (neutral) "As pessoas chegam... mais ou menos... juntas."
   - narrator "Ela leva a mão à boca. 'Mais ou menos' saiu dela. Ninguém se feriu."
   - maya (neutral) "Primeiro, a chegada. Segundo..."
   - narrator "A Maya olha o segundo. Há pelo menos dois segundos possíveis. Ela para ali."
- mc "Tá. Mas numa frase só isso não cabe. Eu tentei. A minha tem nove 'que' e eu me perdi no quarto."
- yara (neutral) "Então não faz uma frase. Dá nome aos pedaços."
- narrator "A Yara está na porta, com uma lanterna na mão. Ninguém sabe desde quando."

**→ Guia Mangá: `cte`**

**→ Desafio A · CTE** *(chegada, visita e retorno, cada etapa com o seu nome)*

- narrator "Três nomes. Três pedaços curtos. Embaixo, uma frase que dá pra ler em voz alta sem perder o fôlego."
- yara (neutral) "Dá pra ler."
- lia (excited) "Eu entendi de PRIMEIRA! Eu!"
- maya (happy) "A onda está aqui."
- iris (happy) "A etapa está aqui."
- narrator "É a mesma linha. Os dois dedos se encostam nela e recuam, com licença."
- iris (neutral) "As quatro concordam. Terça, catorze e quarenta e um. Vou registrar."
- narrator "A Maya inclina a cabeça. Olha as canecas de novo, uma por uma."
- maya (neutral) "Falta uma coisa. A mesma pessoa veio várias vezes. Como eu sei qual foi a primeira?"
- mc "A mais antiga?"
- maya "E a segunda? Dá para pôr um número em cada visita? Um, dois, três, para cada pessoa?"
- narrator "A caneta da Íris cai. Ela não se abaixa pra pegar."
- iris (panic) "Ela quer numerar cada visita. Primeira. Segunda. ...Alguém segure minha prancheta."
- narrator "Seguro. Ela se senta. Na falta de cadeira, é no engradado de leite."

### PERGUNTAR · Íris, que precisou sentar (saída: "Ajudar ela a levantar")

- **"Quando a contagem volta pro um?"** (abre `came_once`)
  - iris (explaining) "Cada dono tem a própria fila. Mudou o dono, a conta recomeça."
  - mc "E quem fica no topo de cada fila? Tem tier list?"
  - iris "Quem a ordem mandar. Sem ordem, o número um é só quem estava mais perto da porta."
- **"E quem só veio uma vez?"** (`came_once`, só depois de aberta)
  - iris (sad) "Fica com o um. O dois não aparece em branco. Ele não aparece."
  - narrator "Ela levanta a prancheta e olha embaixo, só pra garantir."
- **"O que a segunda visita tem de tão especial?"**
  - iris (neutral) "A primeira pode ser engano. Chuva. Porta errada."
  - iris (blush) "Na segunda, a pessoa já sabia o caminho."
- **"Você gostou dela, né?"**
  - iris (neutral) "Primeiro: ela não usa porta-copo. Segundo: ela diz 'mais ou menos às três'. Terceiro..."
  - narrator "O terceiro não vem. Debaixo do braço dela tem uma pasta nova, já com etiqueta: 'Maya, ondas'."
  - mc "Isso é um sim?"
  - iris (blush) "Isso é um prontuário."
- **"Quer uma água?"**
  - iris (happy) "Numerar as visitas. De cada pessoa. Desde a primeira."
  - narrator "Repito a pergunta."
  - iris (neutral) "Com gás, por favor."

- iris (explaining) "Separe por pessoa. Ordene pela data. O número vem sozinho, e eu venho logo atrás."

**→ Guia Mangá: `row_number`**

**→ Desafio B · `ROW_NUMBER`** *(numerar as visitas de cada jogador, da primeira em diante)*

- narrator "Cada visita com o seu número. Procuro os dois. Onde tem dois, a pessoa voltou."
- narrator "Semanas antigas: dois, dois, dois. Semanas novas: um. Um. Um. Desço a tela com o dedo."
- narrator "Um. Um. Um."
- mc "Quase ninguém das semanas novas tem a visita número dois."
- iris (sad) "Não sabiam o caminho."
- narrator "No balcão, a última fila tem trinta canecas. A Maya pega uma e passa o polegar por dentro. Seca."
- maya (neutral) "Ou não vieram."

## Cena 3 · A terceira gaveta

**Cenário:** `pixelneko_meeting_room`

- narrator "Quatro e pouco. Ensaio. A Yara está atrás da televisão da sala, com a lanterna na boca."
- narrator "A Lia pede a palavra. Ajeita a gola. Limpa a garganta. Sai uma voz que eu nunca ouvi."
- lia (neutral) "Prezados. Boa tarde. Trazemos... insumos."
- narrator "É grave. É lenta. Parece locutor de velório. Olho em volta pra ver quem entrou."
- mc "Lia?"
- lia "Os senhores notarão que a nossa sinerg... siner..."
- narrator "A voz grave tropeça, cai da escada e vira a Lia no chão."
- lia (panic) "Ai, gente, eu perdi! Ela tava aqui agora! Era a minha Voz de Reunião!"
- maya (neutral) "Você ficou sem respirar por onze segundos. Ela respira, essa outra?"
- lia (grin) "Não! Por isso ela é tão séria!"
- narrator "Ninguém ri da Lia. Ela ri por todo mundo. Dura um pouco mais do que a piada."
- yara (neutral) "Falta um cabo."
- narrator "A voz vem de trás da televisão. Só dá pra ver uma mão, aberta, esperando."
- yara "Na minha mesa. Terceira gaveta. O cabo. Só o cabo."
- mc "Só o cabo. Entendi."
- yara "Só o cabo."

**Cenário:** `pixelneko_data_room`

- narrator "A sala está vazia. A chuva bate na janela. Terceira gaveta."
- narrator "Cabos. Enrolados do menor pro maior, cada um com um elástico. É a gaveta mais bonita que eu já vi."
- narrator "O que eu preciso é o último. Levanto. Embaixo dele tem um plástico transparente."
- narrator "Não é cabo. Eu devia fechar."
- narrator "É um papel. Num canto, dois furinhos de grampo."
- *imagem:* `ranking_print`
- narrator "..."
- narrator "O print do meu ranking. O que foi grampeado no currículo. Três semanas atrás ele estava amassado de ônibus."
- narrator "Agora está liso. Alguém passou a mão nisto muitas vezes. Ou um livro pesado, uma vez, com cuidado."
- mc "{i}('Tá faltando o print', eu falei.){/i}"
- narrator "Ela tinha dito 'não tá'. Tecnicamente, não tava faltando."
- narrator "Não encosto. Ponho os cabos de volta por cima, na ordem. Fecho a gaveta com dois dedos. Ela não faz barulho."

## Cena 4 · A chuva parou

- narrator "Viro. A Maya está na porta, de guarda-chuva fechado."
- narrator "Ela olha a gaveta. Olha a minha mão. Abre a boca."
- narrator "Aí ela olha pra mim."
- maya (neutral) "...A chuva parou."
- narrator "Atrás dela, na janela, a chuva cai com vontade."

### RESPONDER

1. **"Não dizer nada."** *(ação, não vira mensagem)*
   - narrator "Olho pro teto. Ela olha pro teto."
   - maya (neutral) "Três manchas. A do meio parece uma chaleira?"
   - narrator "Nunca fui tão grato a uma chaleira."
2. **"Você viu?"**
   - maya (neutral) "Vi um cabo. Enrolado por alguém cuidadoso."
   - mc "Só o cabo?"
   - maya "Você prefere que eu tenha visto mais?"
   - narrator "Balanço a cabeça. Ela encosta a porta que eu tinha deixado aberta."
3. **"Ainda tá chovendo, Maya."**
   - maya (shock) "Está?"
   - narrator "Um trovão confirma."
   - maya (neutral) "Eu tinha dois assuntos. A chuva era o outro."
- narrator "O celular vibra. Quase largo o cabo."

**NekoSlack:** `yara`

- yara (chat) "Achou o cabo?"

### RESPONDER

1. **"Só o cabo."**
   - narrator "O 'digitando' fica aceso por um minuto inteiro."
   - yara (chat) "Ok."
   - narrator "Num minuto cabe um parágrafo. Ela cortou até sobrarem duas letras."
2. **"Achei."**
   - mc (chat) "Você enrola cabo melhor do que eu arrumo inventário."
   - yara (chat) "É por tamanho."
   - narrator "Eu não tinha perguntado."
   - yara (chat) "Ok."
3. **"Mandar uma foto do cabo."** *(ação, não vira mensagem)*
   - narrator "Tiro três fotos, até a gaveta não aparecer em nenhum canto."
   - yara (chat) "Por que uma foto?"
   - mc (chat) "Pra você ver que é só o cabo."
   - yara (chat) "Ok."

**Cenário:** `pixelneko_meeting_room`

- narrator "A mão continua lá, atrás da televisão. Agora com a Yara junto. Ela se levantou."
- narrator "Entrego o cabo. Ela olha pro cabo. Olha pra mim. Procura alguma coisa na minha cara."

### RESPONDER

1. **"Achei fácil."**
   - yara (blush) "...Ótimo."
   - narrator "Ela liga o cabo de primeira. Desliga. Liga outra vez, pra ter o que fazer."
2. **"Bonita gaveta."**
   - narrator "Ela sai da sala. Volta um minuto depois."
   - yara (neutral) "Tranquei."
   - narrator "Aquela gaveta não tem chave. Eu não digo isso. Ela sabe que eu não digo."
3. **"Só entregar."** *(ação, não vira mensagem)*
   - narrator "Ela pega pela outra ponta. Por um segundo, o cabo fica esticado entre nós dois."
   - yara (blush) "Pode soltar."
   - narrator "Solto. Foi ela que demorou."
- narrator "A televisão acende. Azul, depois branca, depois o primeiro slide. A Lia bate palma pro cabo."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_meeting_room_night`

- narrator "Sete da noite. Sobramos a Maya, eu e a capa da apresentação, do tamanho da parede."
- tela `200 MIL JOGADORES`
- mc "Os novos nunca voltam."
- maya (neutral) "Voltar de onde?"
- narrator "Penso nas canecas do escorredor. Limpas. Ninguém bebeu. Ninguém pousou. Alguém só pôs uma caneca ali."
- mc "Eles não foram embora. Eles nunca estiveram aqui."
- narrator "Ela não concorda nem discorda. Está olhando pra parede. O dourado da capa bate no rosto dela e fica feio."
- narrator "Ela levanta a mão até o número. A sombra do dedo para no primeiro zero."
- maya (sad) "Quem contou esse?"

### Tempo livre · Arquivo, com a Íris

**Cenário:** `pixelneko_archive`

- narrator "A Íris andou pelo arquivo com um rolo de etiquetas. Cada prateleira ganhou uma contagem. Um, dois, três. Um, dois."
- mc "Você tá fazendo `ROW_NUMBER` nas caixas?"
- iris (happy) "Por cidade. Ordenado por data. Ficou encantador."
- narrator "Na primeira prateleira, as caixas vão até o dezenove. Na outra, até o sete."
- narrator "Aí tem seis caixas juntas, num carrinho. Seis etiquetas. Um. Um. Um. Um. Um. Um."
- mc "Essas recomeçam toda hora."
- iris (neutral) "Mudou a cidade, a conta recomeça."
- narrator "Ela alisa a última com o polegar. Não tem segunda visita em nenhuma."
- mc "A daqui pode ganhar um dois."
- iris (neutral) "Pode. ...Eu deixei espaço na prateleira. Foi coincidência."

### Tempo livre · Escada de incêndio, com a Lia

**Cenário:** `pixelneko_stairwell`

- narrator "Ouço a voz antes de ver. Grave. Lenta. De velório."
- lia (neutral) "Prezado extintor. O senhor está sob... grande... pressão."
- narrator "O extintor não nega."
- mc "E ele aceitou?"
- narrator "Ela dá um pulo e bate continência pro extintor."
- lia (panic) "Ele é muito difícil! Não mexe um músculo!"
- mc "Por que você não fala com a sua voz?"
- narrator "Ela limpa o pó do lacre com a manga. Capricha mais do que o lacre precisa."
- lia (grin) "Porque a minha ele já conhece, ué! Com essa ele fica com medo!"
- narrator "Quem está com a mão tremendo é ela. Ajeito a placa do extintor. Agora ele também parece nervoso."
