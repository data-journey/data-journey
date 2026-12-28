# 1.4 · Sentimos sua falta (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch01.md`, episódio 1.4.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única. `jogador` é mensagem na tela.
**Pontos:** nada aqui paga pontos.

---

## Cena 1 · Quarenta centímetros

**Terça, 15h40. Sala de dados, ilha da Yara.**

- narrator "Ninguém visita a mesa da Yara. Até a planta dela cresce virada pra parede."
- narrator "Hoje ela me cedeu uma ponta. Uma fileira de post-its amarelos marca onde eu acabo."
- yara (neutral) "Quarenta centímetros. É mais do que a Lia tem."
- mc "Quanto a Lia tem?"
- yara "Um aviso."
- narrator "Ponho a minha caneca na mesa. Ela olha a caneca. Pega uma régua."
- narrator "Três centímetros pra fora. Ela empurra a caneca de volta com a régua e mede de novo."

### RESPONDER · A caneca que invadiu um país
1. **"Desculpa. Ela é curiosa."**
   - yara (neutral) "Educa."
   - narrator "Viro a alça pra dentro. A caneca fica com cara de castigo."
2. **"E esse cotovelo aqui, tem visto?"** *(flerte leve)*
   - narrator "O cotovelo dela está do meu lado. Dois centímetros. Ela olha pra ele como se fosse de outra pessoa."
   - yara (blush) "...Manutenção."
   - narrator "O cotovelo fica mais um minuto. A manutenção é demorada."
3. **Colar um post-it na caneca: `VISITOR`.**
   - narrator "A Yara lê. Tira o post-it. Escreve embaixo, em letra menor, e cola de volta."
   - tela `VISITOR (até sexta)`
   - mc "{i}(Pra caneca ela deu prazo. Pra mim também. Acho que a gente é colega.){/i}"

- yara (neutral) "O Bento perguntou quantas pessoas jogam. Você vai responder."
- mc "Eu? Depois de hoje de manhã?"
- yara "Por causa de hoje de manhã."
- narrator "Ela abre a regra que o jogo usa. É velha. São duas linhas."
- tela `logged in today or yesterday -> ACTIVE`
- tela `else -> LOST`
- mc "Entrou ontem ou hoje, ativo. Senão, perdido. Achei justo."
- narrator "Quem some dois dias, some. Eu já expulsei gente da guilda por menos. O cara estava no hospital. Ele voltou, a gente fez as pazes."
- narrator "Embaixo da regra tem um botão: mandar a campanha de retorno pra todos os `LOST`. O texto é meu. Escrevi no almoço."
- yara (neutral) "Vai apertar?"
- mc "De manhã eu acabei com uma festa. Agora eu vou trazer gente de volta."
- narrator "Aperto. Me sinto um farol."

---

## Cena 2 · O fora

- narrator "Um celular vibra em cima da mesa. Do lado de cá da fronteira. É o meu."
- tela `We miss you, [player_name]! Come back! ♥`
- tela `Status: LOST`
- narrator "A Yara lê de cabeça pra baixo. O rosto dela não muda. Dá pra ver o trabalho que isso dá."
- narrator "Levei um fora do jogo. Com o meu próprio texto. Tinha até um coraçãozinho que eu achei de bom gosto."

### RESPONDER · A própria mensagem
1. **Responder: "Voltei!"**
   - yara (neutral) "O sistema não lê. Eu li."
   - mc "E o que você achou?"
   - yara (smug) "Carente. Mas pontual."
2. **"Quem escreveu isso?"**
   - narrator "A resposta vem da bancada, do outro lado da sala."
   - lia (excited) "Um cara muito carente!"
   - mc "Ele tava inspirado!"
3. **Apagar rápido.**
   - yara (neutral) "Fica no log."
   - mc "Pra sempre?"
   - yara "Noventa dias."
   - mc "É mais do que eu durei."

- mc "Eu tô aqui desde o beta e o sistema me jogou fora em dois dias."
- yara (neutral) "O sistema fez o que mandaram. Quem mandou?"

**Se `ch00_first_rule` = vender os Comuns**
- mc "O 'resto' da regra. No domingo ele quase levou a espada. Hoje levou a mim."

**Nos outros casos**
- mc "O `else`. No domingo ele ia triturar uma espada lendária. Agora quem caiu no 'resto' fui eu."

- narrator "Eu não abro o jogo desde domingo cedo. Passei as duas noites com um caderno, estudando pra trabalhar nele."
- narrator "Rio.{w=0.5} Depois paro. Na tela continua escrito `LOST`."
- mc "Se eu não sou mais jogador e ainda não sou funcionário, eu sou o quê?"

### RESPONDER · Preencha o campo
1. **"Jogador em pausa."**
   - yara (neutral) "Pausa tem botão de voltar."
   - mc "O meu tá embaixo de um livro de Python."
2. **"Estagiário em teste."**
   - narrator "Ela pega um dos post-its da fronteira e cola um centímetro mais pra lá."
   - yara (neutral) "Tava torto."
   - narrator "Meço com os olhos. Quarenta e um."
3. **"Um erro de classificação."**
   - yara (smug) "Esse eu sei consertar."
   - mc "O erro ou eu?"
   - yara "Abre o editor."

- yara (neutral) "Os três cabem. É pra isso que existe mais de um `if`."
- lia (excited) "E você não abandonou o jogo! Você entrou nele pela porta dos fundos! Aqui tem bolo!"
- yara "Lia. O aviso."
- narrator "A Lia recua a cadeira. O aviso é um papel na parede com o nome dela e uma seta apontando pra longe."

### PERGUNTAR · À Yara, na mesa dela
- **"Quando eu uso `elif` e não outro `if`?"**
  - yara (explaining) "Vários `if`: ele testa todos. Com `elif`, para no primeiro que servir."
  - mc "Tipo recepcionista que acha a sua ficha e fecha a gaveta."
  - yara "E procura de cima pra baixo. A ordem é sua."
  - → abre **"E o que cai no `else`?"**
    - yara (neutral) "Tudo o que você não pensou."
    - mc "Eu. Eu caio."
- **"Quem decidiu que dois dias é perdido?"**
  - yara (neutral) "Alguém, antes do lançamento. Ninguém aqui dormia. Dois dias parecia muito."
  - mc "E ninguém mexeu depois?"
  - yara "Funcionava. É assim que regra ruim envelhece."
- **"Você joga?"**
  - yara (neutral) "Não."
  - narrator "O celular dela acende. Um gatinho de Starlight avisa que a energia encheu."
  - yara (blush) "Propaganda."
  - → abre **"Ele te chamou pelo nome."**
    - narrator "Ela vira o celular pra baixo com a ponta da régua, sem encostar nele."
    - yara (neutral) "Propaganda personalizada. Você mesmo fez isso ontem."
- **[Abrir o editor]**

- yara (explaining) "Duas respostas não bastam. Um dia fora é uma coisa. Uma semana é outra. Depois disso, outra."
- mc "E ninguém vira 'perdido' por ir dormir."
- yara (neutral) "Escreve."

**→ Guia Mangá: if/elif (painéis do Cap. 0). → DESAFIO A.**

- tela `[player_name]: RESTING`
- mc "Descansando. O sistema acha que eu tô descansando."
- narrator "Eu estou suando em cima de um caderno há dois dias. Mas aceito."
- yara (neutral) "Quem descansa não recebe mais carta de despedida. São uns milhares a menos."

---

## Cena 3 · O sócio da academia

- narrator "Desço a lista pra ver quem ficou `ACTIVE`. Uma linha me segura."
- tela `last login: today · matches: 0 · ACTIVE`
- mc "Essa conta entrou hoje. Tá ativa. Mas nunca jogou uma partida. Nenhuma."
- narrator "Um barulho de rodinha atravessa a sala. A Lia chega de ré, sentada, empurrando o chão com um pé."
- lia (excited) "Eu ouvi 'nenhuma partida'! Esse caso é meu!"
- narrator "A cadeira para em cima da fronteira. Um post-it gruda na rodinha."
- yara (neutral) "Você está em território meu."
- lia (grin) "Eu tô no post-it! Post-it é zona internacional!"
- lia (excited) "E esse aí entrou na academia, tirou foto e saiu! Isso é atleta?!"

### RESPONDER · O caso da foto
1. **"Foto não é treino."**
   - lia (excited) "Obrigada! Cadê o suor dele?"
   - yara (neutral) "Cadê a partida dele."
   - lia (grin) "É a mesma frase, só que a dela tem crachá!"
2. **"Coitado. Vai ver ficou com vergonha."**
   - lia (neutral) "...Já fiquei com vergonha na academia. Passei meia hora lendo o extintor."
   - yara (neutral) "E treinou?"
   - lia (neutral) "Sei apagar fogo de óleo."
3. **"E se ele jogar amanhã?"**
   - yara (neutral) "Amanhã ele é ativo."
   - mc "Sem mágoa?"
   - yara "É um `if`. Ele não lembra de ontem."

### PERGUNTAR · À Lia, na cadeira de rodinhas
- **"`and` e `or`: qual é o mais chato?"**
  - lia (explaining) "O `and`! Ele só libera se as duas coisas forem verdade! O `or` libera com uma, o `or` é porteiro de primo!"
  - mc "E o `not`?"
  - lia (grin) "O `not` é do contra! Você fala 'chovendo', ele fala 'não chovendo' e sai sem guarda-chuva!"
- **"Você já desistiu de um jogo?"**
  - lia (neutral) "De um. De fazendinha. Esqueci as vacas por um mês e fiquei com vergonha de voltar."
  - mc "Vaca de jogo não lembra."
  - lia (neutral) "Eu abri uma vez, só pra espiar. Elas tavam todas de costas."
- **"Entrar e não jogar é comum?"**
  - lia (grin) "Comum? Eu sou sócia de três academias!"
  - narrator "A Yara não ri. Escreve um número num papel e põe a caneca em cima."
- **"Por que você tá segurando o meu bolo?"**
  - lia (panic) "É prova! Do caso!"
  - narrator "A prova tem uma mordida nova."
- **[Fechar a regra]**

- mc "Então entrar não conta."
- yara (neutral) "Aparecer nunca contou."
- narrator "A Lia ia responder.{w=0.4} Ela tira o post-it da rodinha e alisa ele no joelho."
- yara (explaining) "Login recente e pelo menos uma partida. As duas. Se faltar uma, não é jogador, é visita."

**→ Guia Mangá: `and` / `or` / `not`. → DESAFIO B.**

- tela `active = recent_login and has_played`
- lia (excited) "A academia acaba de perder um sócio!"
- mc "Já dá pra responder ao Bento?"
- yara (neutral) "Já dá pra medir. Antes a régua era de borracha."
- narrator "Ela lê a minha regra até o fim. Volta uma linha. Lê de novo. São duas linhas."
- yara "Passa."
- narrator "No canto do quadro branco, em letra velha, está escrito `LOST`. Ela apaga com a mão, sem procurar o apagador."
- tela `AWAY`
- mc "Por que trocou a palavra?"
- narrator "Ela encaixa a caneta no suporte. Confere se encaixou."
- yara (neutral) "Falta o texto novo da campanha. Sem coração."

### RESPONDER · No lugar de "Sentimos sua falta"
1. **"Seu lugar continua aqui."**
   - narrator "A Yara lê. Fica mais tempo na frase do que a frase pede."
   - yara (neutral) "Cabe numa linha. Pode ir."
2. **"Volta quando der. O Dragão não morde."**
   - lia (panic) "Morde, sim! É a passiva dele!"
   - mc "'Volta quando der. Traz armadura.'"
   - yara (smug) "Informativo."
3. **"Dormiu bem?"**
   - yara (neutral) "Parece que a gente estava olhando."
   - narrator "Penso em milhares de pessoas acordando com isso no celular."
   - mc "...'Bom descanso.' Eu troco pra 'bom descanso'."

**NekoSlack · `#geral`**
- lia "gente, chegaram duzentas respostas da campanha antiga"
- jogador `eu só fui dormir`
- jogador `EU TAVA NO DENTISTA`
- jogador `eu só fui dormir (2)`

### RESPONDER · A resposta oficial
1. **"Bom dia! O erro foi nosso."**
   - jogador `que educado. ja posso voltar a dormir?`
   - lia "ele pediu autorização!! alguém autoriza"
2. **"O sistema exagerou. A gente conversou com ele."**
   - jogador `e ele falou o que?`
   - yara "Que vai pensar antes."
3. **"Eu também recebi. Doeu aqui também."**
   - jogador `tmj irmao. forca`
   - Bento "Quem mandou o estagiário embora?! 😱"
   - yara "Ele mesmo."

---

## Tempo livre · O fim do expediente

*O jogador escolhe um dos dois lugares.*

### Sala de servidores, com a Yara
- narrator "Vou atrás de um cabo. A Yara está sentada no chão, atrás de uma fileira de máquinas, com o celular na mão e o som quase no zero."
- narrator "Quase. Eu reconheço essa musiquinha em qualquer lugar. É a da vitória."

**PERGUNTAR**
- **"Isso é Starlight?"**
  - yara (blush) "É um teste de carga."
  - mc "Nível 12?"
  - yara (neutral) "A carga é pequena."
- **"Quer uma dica de build?"**
  - yara (neutral) "Não jogo."
  - narrator "Três segundos de ventilador."
  - yara "...Hipoteticamente. Escudo ou cura?"
  - mc "Hipoteticamente, cura. Escudo só depois do quinze."
- **"Se eu inverter a ordem do `if` e do `elif`, muda muito?"**
  - yara (explaining) "Se o teste do 'até sete dias' vier primeiro, quem entrou hoje também cai nele."
  - mc "Porque hoje também é menos que sete."
  - yara "Ele para no primeiro que serve. O mais apertado vai em cima."
- **"Por que você joga escondida?"**
  - narrator "O celular apaga na mão dela. Ela não acende de volta."
  - yara (neutral) "Aqui dentro eu sei quanto custa cada partida. É difícil torcer olhando a conta."
- **[Voltar]**

### Copa, com a Lia
- narrator "A Lia está sentada no balcão, com um copo em cada mão. Um deles é meu. Ela não diz qual."
- lia (neutral) "Eu tenho uma teoria. Dormir é fazer login em outro servidor."

**Revisão da Lia · só se for sorteada (opcional, sem pontos)**
- **Convite**
  - lia (excited) "E antes de deslogar: revisão! Um assunto sorteado, três perguntas, e eu prometo não cantar a musiquinha!"
- **"Bora!"**
  - narrator "Ela canta a musiquinha."
- **"Outro assunto"**
  - lia (grin) "Um giro extra! Se vier repetido, a gente finge que é edição limitada!"
- **"Agora não"**
  - lia (neutral) "Justo. Hoje você já foi demitido por um celular."
- **Se acertar as três**
  - lia (excited) "Perfeito! Adesivo novo: uma vaca! De frente, viu? Essa gosta de você."
- **Se errar alguma**
  - lia (explaining) "Essa entra na fila de novo! `and` a gente erra junto: eu e você!"

**PERGUNTAR**
- **"E o sonho, é o quê?"**
  - lia (explaining) "É servidor de teste! Por isso a sua escola tem uma piscina no telhado e ninguém reclama!"
  - mc "E quando a gente acorda sem lembrar?"
  - lia (neutral) "Limparam os logs."
- **"`or` com as duas verdadeiras funciona?"**
  - lia (explaining) "Funciona! O `or` quer pelo menos uma. Se vierem as duas, ele põe mais água no feijão!"
  - mc "E o `and` com nenhuma?"
  - lia (grin) "`False`! E ele ainda bate a porta!"
- **"Você ficou quieta quando a Yara falou de aparecer."**
  - narrator "Ela toma um gole de um copo. Depois, do outro."
  - lia (neutral) "Eu apareço todo dia, sabe? Às vezes eu fico pensando se isso conta."
  - mc "Você brigou por um cara que não jogou nenhuma partida. Contou pra ele."
  - lia (grin) "...Esse era o seu copo. Os dois eram, agora."
- **[Voltar]**

---

## Gancho

- narrator "Seis e um. Meu celular vibra. Meu primeiro reflexo é achar que fui mandado embora de novo."
- Dora "Oi! O Bento quer provar que tem gente de verdade no jogo 💛"
- Dora "Pensei em algo mais *uau*. Com rostos. Amanhã, até as 14h12."
- mc "Rostos de quem?"
- Dora "Isso! Exatamente isso!"
- narrator "Ela sai da conversa. Mostro a tela pra Lia e pra Yara."
- lia (panic) "Quatorze e DOZE?"
- yara (neutral) "A regra você já tem. Agora arruma um rosto."
- mc "Eu passei a tarde descobrindo quem conta como jogador. Alguém aqui já viu a cara de um?"
