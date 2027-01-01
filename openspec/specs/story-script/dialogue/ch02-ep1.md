# 2.1 · Terceira linha (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch02.md`, episódio 2.1.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única. Nada aqui paga pontos.
**Quando:** segunda, das 9h às 9h31 na sala de reunião; tempo livre antes do almoço.

---

## Cena 1 — linha três

**Cenário:** `pixelneko_meeting_room`

- narrator "Segunda, nove horas. O projetor ronca em cima da mesa e cheira a poeira quente."
- narrator "O meu crachá ainda é o provisório. O contrato está na pasta. No bolso da camisa, uma caneta nova, comprada pra assinar coisas."
- narrator "Ninguém me pediu pra assinar nada. Mas ela está aqui."
- narrator "A caixinha de som pisca no meio da mesa. Do outro lado estão o Bento e a Dora, que cuida dos eventos."
- bento "Bom dia, família! Cadê o meu relatório novo? O que se escreve sozinho!"
- yara (neutral) "Ele roda sozinho. A função se chama `[ch01_function_name]`."
- narrator "Ela disse em voz alta. Sem piscar. Numa reunião. O nome que eu escolhi na quinta."
- narrator "Arrumo a postura. A cadeira range por mim."
- tela `server_1: 4410`
- narrator "Linha um, certa."
- tela `server_2: 4873`
- narrator "Linha dois, certa. A Lia me cutuca com o pé, por baixo da mesa."
- tela `server_3: ValueError`
- narrator "A parede inteira fica vermelha. São dois metros de vermelho."
- narrator "O meu nome não aparece no erro. Procurei duas vezes."

### RESPONDER

1. **"A função é minha. O erro também."**
   - narrator "Ninguém fala. O projetor ronca."
   - narrator "A Yara puxa a cadeira do lado dela uns dez centímetros. É onde eu devo sentar."
2. **"Posso ler o erro em voz alta?"**
   - yara (neutral) "Pode. Deve."
   - mc "'ValueError: invalid literal for int...'"
   - narrator "Na caixinha, palmas. São da Dora. Ela acha que faz parte da apresentação."
3. **"Lia, o café."**
   - lia (grin) "Eu tô com a tampa solta! É só piscar! Pisca!"
   - narrator "O copo já está inclinado em cima do projetor."
   - narrator "A Yara tampa o copo com a mão. Ela nem virou a cabeça."

## Cena 2 — o pôster

- bento "Gente, esse vermelho é o tema do evento? A gente consegue ele no pôster?"

### RESPONDER

1. **"Consegue. Mas vem com o erro junto."**
   - bento "Edição limitada! Adorei!"
   - narrator "Do lado da Dora vem barulho de teclado. Ela anotou."
   - yara (neutral) "Não anota, Dora."
2. **"É vermelho de susto. Não tem em catálogo."**
   - bento "Então a gente registra! Vermelho Susto!"
   - lia (grin) "Eu uso essa cor desde que entrei aqui!"
3. **"Bento, isso é um problema."**
   - narrator "A caixinha de som pensa."
   - bento "E ele combina com dourado?"
   - mc "...Combina."
- narrator "Olho pra Yara. É agora que ela salva a gente."
- narrator "Ela vira o notebook pra mim. O cabo do projetor vem junto, arrastando."
- yara (neutral) "Na sexta ela passou com os dados de sexta. Hoje chegaram dados de hoje."
- mc "Mas ela passou no teste. Passou em todos."
- yara "Passou em todos os testes que você imaginou. O dado não te consultou."

*Se `ch00_first_impression` for "me testa agora":*

- yara (smug) "Você pediu teste no primeiro dia. Esse foi o segundo."

*Em todos os casos:*

- narrator "Última linha primeiro. Isso eu sei fazer."
- tela `ValueError: invalid literal for int() with base 10: ''`
- mc "Tem duas aspas no fim. Sem nada dentro."
- lia (explaining) "É a ficha de alguém! No lugar das partidas veio um texto vazio! E o `int` não sabe transformar vazio em número!"
- mc "Uma ficha. Uma ficha parou o relatório inteiro."
- bento "Eu posso ajudar? Eu posso ligar pra essa ficha!"
- yara (explaining) "Não precisa. Ele vai pôr uma rede."

**→ Guia Mangá: `try_except`**

**→ Desafio `ch02_skip_blank`**

- tela `server_3: 4306 skipped: 1`
- narrator "O vermelho some da parede. Linha quatro. Linha cinco. A função vai até o nove e nem olha pra trás."
- lia (excited) "Passou! Passou por cima! Igual boss com a mecânica errada!"
- yara (neutral) "Ela pulou uma e disse que pulou. É isso que eu quero ler todo dia."

## Cena 3 — seiscentos e onze

- bento "E dá pra saber o nível desse pessoal? A Dora quer dar prêmio por nível!"
- narrator "Dá. É só pedir o campo `level`. Eu escrevo, eu aperto, eu sorrio pra caixinha."
- tela `KeyError: 'level'`
- narrator "Dois metros de vermelho. De novo. Eu ainda estava sorrindo."
- bento "Olha ele aí! O Susto voltou!"
- mc "Isso é outro erro. Este tem nome."
- lia (explaining) "Esse é pior que bilhete em branco! Nessa ficha o campo `level` nem existe! Não tem nem a gaveta!"
- mc "Quem entra no jogo sem ganhar um nível?"
- narrator "Ela abre a boca. Fecha. Olha pra Yara."
- yara (neutral) "Primeiro a gente vê quantas são. Depois pergunta quem."

**→ Guia Mangá: `get_default`**

**→ Desafio `ch02_missing_level`**

- tela `no level: 611`
- narrator "Seiscentas e onze. Até ontem elas não apareciam em lugar nenhum. Agora estão numa linha só, e a parede está branca."
- narrator "A Yara destampa a caneta do quadro."
- yara (neutral) "Precisa de um nome pra elas. Você achou."

### RESPONDER

1. **"Incompletas."**
   - narrator "Ela escreve. `611 incompletas`. Letra pequena, no canto."
   - yara "Serve. Diz o que falta e não inventa motivo."
2. **"Tímidas."**
   - narrator "Ela escreve. `611 \"tímidas\"`. As aspas são maiores que a palavra."
   - lia (grin) "Oi, tímidas! Aqui ninguém morde! Só a função!"
3. **"Sem nível."**
   - narrator "Ela escreve. `611 sem nível`. Letra pequena, no canto."
   - lia (neutral) "Parece nome de time que perde e é feliz."
- narrator "Ela tampa a caneta. Não apaga. Ela sempre apaga o quadro antes de sair."
- bento "Maravilha! Vocês consertaram ao vivo! Igual programa de culinária!"
- narrator "A caixinha faz *plim*. O Bento e a Dora desligam."

## Depois da chamada

- narrator "A Yara fica. Enrola o cabo do projetor em oito, como quem guarda uma cobra."

### PERGUNTAR · Yara (saída: "Ajudar com o projetor")

- **"Por que não testar com todos os dados?"**
  - yara (explaining) "Dá pra testar com todos os de ontem. Os de amanhã ainda não nasceram."
  - mc "Então é sempre entrar no chefe sem saber que golpe ele tem?"
  - yara "Dá pra ter um plano. Testa a ficha boa, a torta e a vazia. Você só convidou a boa."
- **"`try` não é esconder o erro?"** (abre `net_everywhere`)
  - yara (explaining) "É uma rede embaixo do trapézio. A ficha cai, o espetáculo continua."
  - mc "E quem caiu? O grupo termina a raid e nem percebe?"
  - yara (neutral) "Alguém anota. Rede sem contagem é tapete."
- **"E se eu puser rede em tudo?"** (`net_everywhere`, só depois de aberta)
  - yara (neutral) "Aí você nunca mais descobre quem não sabe voar."
  - narrator "Ela olha pro cabo, como se ele é que tivesse falado."
- **"Você ficou brava?"**
  - narrator "Ela dá mais uma volta no cabo. O cabo já tinha acabado."
  - yara (neutral) "Eu ficaria brava se tivesse saído verde."
  - mc "Isso é um não?"
  - yara (smug) "É um não com termos de uso."
- **"Por que me deu o notebook em vez de consertar?"**
  - yara (neutral) "Eu ia levar trinta segundos."
  - mc "Eu levei nove minutos. Já derrubei dragão em menos."
  - yara "E na próxima?"
  - narrator "Na próxima eu começo pela última linha. Ela lê isso na minha cara e vai guardar o cabo."

- narrator "Seguro o projetor enquanto ela fecha a tampa. Ele ainda está quente."
- narrator "Antes de sair, ela copia o 611 num papelzinho. De tarde ele já está no quadro da sala de dados, na mesma letra pequena."
- narrator "A Lia passa pano na mesa, no lugar exato em que o café ia cair. Está seco."

### PERGUNTAR · Lia (saída: "Devolver o pano")

- **"`None` e texto vazio são iguais?"** (abre `no_field`)
  - lia (explaining) "Não! Texto vazio é um bilhete em branco. Alguém te entregou! Só não escreveu!"
  - lia (neutral) "`None` é a mão vazia. Nem bilhete teve."
  - mc "Baú vazio e baú nenhum. O Python sabe a diferença?"
  - lia (grin) "Sabe e se ofende diferente com cada um!"
- **"E se eu pedir um campo que a ficha não tem?"** (`no_field`, só depois de aberta)
  - lia (explaining) "Com colchete, ele faz um escândalo! Com `.get`, vai lá, procura e volta de mão vazia. Educadíssimo!"
  - mc "Eu prefiro o educado."
  - lia (neutral) "Depende! O educado volta quietinho e ninguém sabe que faltou gente! O escândalo eu ouço da copa!"
- **"Você ia derramar mesmo?"**
  - lia (grin) "Eu já tinha escolhido o ângulo!"
  - mc "Num projetor? Por mim?"
  - lia (neutral) "...Era café de ontem. O de hoje eu pensava mais um pouco."
- **"611 é muito?"**
  - lia (grin) "Perto de todo mundo que joga? É farelo!"
  - narrator "Ela olha pro canto do quadro. O 611 está lá, sozinho, na letra da Yara."
  - lia (neutral) "Só que ela não apagou. Ela apaga até desenho de gatinho."

- narrator "Na porta, ela aponta pro meu bolso."
- lia (grin) "Pra que essa caneta? Tem até tampinha dourada!"

### RESPONDER

1. **"Comprei pra assinar coisas."**
   - lia (neutral) "Que coisas?"
   - mc "Ninguém trouxe nenhuma ainda."
   - lia (grin) "Deixa ela à vista! Vai que atrai!"
2. **"Pra te dar meu autógrafo. Você é a primeira da fila."**
   - narrator "Ela estende o copo de papel, séria, com as duas mãos. A caneta não pega. O copo está suado."
   - lia (grin) "Nem a tinta aguenta esse café!"
   - mc "Fico te devendo."
   - lia (blush) "...Eu cobro, hein."
3. **"É da sorte."**
   - yara (smug) "Estreou hoje?"
   - mc "Estreou."
   - narrator "Olhamos os três pra parede onde estava o vermelho. Guardo a caneta no bolso de dentro."
- narrator "Os celulares vibram no mesmo segundo."
- bento (chat) "Adorei o suspense da linha três! 🚀"

### RESPONDER

1. **"Foi ensaiado."**
   - bento (chat) "Eu sabia! Que timing! 👏"
   - yara (chat) "Ninguém me avisou do ensaio."
2. **"Não foi ensaiado."**
   - bento (chat) "Eu sabia! Que timing! 👏"
   - mc "Ele leu o 'não'?"
   - lia (grin) "Ele leu o 'ensaiado'! Já é bastante!"
3. **"A linha quatro é bem mais calma."**
   - bento (chat) "Já quero a quatro! 🍿"
   - dora (chat) "a quatro sai que horas?"
   - mc "...Logo depois da três."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_data_room`

- narrator "Volto pra minha mesa. Encosto a caneta no monitor, à vista. Vai que atrai."
- dora (chat) "oi! amei o vermelho. preciso do ranking do evento até 16h47"
- mc "Dezesseis e quarenta e sete. Quem marca hora quebrada?"
- dora (chat) "mandei a lista! só falta pôr em ordem 💛"
- narrator "Abro a lista. Tem gente com quarenta pontos em cima de gente com nove mil."
- narrator "Não está por pontos. Não está por nome. Não está por nada."
- mc "{i}(Parece a fila do banheiro da raid.){/i}"

### Tempo livre · Sala de servidores, com a Yara

**Cenário:** `pixelneko_server_room`

- narrator "Faz frio. As luzinhas piscam em verde, cada uma no seu ritmo."
- narrator "A Yara está de pé na frente de um monitor pequeno. Na tela, a minha função. Ela roda de novo. E de novo."
- mc "Quebrou?"
- yara (neutral) "Estou tentando."
- narrator "Ela me mostra os dados. Um nome de trezentas letras. Partidas: 'muitas'. Uma ficha que é só um espaço."
- mc "Quem escreve 'muitas'?"
- yara (explaining) "Eu. Agora há pouco. Alguém ia escrever um dia."
- tela `total: 0 skipped: 3`
- narrator "Ela lê o resultado duas vezes."
- yara (smug) "Pulou as três. E contou."
- mc "Isso foi um elogio?"
- yara (neutral) "Foi um log."
- narrator "Ela fecha a janela. Antes, salva o arquivo dos dados ruins numa pasta com o nome da minha função."

### Tempo livre · Copa, com a Lia

**Cenário:** `pixelneko_break_room`

- narrator "A cafeteira está fazendo o barulho de sempre, de quem reclama e obedece."
- lia (grin) "Fecha os olhos e estende a mão!"
- narrator "Estendo. Uma coisa pequena e grudenta encosta na minha palma."
- narrator "É um adesivo redondo, feito à mão. Uma chama com carinha. Embaixo: 'CAIU EM PRODUÇÃO'."
- lia (explaining) "É medalha! Só ganha quem derruba alguma coisa na frente de cliente! O Bento conta como cliente!"
- mc "Você tem um?"
- narrator "Ela vira o notebook. A tampa tem onze. Um deles é maior e tem purpurina."
- mc "O que foi o da purpurina?"
- lia (neutral) "A gente não fala do da purpurina."
- narrator "Colo o meu no verso do crachá. Fica torto."
- lia (blush) "...Ficou perfeito."
