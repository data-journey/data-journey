# 2.5 · Onze fusos (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch02.md`, episódio 2.5.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** nenhuma escolha paga.
**Quando:** quarta, das 9h às 14h30; tempo livre na hora do almoço.

---

## Cena 1 · A teoria na mão

**Cenário:** `pixelneko_server_room`

- narrator "Quarta, nove da manhã. Dormi três horas. Foram as três horas mais produtivas da minha vida."
- narrator "Tenho uma teoria. Ela é tão boa que eu escrevi antes que fugisse. O papel mais perto era eu."
- narrator "No elevador, ainda mandei um pedido pra Íris: 'Bom dia! Quem é novo?'. Curto, pra caber na pressa."
- narrator "A Yara olha pra minha cara. Depois pro meu braço. Depois pro café que eu estou segurando com a outra mão, com muito cuidado."
- yara (neutral) "O que você tem na mão?"

### RESPONDER

1. **"Mostrar."**
   - narrator "Abro a mão. A teoria vai do dedinho até o pulso. A conclusão dobra a esquina."
   - yara "Tem fonte?"
   - mc "Caneta azul."
2. **"Esconder no bolso."**
   - mc "Nada."
   - lia (grin) "O bolso tá ficando azul!"
   - yara (smug) "Tira daí. Vai borrar a prova."
3. **"Quer segurar pra ler melhor?"**
   - narrator "A Yara considera a mão. Pega uma régua e vira o meu pulso com ela."
   - yara (blush) "Letra péssima. Sobe a manga."
   - lia (panic) "Eu não tô aqui! Eu sou um armário!"
- mc "Três da manhã aqui. Que horas são em Tuvalu?"
- narrator "Ninguém responde. Eu sabia que ninguém ia responder. Ensaiei a pausa no ônibus."
- mc "Seis da tarde! Seis da tarde, Yara! Eles saem do trabalho e vão direto pro Abismo!"
- mc "O Zeca escreveu de madrugada! A praça dele enche às três!"
- lia (excited) "É o povo da ilha chegando em casa!"
- yara (neutral) "Ninguém de lá jogou."
- mc "Ninguém jogou o evento. Mas entrou! Eles entram pra... passear. Depois do expediente."
- yara (explaining) "Dá pra testar. Você precisa da hora de lá a partir da hora daqui."
- mc "Já tenho! Fiz uma função de madrugada. `local_hour`. Passou de vinte e quatro, ela volta pro zero sozinha. Tá no outro arquivo, é só eu pegar."
- narrator "Abro o `local_time.py`. Seleciono tudo. Levo a mão ao Ctrl."
- narrator "Uma caneca desce em cima do teclado. Não bate. Pousa. Exatamente em cima do C."
- yara (neutral) "Não."
- mc "É uma linha."
- yara "Hoje é uma linha. Na semana que vem o relógio muda, você conserta uma, e a outra fica errada. Calada. Ninguém vai lembrar que ela existe."
- yara "Cópia é código órfão. Um dia ele quebra e ninguém vai ao enterro."
- lia (panic) "Quem quer biscoito? Eu quero biscoito! Vamos falar de biscoito!"
- narrator "Ninguém tinha perguntado nada pra ela."
- mc "{i}(Anotado. Com a outra mão.){/i}"
- narrator "A caneca continua em cima do meu Ctrl. Eu não ouso empurrar."

### PERGUNTAR (saída: "Importar")

- **"O que o `import` traz junto?"**
  - yara (explaining) "O arquivo inteiro. Ele lê de cima a baixo e te entrega o que tem dentro."
  - mc "Tudo?"
  - yara (smug) "Até o `print` de teste que você esqueceu lá."
- **"Por que a data vem como texto?"** (abre `which_country`)
  - yara (explaining) "Arquivo só guarda letra. Pra ele, três da manhã é um desenho com dois-pontos."
  - mc "E dá pra perguntar a hora pro desenho?"
  - yara (neutral) "Não. Primeiro vira data. Depois você pergunta."
- **"E a data sabe em que país ela está?"** (`which_country`, só depois de aberta)
  - yara (neutral) "Só se alguém contou pra ela."
  - yara (explaining) "Hora sem fuso é endereço sem cidade. Você chega. No lugar errado."
- **"Você já consertou o lado errado de uma cópia?"**
  - narrator "Ela pega a caneca. Dá um gole comprido demais pra uma caneca daquele tamanho."
  - yara (neutral) "O seu `import` está sem o nome do arquivo."
  - mc "Eu ainda não escrevi o `import`."
  - yara "Então escreve."
  - narrator "A caneca volta pra cima do C."
- **"E se eu copiar só um pedacinho?"**
  - yara (neutral) "Um pedacinho."
  - narrator "Na mesa ao lado, um pacote de biscoito cai no chão. Ninguém tinha encostado nele."
  - yara (smug) "Nem o biscoito concorda."

**→ Guia Mangá: `import`**

**→ Desafio `ch02_import_hour`**

**Cenário:** `pixelneko_server_room`

- narrator "A Yara puxa o teclado dela, digita uma linha e aperta Enter."
- narrator "Estico o pescoço. `from local_time import local_hour`."
- mc "Você tá me importando?"
- yara (blush) "O arquivo. Estou importando o arquivo."

## Cena 2 · Gênio por um minuto

- narrator "Respiro fundo. Passo as 4.100 fichas da ilha pela minha função."
- tela `3h here = 18h in Tuvalu`
- mc "DEZOITO HORAS! Saiu do trabalho! Jantou cedo! ABRIU O JOGO!"
- lia (excited) "VOCÊ É UM GÊNIO! Eu conheço um GÊNIO!"
- narrator "Ela me sacode pelos ombros. O café vai embora. Não faz mal. Gênio não precisa de café."
- narrator "Olho pra Yara. Ela está quase sorrindo. Eu vou lembrar desse 'quase'."
- yara (neutral) "Faz com as outras."
- mc "Que outras?"
- yara "As 611 [CH02_MISSING_NAMES[ch02_missing_name]!t]. Elas também têm país."
- mc "Mas a teoria é da ilha."
- yara "Então não vai doer."
- narrator "Abro o arquivo das 611. Cada uma tem a data em que foi criada. Tento pegar a hora, e o Python me devolve a data inteira."
- yara (explaining) "Isso é texto. Ainda não é data."

**→ Guia Mangá: `dates`**

**→ Desafio `ch02_read_hour`**

## Cena 3 · Onze países

**Cenário:** `pixelneko_server_room`

- narrator "Rodo com todas. As da ilha e as 611. A lista desce devagar, um país de cada vez."
- tela `Tuvalu: 3h`
- tela `Peru: 3h`
- tela `Finland: 3h`
- mc "Não. Espera. Essa é a hora daqui. Falta passar pra hora de lá."
- narrator "Passo. Na Finlândia, oito da manhã. No Peru, uma da madrugada. No Japão, três da tarde."
- mc "Então um cara no Peru acordou à uma, e uma moça na Finlândia pediu licença no meio do expediente..."
- narrator "Ouço a minha voz ficar mais lenta."
- mc "...e todos criaram a conta na mesma hora que o pessoal da ilha."
- yara (explaining) "Onze países. Uma madrugada só. A nossa."
- narrator "Se fosse gente, ia ter manhã. Ia ter hora do almoço. Ia ter alguém que esqueceu a senha às cinco da tarde."
- narrator "Não tem. Tem das três às quatro. Mais nada."
- narrator "Ninguém em Tuvalu saiu do trabalho. A ilha nem sabe que a gente existe."

### RESPONDER

1. **"Eu estava certo por um minuto."**
   - yara (neutral) "Cinquenta segundos."
   - mc "Você cronometrou?"
   - yara "Foi um bom tempo."
2. **"Vou guardar pra outra ilha."**
   - lia (grin) "Tem um monte! Uma há de dar certo!"
3. **"Refaz, eu quero ver cair de novo."**
   - narrator "A Yara roda de novo. Três. Três. Três. Cai igual. Com a mesma elegância."
   - yara "Satisfeito?"
   - mc "Foi melhor da segunda vez."
- narrator "Pego um lenço e esfrego a mão. A teoria não sai. Esfrego com álcool. Agora ela está brilhando."
- mc "A caneta era boa."
- lia (neutral) "Ela precisa de um nome. Toda teoria que morre merece um."

### RESPONDER

1. **"Abismo Depois do Expediente."**
   - lia (excited) "É nome de banda! O primeiro disco é triste!"
   - yara (smug) "E o último."
2. **"Rascunho 1."**
   - yara "Um?"
   - mc "Vai ter outros."
   - narrator "A Yara empurra a caneca dela dois centímetros pro lado. Agora cabe a minha."
3. **"Não quero dar nome. Eu me apego."**
   - lia "Um minuto de silêncio, então."
   - yara "Quinze segundos. Eu conto."
   - narrator "Ela conta mesmo. Bem baixinho."
- lia (neutral) "Toma. Biscoito de velório. É o mesmo de sempre, só que a gente mastiga devagar."

### PERGUNTAR (saída: "Mastigar devagar")

- **"O que acontece se eu mudar o arquivo importado?"**
  - lia (explaining) "Muda pra todo mundo que importa! Na próxima vez que rodar, já vem o novo!"
  - mc "Tipo patch: sai pra todo servidor. E se eu estragar?"
  - lia (grin) "Vem estragado pra todo mundo! Mas pelo menos você conserta num lugar só!"
- **"Por que você fala de biscoito quando fica nervosa?"**
  - lia (panic) "Eu não fico nervosa! Quer biscoito?"
  - narrator "Espero. Ela olha pro que tem na mão, como se ele tivesse contado alguma coisa."
  - lia (neutral) "...Biscoito nunca pergunta de volta."
- **"Quem joga às três da manhã?"** (abre `eleven_at_once`)
  - lia (grin) "Padeiro! Mãe de bebê! Eu!"
  - mc "E vocês respondem o bom dia do Zeca?"
  - lia (neutral) "Às três da manhã eu dou bom dia até pro micro-ondas."
- **"E onze países de uma vez?"** (`eleven_at_once`, só depois de aberta)
  - lia (neutral) "Aí é festa. E ninguém chamou a gente."
  - yara "Nem o Zeca."
- **"Foi muito feio, eu defender a ilha?"**
  - lia (excited) "Foi lindo! Errado, mas com mapa!"
  - lia (neutral) "Eu queria que alguém defendesse código meu assim."
  - narrator "Ela já está rindo quando termina a frase. Começou a rir um pouco antes da hora."

- narrator "Onze países. Viro a folha da Yara e tento pensar numa pergunta que não seja bonita. Só útil."

### RESPONDER

1. **"Quem trabalha às três da manhã?"**
   - lia (grin) "Eu!"
   - yara (neutral) "Às três você joga."
   - lia "Com muita dedicação!"
2. **"O que mais acontece às três da manhã?"**
   - yara (explaining) "Aqui? Manutenção. Backup. Nada que crie conta."
   - narrator "Ela para de escrever no meio da palavra 'nada'. Depois termina."
3. **"Contar os países nos dedos."**
   - narrator "Brasil não. Tuvalu, Peru, Finlândia, Japão... No décimo, acabam os dedos."
   - narrator "A Lia estende o dela. O indicador, com um band-aid de gatinho."
   - lia "Onze."
- narrator "A Yara arranca a folha, dobra e guarda no bloquinho. Não risca nada."
- yara "Entraram todas na mesma hora. Falta saber se voltaram."

## Cena 4 · Destinatário errado

- narrator "Estou lavando a mão pela quarta vez quando o celular vibra. É uma mensagem da Yara. Ela está a dois passos de mim."

**NekoSlack:** `yara`

- ticket (chat) "Chamado 'Tá quente aqui': em análise. Temperatura medida: 16 graus. O solicitante confirma o calor?"
- narrator "Eu leio. Ela vê que eu li. Ela vê o que mandou."
- yara (chat) "Destinatário errado. Apaga."

### RESPONDER

1. **"Confirma?"**
   - narrator "A bolinha dela fica cinza. Levanto a cabeça: ela está ali, a dois passos de mim, offline."
   - narrator "Três minutos depois, a bolinha volta."
   - yara (chat) "Em análise."
2. **"Apagado. E eu confirmo o calor."**
   - yara (chat) "Você está de casaco."
   - narrator "Ela não virou a cabeça pra saber."
3. **"Dezesseis é quente?"**
   - yara (chat) "Depende do dia."
   - narrator "A Lia passa entre nós dois soprando as mãos. A Yara acompanha com os olhos e fica offline por três minutos."
- narrator "O visor da parede marca 16. Eu tiro o casaco. Por solidariedade."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_server_room`

- narrator "Duas e meia da tarde. A Yara está parada na frente dos servidores, com o bloquinho aberto na página nova."
- yara (neutral) "Elas chegaram de madrugada. Alguma voltou no dia seguinte?"
- mc "Pedi a lista pra Íris hoje cedo."
- yara "Então pergunta pro servidor também. Duas fontes."
- mc "Pro servidor? Ele responde?"
- narrator "Ela encosta dois dedos na porta do rack. Lá dentro, uma luzinha verde pisca sem parar."
- yara (explaining) "O servidor do jogo. Ele anota todo mundo que entra."
- mc "Tipo um porteiro?"
- yara (smug) "Um porteiro que nunca resumiu nada na vida."
- narrator "Olho pra minha mão. Ainda dá pra ler 'Tuvalu'."
- narrator "Esfreguei mais três vezes. A teoria só saiu na quinta."

### Tempo livre · Terraço, com a Lia

**Cenário:** `pixelneko_rooftop`

- lia (explaining) "Tirar tinta da mão é fácil! Você precisa de guardanapo e fé!"
- narrator "Ela molha o guardanapo no café, pega a minha mão e esfrega até sair espuma de café."
- mc "Tá saindo?"
- lia (neutral) "Tá espalhando. Mas com fé."
- narrator "Ela para no 'seis da tarde', bem no meio da palma. Passa em volta. Não esfrega em cima."
- mc "Faltou ali."
- lia (grin) "Essa parte tava certa! Lá eram seis da tarde mesmo!"
- narrator "Vou andar o resto do dia com um horário tatuado na mão."

### Tempo livre · Sala de servidores, com a Yara

**Cenário:** `pixelneko_server_room`

- narrator "Atrás do último rack tem uma parede que eu nunca tinha visto. São três relógios. Dois têm etiqueta: Tóquio e Lima."
- mc "Você pendurou isso hoje?"
- yara (neutral) "Estavam aqui. Da época em que alguém achou que ia ficar bonito."
- narrator "Comparo com o celular. Tóquio parou. Lima anda pra trás."
- mc "Algum tá certo?"
- yara (smug) "Um."
- mc "Qual?"
- yara "Descobre. Você já tem a função."
- narrator "Fico ali vinte minutos, contando nos dedos. É o do canto, sem etiqueta. Marca a hora daqui."
