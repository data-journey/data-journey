# 3.2 · A caneca existe (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch03.md`, episódio 3.2.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** só a escolha da etiqueta na caneca paga: Íris +2 em qualquer opção.
**Quando:** segunda, das 14h às 16h30; tempo livre no fim da tarde.

---

## Cena 1 · Senha número um

**Cenário:** `pixelneko_archive`

- narrator "Terceiro andar, duas da tarde. Não tem janela. Cheira a papelão e a lápis recém-apontado."
- narrator "No fundo, duas caixas de arquivo viraram um guichê. Tem um carimbo, uma campainha e um rolo de senhas."
- narrator "Uma seta manda retirar a senha. Retiro. Olho pra trás, pra ver se alguém quer passar na frente. A fila sou eu."
- iris (neutral) "Senha número um."
- narrator "Ela olha pra esquerda. Olha pra direita. Eu estou a um metro dela."
- iris "...Número um?"
- mc "Sou eu."
- iris (happy) "Boa tarde. Em que posso ajudar?"
- narrator "Entrego a ficha. Passei o almoço inteiro nela."
- mc "Eu quero os suspeitos."
- iris (neutral) "Eu quero uma janela. Seja específico."
- narrator "O carimbo desce."
- tela `VAGO`
- mc "Tá. Os esquisitos. Por favor."
- narrator "Ela pensa. Molha o carimbo. Alinha com a borda do papel. Desce mais devagar."
- tela `VAGO`

### RESPONDER

1. **"Quero os que me dão uma sensação ruim."**
   - iris (neutral) "Eu arquivo por letra. 'Ruim' fica entre 'rude' e 'ruivo'."
   - mc "E tem alguém lá?"
   - iris "Um 'ruidoso'. Não é o seu."
2. **"O que falta no meu pedido?"**
   - iris (happy) "Falta eu conseguir reconhecer um deles na rua."
   - narrator "Abro a lista dos presentes. Passo o dedo nos apelidos, um por um. O dedo começa a repetir o mesmo caminho."
3. **"Retirar outra senha."** *(ação, não vira mensagem)*
   - tela `2`
   - iris (neutral) "Número dois. Boa tarde. Em que posso ajudar?"
   - mc "Sou eu. Fiz reroll da senha."
   - narrator "Ela me atende do zero. O número dois, por algum motivo, recebe um sorriso."
- mc "Os apelidos. Todos começam com o mesmo pedacinho. E são sempre os mesmos países."
- iris (happy) "Você já sabia. Só não tinha contado para o papel."
- narrator "O carimbo fica no ar. Ela está esperando a ficha nova."

### PERGUNTAR · Íris (saída: "Entregar o pedido certo")

- **"O que o `%` faz no `LIKE`?"** (abre `both_sides`)
  - iris (explaining) "Guarda o lugar do que você ainda não sabe. Cabe uma letra, cabem vinte, cabe nenhuma."
  - mc "Uma cadeira vazia."
  - iris "Sim. E onde você põe a cadeira decide quem senta."
- **"E se eu puser cadeira dos dois lados?"** (`both_sides`, só depois de aberta)
  - iris (neutral) "Então a palavra pode estar no começo, no meio ou no fim."
  - iris "Virá muita gente. Eu teria de comprar mais senhas."
- **"E por que os países vão numa lista?"**
  - iris (explaining) "Porque você aceita mais de um. O `IN` fica na porta com a lista de convidados."
  - mc "E se eu esquecer alguém, como já esqueci em convite de raid?"
  - iris (neutral) "Ele fica do lado de fora, e a festa parece completa."
- **"Você sempre atende com senha?"**
  - iris (neutral) "Sempre."
  - narrator "O rolo de senhas está gordo. Falta um pedacinho de nada."
  - mc "E quando só vem uma pessoa?"
  - iris "A fila anda muito bem."
- **"Qual a diferença entre o primeiro *VAGO* e o segundo?"**
  - narrator "Ponho os dois papéis lado a lado. No segundo, o carimbo está reto e bem no meio."
  - iris (blush) "No segundo você disse 'por favor'."

- iris (explaining) "Primeiro: diga o que falta. Segundo: diga em que ordem. Terceiro: obrigada."
- mc "Obrigado eu?"
- iris (neutral) "Obrigada eu. O terceiro é meu."

**→ Guia Mangá: `in_like`**

**→ Desafio A · `LIKE`** *(o começo do apelido; a lista de países em `IN` já vem escrita)*

- narrator "A ficha volta pro guichê. Ela lê com uma régua embaixo da linha. Troca de carimbo."
- tela `ATENDIDO`
- narrator "Nunca um carimbo me deixou tão feliz. Nem o do passaporte da copa."
- mc "Posso ficar com a ficha?"
- iris (neutral) "Não."
- iris (blush) "Posso fazer uma cópia."

## Cena 2 · A caneca existe

- narrator "Enquanto a máquina roda, ela abre a gaveta das etiquetas. Etiqueta o grampeador. Etiqueta a cadeira em que eu estou sentado, com muita licença."
- narrator "Aí vê a minha caneca. Agora ela tem porta-copo. Eu aprendo."
- narrator "A Íris gira a caneca até achar o lado bom. Cola. Alisa com o polegar."
- *imagem:* `labelled_mug`
- tela `CANECA. De: [player_name].`

### RESPONDER

1. **"Agora ela existe oficialmente."**
   - *Íris +2*
   - iris (happy) "Ela existia. Agora ela consta."
   - narrator "Ela endireita a etiqueta, que estava reta."
2. **"Põe uma em você também."**
   - *Íris +2*
   - narrator "Ela escreve 'Íris'. Descola. Olha pra manga, pro bolso, pro dorso da mão."
   - iris (blush) "Eu não sei onde fica a minha frente."
   - narrator "A etiqueta passa a tarde na ponta do dedo dela."
3. **"E se eu quebrar?"**
   - *Íris +2*
   - iris (neutral) "Eu guardo os cacos."
   - iris "Numerados."
- narrator "O olho dela desce pro meu peito. Pro crachá. É o mesmo de plástico do Open House, com o gato sorrindo."
- narrator "Ela confere alguma coisa no computador. Escreve. Cola bem embaixo do gato."
- *imagem:* `badge_label`
- tela `provisório`
- mc "Ha! Boa."
- narrator "Espero ela rir também."
- mc "...Mas eu assinei contrato. Duas sextas atrás."
- iris (neutral) "O contrato subiu. O cadastro ainda diz isto. Eu só copio."
- mc "E quando muda?"
- iris "Quando alguém atualizar. Até lá, é melhor estar escrito do que não estar."
- narrator "Puxo o cantinho da etiqueta com a unha. Nem se mexe. A Íris cola pra durar."

## Cena 3 · A escada

- narrator "A impressora cospe a primeira lista curta da minha carreira. Cabe numa folha."
- narrator "São presentes de gema, com a hora do lado. As horas pulam pra frente e pra trás, igual a chat da guilda em dia de patch."
- mc "Não tô vendo nada."
- iris (explaining) "Está tudo aí. Só ninguém pediu que fizessem fila."
- mc "O banco não entrega em fila?"
- iris "Ele entrega. A fila é você quem pede."

**→ Guia Mangá: `order_by`**

**→ Desafio B · `ORDER BY`** *(os presentes em ordem de hora)*

- tela `03:11:02\n03:11:05\n03:11:08\n03:11:11`
- narrator "Dois. Cinco. Oito. Onze."
- narrator "Desço a folha com o dedo. De três em três segundos, até o pé da página. Viro. Continua no verso."
- mc "É uma escada."
- iris (neutral) "Os degraus têm todos a mesma altura."
- mc "Ninguém dá presente assim. Gente para. Gente erra o botão. Gente escreve 'parabéns'."
- narrator "Ela põe a régua em cima da coluna das horas. Nenhuma sai da linha."
- iris (sad) "Ninguém escreveu 'parabéns'."
- mc "É uma máquina."

## Cena 4 · Com as duas mãos

**Cenário:** `pixelneko_break_room_day`

- narrator "Desço pra contar. A Lia está na cafeteira. A Yara está ao lado, com uma folha impressa e uma caneta vermelha."
- narrator "Paro na fita dos dois metros. A caneca vem na frente do corpo, pra mostrar a etiqueta."
- lia (panic) "Ela etiquetou a sua caneca?! Eu te dei CAFÉ! O café tava DENTRO!"
- narrator "A Yara lê a etiqueta. Lê de novo. Abaixa a folha."
- yara (neutral) "Objeto identificado. Dono identificado."
- mc "Isso é bom?"
- yara "Se cair, eu sei de quem foi."
- narrator "Ela olha pra fita. Pra mim. Pra cafeteira, como quem pede a opinião dela."
- yara "Pode segurar a xícara. Enquanto a Lia opera."
- mc "Segurar?"
- yara "Segurar. Com as duas mãos."
- narrator "Cruzo a fita. Nenhum alarme toca. A Lia cantarola uma marcha solene."
- *se `ch00_first_impression` for `CH00_IMPRESSION_COFFEE`:*
- yara (smug) "A vaga continua sendo de Dados."
- narrator "A xícara é branca, pequena e vale mais do que o meu tênis. Estendo os braços."

### RESPONDER

1. **"Em concha, como um passarinho."** *(ação, não vira mensagem)*
   - yara (neutral) "Ela não voa."
   - lia (grin) "Comigo já voou!"
   - narrator "A Yara guarda essa informação. Dá pra ver onde."
2. **"Com os braços esticados, longe do corpo."** *(ação, não vira mensagem)*
   - yara (neutral) "Por que tão longe?"
   - mc "Se der acidente, quero distância dele."
   - yara (smug) "Você é o acidente. Aproxima."
3. **"Segura comigo? Só pra calibrar."**
   - narrator "A Yara põe dois dedos embaixo da xícara. Corrige um milímetro. Os dedos ficam."
   - lia (neutral) "Gente, já tá nivelado faz um tempão."
   - yara (blush) "...Calibrada. Pode soltar. Eu. Eu é que solto."
- yara (neutral) "Se inclinar, eu vejo."
- narrator "O café cai em fio. Não pisco. Meu contrato tem quatro páginas. A caneca foi quem me convenceu."
- narrator "Com as minhas mãos ocupadas, a Yara levanta a folha na altura do meu nariz. É a minha consulta. Está mais vermelha do que preta."
- yara "Quatorze comentários."

### PERGUNTAR · Yara (saída: "Devolver a xícara. Inteira.")

- **"Por que ordenar mostrou a escada?"** (abre `no_order`)
  - yara (explaining) "Ela já estava lá. Você só parou de olhar os degraus embaralhados."
  - mc "Eu tava pisando nela e procurando a escada."
- **"O banco não devolve em ordem sozinho?"** (`no_order`, só depois de aberta)
  - yara (neutral) "Não. Às vezes parece que sim."
  - yara "É o pior caso. Você confia, e um dia ele muda."
- **"Os quatorze comentários são bons?"**
  - yara (neutral) "Um é sobre a consulta."
  - mc "E esse, é bom?"
  - yara (smug) "É o mais curto."
  - narrator "Olho pra Lia, que traduz Yara. Ela faz um joinha embaixo da bancada."
- **"Máquina dá presente?"**
  - yara (neutral) "Máquina cumpre horário. Um a cada três segundos."
  - mc "Nem eu faço missão diária nesse ritmo. E gente?"
  - yara "Gente espera o 'obrigado'."
- **"Você leu a etiqueta duas vezes. Por quê?"**
  - yara (neutral) "Letra pequena."
  - narrator "A etiqueta tem sete centímetros. Dá pra ler do elevador."
  - yara (blush) "Cotovelo pra dentro."

- narrator "Devolvo a xícara. Ela confere a asa, o fundo e a borda. Devolve um aceno de um milímetro."
- narrator "Aí eu leio a folha. O comentário um é 'ok'. Do dois ao quatorze, é tudo sobre a letra da etiqueta que a Íris grudou no canto da página."
- tela `#2: esse 'a' está inclinado.\n#3: continua inclinado.`

### RESPONDER

1. **"Responder um por um."** *(ação, não vira mensagem)*
   - narrator "Escrevo 'ciente' treze vezes. Na nona, a minha letra também inclina."
   - yara (neutral) "Agora são quinze."
2. **"Obrigado pelo carinho."**
   - yara (neutral) "Que carinho."
   - lia (grin) "O meu código só ganha 'não'! Treze comentários é carta de amor!"
   - yara (blush) "São sobre a letra."
3. **"Responder só ao que é sobre a consulta."** *(ação, não vira mensagem)*
   - mc "Ao número um: obrigado."
   - yara (smug) "Achou rápido."
   - narrator "Acho que os outros treze eram o esconderijo."

**NekoSlack:** `random_memes`

- narrator "O celular vibra. É uma foto da Lia, tirada agora, a dois passos de mim. Ela tem uma etiqueta colada na testa."
- tela `HUMANA (cafeinada)`

### RESPONDER

1. **"Prazo de validade?"**
   - lia (chat) "até a próxima xícara!!"
   - iris (chat) "Primeiro: conservar em local seco. Segundo: ela não conserva."
2. **"Combina."**
   - lia (chat) "com a testa ou com a alma??"
   - mc (chat) "Com a cafeteira."
   - narrator "Ela troca a foto do perfil. Agora é a etiqueta, com um pedaço de sobrancelha."
3. **"Quem preencheu a ficha?"**
   - iris (chat) "Eu. A interessada pediu 'lendária'. Faltou comprovante."
   - lia (chat) "o comprovante tá na foto!!"
- dora (chat) "quero uma! pode ser mais *uau*? até as 16h07"
- iris (chat) "'Uau' não é uma categoria."
- dora (chat) "ainda 💛"

## Tempo livre

## Gancho

**Cenário:** `pixelneko_archive`

- narrator "Seis da tarde. Volto ao terceiro andar pra devolver a folha. Retiro a senha número três. Ela me olha como se a tarde tivesse sido um sucesso."
- mc "Só uma coisa. Posso tirar a lista de países do pedido? Quero ver quem mais tava na escada."
- iris (neutral) "Pode. Você deixou alguém do lado de fora?"
- narrator "Ela roda. A folha sai. Depois sai outra folha."
- mc "Dobrou. É a mesma escada, com o dobro de gente."
- narrator "As que entraram agora têm o mesmo começo de apelido e a mesma pressa. No campo do país, não tem nada."
- narrator "Metade delas. Em branco. Quem é que entra num jogo e esconde de onde veio?"
- narrator "Abro o caderno e escrevo bem grande. 'SEM PAÍS = CULPADO'. Sublinho duas vezes."
- narrator "Uma mão aparece por cima do guichê."
- narrator "A Íris pega a tampa dourada da minha caneta. Encaixa. Aperta até fazer clique."
- iris (neutral) "Amanhã, às nove e meia. No depósito de brindes."
- mc "Por quê?"
- iris "Porque lá há três caixas que eu gostaria que você conhecesse antes de escrever mais alguma coisa."

### Tempo livre · Mesa da Lia

**Cenário:** `pixelneko_data_room`

- narrator "A Lia está deitada em cima do próprio notebook, de braços abertos."
- lia (panic) "Ela vem aí! Com a prancheta! Ela quer catalogar os adesivos!"
- mc "Qual é o problema?"
- lia (neutral) "Ela vai perguntar o que é cada um. E tem o da purpurina."
- narrator "Sento na tampa da mesa, entre ela e a porta. A Íris passa. Anota. Vai embora."
- mc "O que ela escreveu?"
- narrator "A Lia estica o pescoço e lê o papelzinho que ficou na ponta da mesa."
- lia (neutral) "'Trinta e oito adesivos. Um não quis falar.'"
- lia (blush) "...Ela respeitou o da purpurina."

### Tempo livre · Sala de servidores, com a Yara

**Cenário:** `pixelneko_server_room`

- narrator "A Yara está com a lanterna na boca, atrás do rack. Tira pra falar."
- yara (neutral) "Quantas você ganhou?"
- mc "Quantas o quê?"
- yara "Etiquetas."
- mc "Duas. Uma na caneca, uma no crachá. Por quê?"
- yara (neutral) "Por perguntar."
- narrator "Ela põe a lanterna de volta na boca. A luz sobe pela minha camisa, para no 'provisório' e fica um pouco."
- mc "Você ganhou alguma?"
- narrator "A lanterna aponta pra porta do rack três. Tem uma etiqueta velha ali, amarelada, quase solta: 'Yara. Não mexer.'"
- mc "É no servidor ou é em você?"
- yara (smug) "Ela nunca especificou."
