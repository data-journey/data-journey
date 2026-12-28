# 1.8 · A primeira coisa com o nome dele (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch01.md`, episódio 1.8.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única. Nada aqui paga pontos. `[ch01_function_name]` mostra o nome que o jogador escolheu.

---

## Cena 1 · Comprido

**Quinta, 17h40. Copa.**

- narrator "A máquina de vendas engoliu a minha nota, piscou duas vezes e mostrou uma mensagem."
- tela `THANK YOU`
- narrator "Não caiu nada."

### RESPONDER · À máquina que engoliu a nota
1. **"De nada."**
   - lia (grin) "Não agradece! Ela se acostuma!"
   - narrator "A máquina zumbe. Parece satisfeita."
2. **Bater nela com educação.**
   - narrator "Dois toques com o nó dos dedos, como quem visita alguém. O biscoito lá dentro balança. Não cai."
   - lia (neutral) "Ela sabe que você tá com fome. É assim que ela negocia."
3. **"Isso foi uma doação ou um gacha?"**
   - lia (excited) "Gacha! O pity é na quarta nota!"
   - mc "Alguém já chegou na quarta?"
   - lia (neutral) "O Bento. Saiu um guardanapo."

- narrator "A copa cheira a macarrão instantâneo. A Lia come direto do pote, sentada na bancada. Eu tenho o notebook, a fome e nove servidores."
- narrator "E eu tô orgulhoso. Olha o tamanho disso."
- mc "Lia. Vem ver. Duzentas linhas."
- lia (excited) "Duzentas? Desde a hora do almoço?!"
- narrator "Rolo a tela pra ela. Um bloco. Outro bloco igual. Outro. Demora. Eu rolo devagar, pra durar."
- narrator "Nove servidores, nove blocos iguais. Eu achei que programador bom era o que gastava mais teclado."
- lia (neutral) "...E tá dando certo?"
- tela `server 3: 3904`
- tela `server 4: 9120`
- tela `server 5: 4377`
- mc "O servidor 4 tá animado."
- narrator "A Lia para de mastigar."
- mc "Eu mudei a regra hoje à tarde. Troquei em todos os blocos. Um por um. Nos nove."
- narrator "Conto com o dedo na tela. Troquei em oito."
- lia (neutral) "O problema não é o quatro, tá? Todo mundo esquece um. O problema é ter nove lugares pra lembrar."
- lia (explaining) "Escreve uma vez só e chama pelo nome! Nove vezes, se quiser! Isso é função!"
- mc "Entendi. Tipo Ctrl+V?"
- narrator "O garfo para no ar. Um fio de macarrão balança e escolhe não cair."
- lia (panic) "Que Ctrl+V?"

**Se `ch00_lia_reply` = curioso**
- mc "O da pizza fria. O que eu não posso perguntar."
- lia (panic) "Então não pergunta! Olha como é fácil!"

- lia (explaining) "É o contrário! Copiar são nove filhos iguais e cada um adoece sozinho! Função é um só, e quando você cura ele, curou nove!"
- narrator "Ela explicou isso em quatro segundos. A Lia é rápida, mas não costuma ser rápida assim."
- lia (grin) "Função é ensinar UMA vez e depois só chamar! Cachorro e código, mesma coisa, só que o cachorro erra menos!"

### PERGUNTAR · À Lia, na bancada
- **"`return` e `print` não dão no mesmo?"**
  - lia (explaining) "Não! O `print` conta a novidade na janela! O `return` põe a coisa na sua mão!"
  - mc "Se a função só imprime, eu fico sabendo, mas fico de mão vazia."
  - lia (neutral) "Igual à máquina. Ela disse obrigado. Cadê o biscoito?"
- **"O que vai dentro dos parênteses?"**
  - lia (explaining) "O ingrediente! Hoje você entrega os jogadores do servidor 1, amanhã os do 2! A receita não muda!"
  - mc "E se eu entregar os parênteses vazios?"
  - lia (grin) "Ela reclama! Com razão! Ninguém cozinha promessa!"
- **"E pra que o `int()` no meio?"**
  - lia (explaining) "Porque nas fichas as partidas vêm como texto. Lembra do trenzinho de terça?"
  - mc "Eu tento esquecer todo dia, por volta das dez."
  - lia (neutral) "Então põe o `int()`, que ele lembra por você."
- **"Por que o garfo parou?"**
  - lia (grin) "Respeito! Um minuto de silêncio pelo macarrão!"
  - mc "Foram três segundos."
  - lia (neutral) "Era um macarrão pequeno."
  - → abre **"Lia. Tudo bem?"**
    - narrator "Ela mexe o caldo. Já não tem mais nada pra mexer."
    - lia (neutral) "Tudo. É que copiar é rápido, sabe? Na hora parece que alguém te salvou."
    - lia (excited) "Bora! Nome! Falta o nome!"
- **[Dar um nome a ela]**

---

## Cena 2 · Tatuagem

- narrator "A Lia limpa as mãos na camisa, desce da bancada e apaga a luz da máquina de vendas com a palma. Pra ela não ouvir."
- lia (neutral) "Agora é sério. Nome de código é tatuagem. Você faz em dois segundos e explica pro resto da vida."
- mc "Você já fez alguma ruim?"
- lia (panic) "Tem uma função minha que chama `agora_vai`. Ela não foi."

### RESPONDER · `ch01_function_name` · O nome da primeira função
1. **`count_active_players`**
   - lia (neutral) "...Parece crachá."
   - mc "Ela conta jogadores ativos. Eu quero que ela saiba o que faz da vida. Alguém aqui tem que saber."
   - lia (grin) "Tá bom! Então ela é a sua primeira funcionária!"
2. **`wake_up_players`**
   - narrator "A Lia comemora em pé, com o pote na mão. O caldo comemora junto."
   - lia (excited) "ISSO! Tem ação! Tem trilha sonora!"
   - mc "Ela na verdade só conta quem jogou."
   - lia (grin) "Detalhe! Peixe-boi também não é boi!"
3. **`who_is_really_here`**
   - narrator "A Lia lê. Não faz piada. Olha pela porta, na direção do telão."
   - lia (neutral) "É comprido."
   - mc "Troco?"
   - lia "Não. Não troca."

- narrator "Escrevo `def`, escrevo o nome e abro parênteses. Tem um cursor piscando dentro de uma coisa que eu inventei."
- mc "Nove blocos vão virar um."
- lia (neutral) "Vai doer apagar os outros oito. Eu fico aqui do lado."

**→ Guia Mangá: função e `return`. → DESAFIO A.**

- narrator "Apago. Duzentas linhas. Cento e cinquenta. Sessenta. Nove."
- mc "Ficou pequena."
- lia (grin) "Ficou forte! É a espada, não é o caminhão de espadas!"
- tela `server 4: 4210`
- narrator "O servidor 4 voltou a ser só um servidor. Os outros oito nem perceberam."

---

## Cena 3 · A louça

- narrator "A torneira do filtro abre atrás de nós. Ninguém ouviu a porta. A Yara enche uma garrafa e olha pra garrafa."
- yara (neutral) "Nove servidores?"
- mc "Nove. Com uma função só."
- narrator "A garrafa enche por fora por um segundo."
- yara "Põe o `total` na tela."
- narrator "Fácil. O `total` está lá, eu escrevi, eu lembro dele. Digito cinco letras."
- tela `NameError: name 'total' is not defined`
- narrator "Vermelho. Na frente das duas."
- narrator "A minha mão vai até a tampa do notebook. Para em cima dela.{w=0.4} Volta."
- mc "Última linha primeiro. Ele diz que não conhece `total`. Linha doze. A linha doze é a que eu acabei de digitar, fora da função."
- narrator "Ninguém respondeu, porque eu não perguntei."
- narrator "A Lia está olhando muito fixamente pro fundo do pote. Ela funga."
- mc "Você tá chorando?"
- lia (panic) "É a pimenta!"
- narrator "O macarrão é sabor queijo."
- lia (explaining) "O que nasce na função fica na função! Igual pia de copa: aqui dentro é um drama, lá fora ninguém sabe que existe louça!"
- mc "Mas eu mandei imprimir o `total` lá dentro. Ele apareceu."
- yara (neutral) "Imprimir não é devolver. Eu não trabalho com grito."
- yara (explaining) "Ela te entrega o resultado na saída. Você está deixando cair no chão."

**→ Guia Mangá: escopo. → DESAFIO B.**

- narrator "Desta vez tem um pote do lado de fora, com etiqueta. O que a função devolve cai dentro dele."
- tela `active_this_week = 33871 (partial)`
- yara (neutral) "Parcial. A semana fecha amanhã, às quatro."
- narrator "Ela lê o número. Depois lê a função, de cima a baixo. São nove linhas. A garrafa já transbordou."
- yara "Manda pra mim."

### RESPONDER · "Manda pra mim"
1. **"Tá ruim?"**
   - yara (neutral) "Se estivesse, eu dizia aqui."
   - lia (neutral) "É verdade. Ela diz. Com número de linha."
2. **"Mandei. Com assunto e tudo."**
   - narrator "O celular dela vibra. Ela lê o assunto: 'minha primeira'. Põe o celular no bolso com a tela virada pra dentro."
   - yara (smug) "Recebido."
3. **"Pode ficar. Eu tenho outra igual."**
   - yara (smug) "Não tem. Agora só existe uma. Era essa a ideia."
   - mc "...Eu devia ter feito um backup do orgulho."

### PERGUNTAR · À Yara, enquanto a garrafa enche de novo
- **"Por que o `total` sumiu?"**
  - yara (explaining) "Não sumiu. Ele só existe enquanto a função roda. Quando ela termina, desmontam o escritório."
  - mc "Trabalhou nove linhas e foi embora sem crachá."
  - yara (neutral) "Deixou o resultado na mesa. É mais do que muita gente faz."
- **"Posso usar o mesmo nome dentro e fora?"**
  - yara (explaining) "Pode. São dois potes em duas salas. Um não sabe do outro."
  - mc "E eu sei qual é qual?"
  - yara (smug) "Às seis da tarde, não. Usa dois nomes."
- **"Você lê código dos outros por gosto?"**
  - yara "Até a última linha."
  - mc "Isso não respondeu."
  - narrator "Ela fecha a torneira. A garrafa está pela metade."
- **"Pra onde vai isso que eu mandei?"**
  - yara (neutral) "Pra minha caixa de entrada."
  - mc "E depois?"
  - yara "Depois é sexta."
- **[Boa noite, Yara]**

- narrator "Ela sai. A garrafa ficou na pia."
- lia (grin) "'Manda pra mim'! Três palavras! Eu ganhei quatro uma vez e fiquei gripada!"

---

## Cena 4 · Um espaço

**Sexta, 8h50. Corredor da sala de dados.**

- narrator "Sexta. O dia do contrato. Dormi pouco e escovei os dentes duas vezes, com a mesma escova, espero."
- narrator "Passo pela porta de vidro da sala de dados. A Yara está de costas. O monitor, não."
- narrator "É o relatório oficial. O que vai pro Bento. Tem o logo do gato, tem numeração de página. E, no meio, uma linha que eu conheço."
- tela `total = [ch01_function_name](players)`
- mc "{i}(Uma linha com um nome que eu inventei, no relatório dela.){/i}"
- narrator "O corredor tem uma parede. Encosto nela. Não sento no chão, porque alguém ia perguntar."
- narrator "Comparo com a minha versão, no celular. Ela mexeu em uma coisa. Depois da vírgula, faltava um espaço."
- narrator "Bato no vidro."
- narrator "Ela troca de tela tão rápido que o monitor faz barulho. Agora ele mostra um sol, uma nuvem e a palavra 'sábado'."

### RESPONDER · Flagrar a Yara
1. **"É a minha função?"**
   - yara (blush) "É a previsão do tempo."
   - mc "Com numeração de página?"
   - yara "Tá prevista uma frente fria. ...Era isso que você queria?"
2. **Não dizer nada. Sorrir.**
   - narrator "Ela pega o controle da persiana. Sem desviar o olho, sem piscar, aperta."
   - narrator "A persiana desce. É elétrica. Leva onze segundos. A gente se olha durante os onze."
   - narrator "Paro de ver o rosto dela na altura do nariz. A orelha está vermelha."
3. **"Ela fica bem no seu monitor."** *(flerte leve)*
   - narrator "A Yara olha pro sol, pra nuvem e pra palavra 'sábado', nessa ordem, procurando uma saída."
   - yara (blush) "É uma frente fria."
   - mc "Tá fazendo sol na tela."
   - yara "É uma frente fria discreta."

- yara (neutral) "Entra. Fecha a porta. O ar foge."

**Se `ch01_function_name` = `count_active_players`**
- yara (neutral) "Nome óbvio."
- yara (smug) "Ótimo."

**Se `ch01_function_name` = `wake_up_players`**
- yara (neutral) "Ela não acorda ninguém."
- narrator "Ela fala isso com a mão no teclado. Tem um botão de renomear. Ela não aperta."

**Se `ch01_function_name` = `who_is_really_here`**
- yara (neutral) "O nome é uma pergunta."
- yara "...Deixa assim."

- yara (explaining) "Faltava um espaço. Depois da vírgula. Eu pus."

### RESPONDER · Um espaço só
1. **"Só isso?"**
   - yara (neutral) "Só isso."
   - narrator "Ela percebe o que acabou de dizer. Abre a gaveta, fecha a gaveta."
   - mc "Vou dizer pra Lia que foram duas palavras."
2. **"Obrigado por ler até o fim."**
   - narrator "A caneta dela para. Ela não estava escrevendo."
   - yara (neutral) "São nove linhas. É rápido."
   - narrator "Ela não disse quantas vezes."
3. **"Aquele espaço era estilo pessoal."**
   - yara (smug) "Era. Agora é estilo da casa."
   - mc "Então a casa tem o meu estilo, menos um espaço."
   - yara "Aceito essa conta."

- narrator "Silêncio. Ela puxa a gola da jaqueta, uma vez, com dois dedos."
- yara (blush) "Esta sala está quente."
- narrator "O visor marca 16."

**Se `ch00_farewell` = Yara**
- mc "Você disse isso no domingo. Era pra ter aberto um chamado."
- yara "Estou abrindo."

**Nos outros casos**
- mc "Ali diz dezesseis."
- yara "O visor está com defeito. Vou abrir um chamado."

- narrator "Ela abre. Na minha frente. Digitando com força."

**NekoSlack · `#manutencao`**
- Chamado "Nº 118. Yara: 'Sala de dados quente. Desde agora há pouco.'"
- Manutenção "Medimos. 16."
- Yara "Meçam de novo."

### RESPONDER · Chamado nº 118: "Alguém confirma o calor?"
1. **"Confirmo. Insuportável."**
   - narrator "Escrevo de casaco, com a respiração fazendo fumacinha."
   - Manutenção "Duas testemunhas. Vamos mandar um termômetro maior."
2. **"Aqui de dentro, 16."**
   - Yara "Ninguém te perguntou."
   - narrator "Ela está a um metro de mim. Podia ter dito."
3. **"Tá prevista uma frente fria."**
   - narrator "Atrás do monitor, alguém faz um som que, em outra pessoa, seria uma risada."
   - Manutenção "Qual é a relação com o chamado?"
   - Yara "Nenhuma. Encerrem o comentário."

---

## Tempo livre · Antes que a sexta comece de verdade

*O jogador escolhe um dos dois lugares.*

### Copa, com a Lia
- narrator "A máquina de vendas está cuspindo moedas. A Lia segura a camisa aberta embaixo, como quem colhe fruta."
- lia (excited) "Ela devolveu! Com JUROS! Eu fiz um carinho no botão de troco e ela se abriu!"

**PERGUNTAR**
- **"Isso é legal?"**
  - lia (neutral) "É emocionante. Legal eu não sei."
  - mc "Tem mais do que eu pus."
  - lia (grin) "Ela tava guardando isso há anos! Era só alguém perguntar!"
- **"Ela usou a função. No relatório."**
  - narrator "A Lia larga as moedas. Todas. No chão. Algumas ainda estão rolando quando ela me abraça."
  - lia (excited) "Com o nome? Ela deixou o nome?!"
  - mc "Só pôs um espaço."
  - lia (neutral) "No meu primeiro ela pôs vinte e sete comentários. ...Um espaço. Olha só pra você."
- **"O que você faria se ela usasse um seu?"**
  - lia (grin) "Emoldurava! Com luzinha!"
  - lia (neutral) "...Não. Eu ia ler de novo. Pra ver se era meu mesmo."
- **[Voltar]**

### Sala de servidores, com a Yara
- narrator "Ela está com a palma da mão encostada na lateral de um servidor e os olhos fechados. Abre um."
- yara (neutral) "Dezenove."
- mc "O visor diz dezesseis."
- yara "O visor nunca encostou nele."

**PERGUNTAR**
- **"Você mede com a mão?"**
  - yara "Mão não quebra."
  - narrator "Ela pega o meu pulso e põe a minha palma no metal. Está morno. Ela solta antes de eu ter certeza de qual dos dois."
  - yara (blush) "Viu. Dezenove."
- **"O 118 é o primeiro chamado?"**
  - yara (smug) "O primeiro meu. Os outros são quase todos da Lia. Sobre uma cadeira."
  - mc "O que a cadeira tem?"
  - yara (neutral) "A Lia."
- **"Por que uma função, se nove cópias funcionavam?"**
  - yara (explaining) "Você errou em uma de nove. Quem viu?"
  - mc "Eu. Porque o número ficou absurdo."
  - yara (neutral) "E se tivesse ficado só um pouco errado?"
  - narrator "Uma luzinha verde pisca no servidor. De repente eu desconfio dela."
- **"Hoje é sexta."**
  - yara (neutral) "Eu sei que dia é."
  - narrator "Ela tira um post-it do bolso, lê e guarda. Deu para ver a data de hoje."
  - yara "Almoça direito."
- **[Voltar]**

---

## Gancho

**Sala de dados, com a Yara, nos dois casos.**

**NekoSlack · `#geral`**
- Bento "Hoje, 17h, FESTA! 🎈 Vamos comemorar 50 mil jogadores ativos na semana!"
- Bento "Yara, me passa o número certinho pro discurso? 💛"
- mc "O número sai do seu relatório."
- narrator "Ela olha pra tela onde, há dez minutos, estava fazendo sol."
- yara (neutral) "E o relatório usa a sua função."
- narrator "Do corredor vem um som de gás. Alguém já está enchendo os balões."
