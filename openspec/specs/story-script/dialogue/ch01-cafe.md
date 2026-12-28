# Cap. 1 · As cinco manhãs do café (diálogo completo)

**Situação:** versão 1, aprovada pelo criador em 2026-12-28. Ficha, arco e regras da Dalva em [../dalva.md](../dalva.md).
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única. `tela` é o celular da Dalva ou a caderneta.
**Pontos:** nada aqui paga pontos, e nenhuma pista da investigação aparece. O jogador pode pular qualquer manhã.

**Variáveis**
| Nome | Começa em | Muda quando | Serve para |
| :-- | :-- | :-- | :-- |
| `dalva_visits` | `0` | +1 no fim de cada manhã no café | escolher entre "Primeira visita" e "Já veio" |
| `ch01_dalva_rule` | `""` | só na escolha de quarta: `said_yes`, `said_no` ou `dodged` | volta na quinta, no gancho do 1.9 e no Cap. 4 |
| `dalva_tab_open` | `False` | vira `True` quando ela escreve o nome dele na caderneta | não repetir a cena da caderneta |

**Ordem de cada cena:** linhas soltas de abertura → "Primeira visita" ou "Já veio" → resto da cena.

---

## Bloco comum · Primeira visita

**Só se `dalva_visits` = 0, em qualquer dia.** As cenas abaixo dizem onde ele entra.

- narrator "Cheiro de manteiga na chapa. Atrás do balcão, uma senhora de batom vermelho e lápis na orelha me olha como quem confere troco."
- dalva (neutral) "Com fome? Com fome. Senta. Eu sou a Dalva. O forno é do padeiro, o resto é meu."
- dalva (grin) "Esse gato no crachá é do joguinho! Eu jogo. Pelas gemas. É bingo, só que sem ninguém pra cantar a pedra."
- mc "Não é bingo. Tem banner, tem taxa, tem garantia no—{w=0.2}{nw}"
- dalva (stern) "Sai prêmio? Sai. Nunca é o meu? Nunca. É bingo."

---

## Segunda · Um atrás do outro

**Segunda, 8h05, antes do 1.1.** É sempre a primeira visita.
**Ele já sabe:** se/senão, laço com soma, função consertada. **Ele quer** parar de tremer. **Ela quer** que ele coma.

- narrator "Oito e cinco. Saí cedo pra não chegar atrasado e agora estou adiantado demais pra parecer tranquilo. Entro na padaria da esquina pra tremer sentado."

**→ Bloco comum · Primeira visita**

- narrator "Ela põe um cesto de pão nos meus braços e vai atender outra pessoa. Quando volta, minhas mãos pararam. Ela pega o cesto e não comenta."
- dalva (neutral) "Primeiro dia. Dá pra ver daqui. E o que você faz lá?"

### RESPONDER · O que você faz lá
1. **"Ensino a máquina a decidir. Se o item é raro, guarda. Senão, vende."**
   - dalva (neutral) "Faço isso com pão de ontem. Se tá bom, vira torrada. Senão, farinha."
   - mc "Então a senhora programa."
   - dalva (stern) "Eu trabalho."
2. **"Faço a máquina repetir uma conta até o fim da lista."**
   - dalva (neutral) "Eu conto duzentos pães toda manhã. No cento e dez alguém me dá bom-dia, e eu volto pro um."
   - mc "O erro que eu vi no domingo era esse! A conta voltava pro zero no meio!"
   - dalva (grin) "Deram bom-dia pra ela."
3. **"Ainda não sei. Eu cheguei ontem, de visita."**
   - dalva (stern) "De visita? Com crachá, às oito da manhã?"
   - mc "É provisório."
   - dalva (neutral) "Pão também. Come."

### PERGUNTAR · À Dalva, na segunda
- **"Quem pode pendurar naquela caderneta?"**
  - dalva (neutral) "Se é meu cunhado, paga adiantado. Senão, se é freguês, pendura. Senão, paga agora."
  - mc "O caso mais caro vem primeiro. Tem uma moça lá em cima que ia gostar da senhora."
  - dalva (stern) "Ela conhece o meu cunhado?"
- **"A senhora joga a que horas?"**
  - dalva (neutral) "Às seis. Entro, pego as gemas, mando um presente e saio."
  - mc "E a partida?"
  - dalva (grin) "Às seis e cinco eu tô passando batom."
- **[Pedir a conta]**

- dalva (grin) "Onze! Um atrás do outro!"
- narrator "É o preço.{w=0.4} Um senhor no fim do balcão aplaude."
- dalva (neutral) "Vinte anos cantando bingo no salão da igreja. Número sem rima eu não entrego."
- narrator "O celular dela está encostado no açucareiro. Na tela, um pãozinho com asas e um nome: Murilo."
- dalva (quiet) "Meu neto. Mudou de cidade. A gente se fala por aí, no joguinho. ...Tá cedo. Deve estar dormindo."
- dalva (stern) "E você? Ensaiou o bom-dia? Não ensaiou. Vai."
- narrator "Ensaio no caminho. Quando aperto o botão do elevador, já tenho três versões."

---

## Terça · Dois palitos no paliteiro

**Terça, 8h10, antes do 1.3.**
**Ele já sabe:** variável, f-string, `strip`, `lower`, ler o erro pela última linha. **Ele quer** decorar um número. **Ela quer** que ele diga que o jogo está quebrado.

- narrator "Hoje, às dez, eu leio um número em voz alta numa reunião. Um só. Já sonhei com ele."

**Se `dalva_visits` = 0 → Bloco comum · Primeira visita**

**Se `dalva_visits` ≥ 1**
- dalva (neutral) "Voltou? Voltou. O banco ainda tá do seu tamanho."
- narrator "O pingado chega antes do pedido. Ela só confere se eu concordo."

- narrator "Ela vira o celular pra mim, com força, como quem devolve peixe."
- dalva (stern) "Tá com defeito. Mandei o pãozinho pro Murilo, meu neto, que mudou de cidade. Ele sempre responde. Olha aí."
- tela `Gift sent to Murilo.`
- tela `No reply yet.`
- mc "{i}(Ontem eu aprendi a ler grito de máquina: o importante vem na última linha. Só que isso aqui não é um grito.){/i}"

### RESPONDER · O que diz a última linha
1. **Traduzir tudo: "O presente foi enviado. Ninguém respondeu ainda."**
   - narrator "Ela passa o pano do balcão na tela. A frase continua lá."
   - dalva (quiet) "'Ainda.' Tá escrito 'ainda'?"
   - mc "Tá. É a última palavra."
2. **Traduzir metade: "Diz que o presente foi enviado."**
   - dalva (neutral) "E a linha de baixo?"
   - mc "A de baixo é... detalhe."
   - dalva (stern) "Detalhe eu cobro."
3. **"Isso não é defeito. Defeito vem com endereço."**
   - dalva (neutral) "Que endereço?"
   - mc "O número da linha. Quando o programa para, ele diz onde parou."
   - dalva (stern) "Então quebrou e nem avisou. Pior ainda."

### PERGUNTAR · À Dalva, na terça
- **"Por que o seu nome tá torto na tela?"**
  - dalva (grin) "Torto? Tá no meio! Dei três espaços de cada lado. Nome meu não encosta em parede."
  - mc "Eu aprendi um comando que corta os espaços das pontas. E outro que põe tudo em minúscula."
  - dalva (stern) "Experimenta."
- **"Como funciona a caderneta?"**
  - dalva (neutral) "Nome em cima, conta embaixo. O nome fica. A conta muda todo dia."
  - mc "Isso é uma variável! Eu levei a segunda inteira pra entender!"
  - dalva (neutral) "Isso é fiado."
- **[Pedir a conta]**

- dalva (grin) "Onze! Dois palitos no paliteiro!"

**Se foi a primeira visita**
- narrator "É o preço. Ela segura o meu troco até eu achar graça."

**Se já veio**
- mc "Ontem era 'um atrás do outro'."
- dalva (grin) "Ontem era ontem. Rima repetida é pão dormido."

- narrator "Eu não contei da reunião pra ela.{w=0.4} Eu estava lendo o papel em voz alta desde que sentei."
- dalva (neutral) "Vai falar na frente dos outros? Vai. Então come a casca. Miolo dá soluço."

---

## Quarta · As pernas da cegonha

**Quarta, 8h, antes do 1.5.**
**Ele já sabe:** `int()`, comparação, `if/elif`, `and/or/not`. **Ele quer** contar da regra dele. **Ela quer** estar na lista.
**Regra da cena:** a regra do 1.4 está certa e continua certa. Ninguém a corrige.

**Se `dalva_visits` = 0 → Bloco comum · Primeira visita**

**Se `dalva_visits` ≥ 1**
- dalva (neutral) "Sentou torto. Dormiu? Dormiu. Então é orgulho."
- narrator "Endireito as costas. Ela já está passando manteiga no meu pão."

- dalva (neutral) "E ontem, aprendeu o quê? Fala em português."
- mc "Que pra máquina existe número e existe texto. Com texto, um mais um dá onze."
- dalva (grin) "No bingo também."

### PERGUNTAR · À Dalva, na quarta
- **"Quanto uma pessoa pode dever aqui?"**
  - dalva (neutral) "Até vinte, eu anoto. Até cinquenta, eu olho feio. Passou disso, ligo pra mãe."
  - mc "Três respostas, de cima pra baixo, e para na primeira que servir. Eu levei a tarde de ontem nisso."
  - dalva (grin) "Ligar pra mãe resolve quase sempre."
- **"Já saiu coisa boa pra senhora no joguinho?"**
  - dalva (grin) "Sábado eu gasto as gemas. Um giro só. Outro dia saiu um jacaré dourado."
  - mc "É o Dragão Estelar. Cinco estrelas. Tem gente que chora por ele."
  - dalva (neutral) "Botei o nome de Valdir."
- **[Contar da regra]**

- mc "E eu escrevi uma regra pra saber quem tá jogando. Tem que ter entrado há pouco tempo e ter jogado pelo menos uma partida. As duas coisas."
- dalva (grin) "Então eu tô na lista! Entro todo dia, às seis. Mando o pãozinho pro meu neto, o Murilo. Cinco meses, nenhuma falta!"
- mc "E as partidas?"
- dalva (neutral) "Aquilo de bater no bichinho? Deus me livre. Nunca."
- narrator "Entrou: verdadeiro. Jogou: falso. Eu sei quanto isso dá com um `and` no meio.{w=0.5} Fui eu que pus o `and`."
- narrator "A regra está certa.{w=0.4} E ela está na minha frente, com o pano no ombro, esperando os parabéns."

### RESPONDER · `ch01_dalva_rule` · "Eu tô na lista?"
1. **"Tá. Claro que tá."** *(`said_yes`)*
   - dalva (grin) "Cinco meses! Põe o meu nome em cima!"
   - narrator "O segundo pão na chapa vem por conta da casa."
   - narrator "Mordo. Está ótimo. É a pior parte."
2. **"Por essa regra, não. Ela conta quem joga."** *(`said_no`)*
   - dalva (stern) "E ela tá errada?"
   - mc "Não. A pergunta era quem joga."
   - dalva (quiet) "Então tá certa. Eu não jogo, moço. Eu entrego."
3. **Morder o pão pra não responder.** *(`dodged`)*
   - narrator "Mastigo. O pão já acabou, e eu continuo mastigando."
   - mc "...Eu vou conferir."
   - dalva (stern) "Confere de boca vazia."

- dalva (grin) "Onze! As pernas da cegonha!"

*Encenação: em `said_no`, a última fala usa (neutral), e ela canta olhando para o caixa.*

---

## Quinta · Onze

**Quinta, 7h50, antes do 1.7.**
**Ele já sabe:** lista e índice, fatia, `for` com soma, `append` com filtro. **Ele quer** não contar o que tem na caixa. **Ela quer** um favor.

- narrator "Trouxe uma caixa de sapato embaixo do braço e uma ordem: não comentar com ninguém. Ponho a caixa no banco do lado. Ela ocupa mais lugar do que devia."

**Se `dalva_visits` = 0 → Bloco comum · Primeira visita**

**Se `dalva_visits` ≥ 1**
- dalva (neutral) "Sapato novo? Não é sapato. Não vou perguntar."
- narrator "Ela pergunta com a sobrancelha até o café chegar."

**Se `ch01_dalva_rule` = `said_yes`**
- dalva (grin) "E a minha lista? Já subi de posição?"

**Se `ch01_dalva_rule` = `said_no`**
- dalva (stern) "Hoje eu entreguei de novo. Só pra você saber."

**Se `ch01_dalva_rule` = `dodged`**
- dalva (neutral) "E a lista, conferiu? Não conferiu."

- narrator "A fila do balcão tem cinco pessoas. Ela atende três de uma vez, sem olhar pra nenhuma."
- mc "Isso é uma fatia. Eu começo a contar no zero e paro antes do três. Dá três pessoas."
- dalva (stern) "Zero é quem não veio."

### PERGUNTAR · À Dalva, na quinta
- **"Como a senhora fecha a caderneta no fim do mês?"**
  - dalva (neutral) "Vou de nome em nome, somando. Quem já pagou eu pulo."
  - mc "É um `for` com filtro e soma. Eu levei a noite de ontem inteira."
  - dalva (grin) "Eu levo uma novela."
- **"Por que só este banco tem almofada?"**
  - dalva (neutral) "Era do meu neto. Fazia lição aí e comia o recheio do sonho pelo furo."
  - mc "E ninguém percebia?"
  - dalva (grin) "O padeiro passou anos achando que o creme encolhia."
- **[Terminar o café]**

- dalva (quiet) "Moço. Você trabalha lá. Tem o meu neto, o Murilo. Ele mudou de cidade e responde cada vez menos."
- dalva (quiet) "Vê pra mim se ele entra no joguinho. Só se entra."
- narrator "Dá pra ver. São três cliques. Ontem eu fiz isso com um amigo, e uma mão fechou a tampa até encostar nos meus dedos."

### RESPONDER · Só se entra
1. **"Não, Dalva."**
   - dalva (stern) "Não pode ou não quer?"
   - mc "Dá pra fazer. É por isso que não."
   - narrator "Ela procura um defeito na frase. Não acha e fica mais brava."
2. **"Ele ia gostar que eu olhasse?"**
   - narrator "O pano para no meio do balcão."
   - dalva (quiet) "...Ia ficar um mês sem falar comigo."
   - narrator "Ela ouve o que disse. Vai ligar a chapa. A chapa já está ligada."
3. **"Pergunta pra ele."**
   - dalva (stern) "Se eu pergunto, ele responde por obrigação."
   - mc "E se ele responder porque quer?"
   - dalva (stern) "Aí eu não precisava ter perguntado."

- narrator "Ela troca o meu copo grande por um pequeno. Com o café dentro."
- dalva (stern) "Onze."
- narrator "No fim do balcão, um senhor já está com as mãos abertas, esperando a rima.{w=0.6} Ele guarda as mãos."

---

## Sexta · Dois postes sem fio

**Sexta, 8h10, dentro do 1.8: depois da cena 3 (quinta à noite) e antes da cena 4 (8h50, corredor).**
**Ele já sabe:** dicionário, lista de dicionários, função, `return`, escopo. Ele mandou a função para a Yara e **não sabe** que ela a usou. Também não sabe da festa. **Ele quer** que a hora do contrato demore. **Ela quer** ter razão sobre o defeito.

**Se `dalva_visits` = 0 → Bloco comum · Primeira visita**

**Se `dalva_visits` ≥ 1**
- dalva (neutral) "Camisa passada? Passada. Só na frente."

- mc "Eu escrevi uma função ontem. A senhora entrega uma coisa, ela trabalha e põe o resultado na sua mão."
- dalva (neutral) "Padeiro."
- mc "Mas tem umas que só avisam. Gritam 'tá pronto!' lá de dentro, e na sua mão não vem nada."
- dalva (stern) "Padeiro novo."

### PERGUNTAR · À Dalva, na sexta
- **"Cada freguês tem uma página?"**
  - dalva (neutral) "Tem. Nome, conta, telefone. Toda página igual, só muda o recheio."
  - mc "Cada página é uma ficha com campos. Todas juntas são uma lista de fichas."
  - dalva (neutral) "Todas juntas são uma caderneta, moço."
- **"E se o meu contrato não sair hoje?"**
  - dalva (neutral) "Amanhã o pão sai às seis do mesmo jeito."
  - mc "Isso era pra me acalmar?"
  - dalva (neutral) "Era pra te dar o horário."
- **[Terminar o pão]**

- dalva (stern) "Defeito, esse joguinho. Todo dia eu mando um pãozinho pro meu neto, o Murilo. Mudou de cidade, e nada. Acho que nem chega."
- mc "Toca em cima do pãozinho. Aí mesmo, no seu celular. Acho que ele mostra se abriram."
- tela `Yesterday: opened, 23:50`
- narrator "Ela rola a lista com o dedo. Todos abertos. Todos perto da meia-noite. Nenhuma palavra."
- dalva (quiet) "...Então chega. Ele só grita lá de dentro."

### RESPONDER · O pãozinho chega
1. **"Ele abriu todos."**
   - dalva (quiet) "Abriu."
   - narrator "Ela limpa o balcão em volta do celular."
   - narrator "Limpa de novo, com muito cuidado pra não encostar nele."
2. **"Eu tenho um amigo assim. Três anos, e eu não sabia que ele jogava no ônibus."**
   - dalva (neutral) "E perguntou o resto?"
   - mc "Ainda não."
   - dalva (stern) "Então não me dá conselho. Me dá o pano."
3. **Não dizer nada. Empurrar metade do pão pro lado dela.**
   - dalva (stern) "Eu vendo isso."
   - narrator "Ela come."
   - narrator "Come até a casca."

**Se `dalva_visits` ≥ 1** *(`dalva_tab_open` vira `True`)*
- mc "Onze! Dois... postes sem fio!"
- dalva (stern) "Guarda a carteira. E nunca mais faz isso."
- narrator "Ela tira a caderneta do prego, lambe o lápis e abre uma página limpa. Copia o nome do meu crachá, letra por letra."
- tela `[player_name] · 11`
- dalva (neutral) "Quem deve, volta."

**Se foi a primeira visita**
- dalva (grin) "Onze! Dois postes na calçada! Primeira vez paga. A caderneta é de quem volta."

- dalva (quiet) "Dez pra meia-noite. O que é que esse menino faz acordado?"

---

## Contagem de caixas
"Sem perguntas" pula a roda inteira. "Tudo" faz as duas perguntas. Cada caminho conta 1 opção de 3 caixas no RESPONDER.

| Manhã | Primeira visita: sem perguntas / tudo | Já veio: sem perguntas / tudo |
| :-- | :-- | :-- |
| Segunda | 18 / 24 | não existe |
| Terça | 18 / 24 | 16 / 22 |
| Quarta | 18 / 24 | 15 / 21 |
| Quinta | 18 / 24 | 15 / 21 (+1 se foi na quarta) |
| Sexta | 19 / 25 | 19 / 25 |
