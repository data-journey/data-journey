# 2.9 · Boa, Lia (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch02.md`, episódio 2.9.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** Lia +2 fixos no "Boa, Lia", para todo jogador. Nenhuma escolha paga pontos.
**Quando:** sexta, das 17h às 18h; a última conversa é às 22h.

---

## Cena 1 · Um número bonito

**Cenário:** `pixelneko_data_room`

- narrator "Sexta, cinco da tarde. Toda sexta, às cinco, este andar prende a respiração. Hoje ele tem motivo."
- narrator "Trezentas e quarenta contas a mais. Procurei o erro o dia inteiro. Encontrei dois meus, um da Lia e nenhum que some 340."

**NekoSlack:** `general`

- bento (chat) "HOJE TEM RELATÓRIO DA VIRADA!!! 🚀 faltam CINCO semanas!!! eu já contei pra todo mundo!!!"
- dora (chat) "preciso de um *uau* às 17h31. pode ser um uau pequeno"
- narrator "A tampa da pizza continua de pé, entre o monitor da Lia e o meu. Ninguém teve coragem de jogar fora."
- mc "Dá pra publicar. O total sai bonito. Ninguém ia reparar na diferença."
- narrator "A Yara não diz nada. Gira a cadeira um pouco. Só um pouco."
- mc "...Eu ia."
- yara (explaining) "Então ensina o script a recusar."
- mc "Recusar? Ele é um script."
- yara "Os dois totais já estão nele. Se não baterem, ele para. E diz por quê."
- narrator "Passei duas semanas tentando fazer a tela não ficar vermelha. Agora eu vou pedir."

**→ Guia Mangá: `raise`**

**→ Desafio `ch02_stop_report`**

**Cenário:** `pixelneko_data_room`

- tela `ValueError: totals differ`
- narrator "Vermelha. Inteira. De propósito."
- narrator "Na segunda, uma tela dessa cor, com dois metros, quase me matou. Hoje fui eu que escrevi o recado."
- yara (smug) "Recusou um número errado no primeiro dia. Contrata ele."
- narrator "Ela puxa a cadeira pra perto. Do script, eu acho."
- yara (neutral) "Desta vez foi você que mandou parar. Tem três minutos de perguntas."

### PERGUNTAR (saída: "Abrir os dados")

- **"Por que é bom o programa parar de propósito?"** (abre `versus_try`)
  - yara (explaining) "Relatório que não chega, alguém cobra. Relatório errado que chega, alguém comemora."
  - mc "Com bolo."
  - yara (neutral) "Com bolo."
- **"E qual é a diferença pro `try`?"** (`versus_try`, só depois de aberta)
  - yara (explaining) "`try` é a rede: você espera a queda e continua. `raise` é o apito: a conta não fecha, ninguém passa."
  - mc "Então eu sou o juiz."
  - yara (smug) "Você é o apito."
- **"Você já publicou um número errado?"**
  - yara (neutral) "Já deixei passar uma coisa. Uma vez."
  - mc "E aí?"
  - narrator "A mão dela sobe até o fone, desiste e volta pro teclado."
  - yara "E aí sobraram dois minutos de perguntas."
- **"A gente avisa a Dora?"**
  - yara (neutral) "Avisa que atrasa."
  - mc "Ela vai querer a hora exata, com contagem regressiva de banner novo."
  - yara (smug) "17h44."
- **"E se ninguém fosse reparar nas 340?"**
  - yara (neutral) "Você reparou."
  - narrator "Ela diz isso pra tela, não pra mim. Eu fico com a frase assim mesmo."

- narrator "O celular pisca. A Dora já está contando os minutos."

**NekoSlack:** `dora`

- dora (chat) "17h31 tá de pé?"

### RESPONDER

1. **"Hoje não tem *uau*."**
   - dora (chat) "..."
   - dora (chat) "nem um uauzinho"
   - mc (chat) "Nem um uauzinho. Tem uma coisa certa. Atrasada."
   - dora (chat) "ok. mudei o banner pra 'em breve'. ele fica bonito também"
2. **"Tem. Não é do tipo bom."**
   - dora (chat) "existe outro tipo?"
   - mc (chat) "Existe. Te conto quando eu entender."
   - dora (chat) "vou deixar o fundo preto preparado"
3. **"Posso te explicar por voz?"**
   - narrator "O telefone toca antes de eu largar o teclado."
   - narrator "Explico que o número não fecha. Silêncio. Depois, um barulho de caneta riscando um cartaz inteiro."
   - dora (chat) "obrigada por ligar. todo mundo me conta isso por emoji"

## Cena 2 · O bug dela

- narrator "A Lia chegou perto sem fazer barulho. Eu não sabia que ela conseguia."
- lia (sad) "Desculpa. O bug é meu. Eu tiro. É rapidinho, eu tiro."

### RESPONDER

1. **"Abre comigo, então."**
   - lia "Aí você vai ver tudo."
   - mc "Eu já vi. Hoje de madrugada eu até fechei um parêntese seu."
   - narrator "Ela me olha. Puxa o notebook pro meio da mesa, em vez de pro colo."
2. **"Antes me conta o que você viu."**
   - lia "O número pulou. Entre um aceno e outro."
   - yara (neutral) "Que número?"
   - narrator "A Lia olha pra tampa."
3. **"Empurrar um biscoito até ela."** *(ação, não vira mensagem)*
   - narrator "O biscoito atravessa a mesa e passa bem na frente da Yara. Ela deixa passar."
   - lia "...É de chocolate."
   - mc "Come primeiro. Depois você tira o que quiser."
- narrator "Ela abre o arquivo. Acha a linha que conta. Seleciona. O dedo fica em cima da tecla."
- narrator "Não desce."
- narrator "Ela solta o mouse. Estica o braço. Pega a tampa."
- *imagem:* `pizza_lid_marked`
- lia "Quatrocentas e cinquenta e oito menos cento e dezoito."
- mc "Trezentas e quarenta."
- lia (neutral) "Se eu contasse dobrado, cento e dezoito virava duzentas e trinta e seis."
- narrator "A Yara tira a mão do mouse."
- lia "Eu vi. Eu vi pular e achei que era eu."
- narrator "Ela diz mais uma coisa. Baixo. Tão baixo que o ar-condicionado passa por cima."
- yara "Repete."
- lia "...E se a gente comparar o segundo? O segundo em que cada uma nasceu."
- narrator "Ninguém fala. A Yara já está abrindo os dados."
- yara "Abrir, separar, contar. Você já fez os três. Nunca no mesmo dia."

**→ Desafio `ch02_same_second`**

## Cena 3 · Boa, Lia

**Cenário:** `pixelneko_data_room`

- narrator "Roda com a semana inteira. Sete dias, onze países."
- tela `3:07:07 -> 340`
- narrator "Uma linha. Trezentas e quarenta contas. Um segundo."
- mc "Gente não faz isso."
- narrator "Ninguém combina de criar conta às 3h07 e sete segundos. Nem casal. Nem gêmeo."
- yara (neutral) "Outras madrugadas?"
- narrator "Rolo. Segunda, um montinho. Quarta, outro. Sempre de madrugada, sempre no mesmo segundo."
- yara "Era a pergunta de quarta. Alguma voltou?"
- narrator "Cruzo com o registro do servidor. Nenhuma voltou."
- yara (explaining) "O bônus caiu no mesmo segundo."
- lia (explaining) "O serviço de boas-vindas é rápido, ué! Esse nunca deu um erro!"
- narrator "Elas ganham as gemas e ficam paradas. Não entram na missão um. Não abrem o mapa."
- mc "O corte olha o primeiro dia de jogo. Elas nunca jogaram. Passaram direto."
- narrator "Eu já vi isso."
- mc "Em arena. O adversário que nasce do seu lado, pega o prêmio e anda contra a parede."
- mc "São bots."
- narrator "A palavra fica no meio da mesa, do lado da tampa. Ninguém quer encostar nela."
- narrator "A Yara para de digitar. Tira os olhos do monitor. Os dois, ao mesmo tempo."
- yara "Quem assina isto no relatório?"

### RESPONDER

1. **"A Lia."**
   - narrator "E mais nada. Fecho a boca enquanto está certo."
   - narrator "A Lia olha pra trás. Procura outra Lia. Não tem."
2. **"Ela viu o número pular. Anotou. Está na tampa."**
   - lia (panic) "Mas eu achei que era bug meu!"
   - mc "Mas anotou."
   - lia "Com molho!"
   - mc "Com a hora."
3. **"Empurrar o notebook pra Lia apresentar."** *(ação, não vira mensagem)*
   - lia (sad) "É que... o número... ele..."
   - narrator "Na primeira linha, a voz falha. Na segunda, ela limpa a garganta. Na terceira, ela aponta."
   - lia (explaining) "Aqui. Trezentas e quarenta. No mesmo segundo. Não é gente."

**Ilustração:** `ch02_cg2`

- narrator "{w=0.6}..."
- yara "Boa, Lia."
- narrator "Duas palavras. A Yara usou duas palavras, e a Lia desaprendeu a ter braços."
- narrator "Ela tenta os bolsos. Tenta a caneca. Tenta uma continência. Volta pra tampa e segura firme."
- narrator "Conto até quarenta. Ela ainda não piscou."

**Cenário:** `pixelneko_data_room`

- narrator "Eu devo estar sorrindo. Porque a Yara repara. Repara que eu reparei."

### RESPONDER

1. **"Fingir que está lendo a tela."** *(ação, não vira mensagem)*
   - yara (neutral) "Seu monitor está desligado."
   - mc "Eu tava lendo antes."
2. **"Foram duas palavras."**
   - yara (blush) "Contou errado."
   - mc "Quantas foram?"
   - yara (neutral) "Volta pro incidente."
3. **"Sorrir e ficar quieto."** *(ação, não vira mensagem)*
   - narrator "Ela sustenta o meu olhar por um segundo. Aperta Enter. Nenhuma tela tinha pedido Enter."
   - yara (blush) "...Trabalha."
- narrator "Puxo uma cadeira pra Lia. Ela agradece e senta na mesa."

### PERGUNTAR (saída: "Deixar ela respirar")

- **"Como você pensou em olhar o segundo?"** (abre `per_second`)
  - lia (neutral) "Eu nunca consegui apertar nada junto com ninguém. Nem botão, nem palma de parabéns."
  - lia (excited) "Aí trezentas e quarenta contas apertam juntas? De onze países? Ensaiaram onde?"
- **"E como a gente conta por segundo?"** (`per_second`, só depois de aberta)
  - lia (explaining) "Igual aos grãos! Só que é um montinho por segundo, em vez de um por país!"
  - narrator "Ponho a mão no bolso. Ainda tem um grão. Acho que é do Brasil."
- **"Quer que eu repita as duas palavras?"**
  - mc "Boa, Lia."
  - lia (blush) "Não vale! Tem que ser com cara de quem tá lendo contrato!"
  - narrator "Franzo a testa, penso em imposto e repito."
  - lia "Para! Para, que eu tô sentada numa mesa e ela tem rodinha!"
- **"O que um bot ganha com isso?"**
  - lia (neutral) "O bônus de boas-vindas. Umas geminhas."
  - mc "E depois?"
  - lia "Some. Quem é que vai numa festa, pega um brigadeiro e vai embora?"
  - narrator "Da mesa dela, sem virar a cabeça, a Yara responde."
  - yara "Não sei. Anota essa pergunta."
- **"Você ia mesmo apagar?"**
  - lia (sad) "Já tava com o dedo em cima."
  - narrator "Ela passa a mão na tampa. O 118, a setinha, o 458 e uma digital de molho."
  - lia (neutral) "Eu anotei e não acreditei em mim. Só a pizza acreditou."

## Cena 4 · Uma pasta maior

- narrator "Mando as trezentas e quarenta pra Íris. Desta vez, com a pergunta certa. Ela responde em nove segundos."

**NekoSlack:** `iris`

- iris (chat) "Confirmo as 340. Não joguem fora a tampa. Vou precisar de uma pasta maior."
- narrator "Eu não falei de tampa nenhuma."
- yara (neutral) "Ela quer a tampa inteira. Quem fica responsável?"

### RESPONDER

1. **"Eu. Atrás do meu monitor."**
   - yara "Tem molho."
   - mc "Tem prova."
   - narrator "Ela procura um argumento e não acha. Procura um plástico e acha."
2. **"Eu. Na minha gaveta."**
   - lia (grin) "Não cabe!"
   - narrator "Não cabe. A gaveta fica um palmo aberta, com uma ponta de papelão pra fora."
   - lia (neutral) "...Parece que ela tá espiando."
3. **"Eu. Levo pra casa e trago na segunda."**
   - narrator "Mais tarde, no ônibus, vou com ela no colo. Uma senhora pergunta se sobrou pizza."
   - mc "Só a prova."
   - narrator "Ela desce no ponto seguinte."
- narrator "No quadro branco tem a semana inteira em números. 9.888. 611 [CH02_MISSING_NAMES[ch02_missing_name]!t]. 4.100. Uma tela vermelha, desenhada com carinho demais."
- narrator "A Yara põe mais um ponto: '340'. Me passa a caneta."
- narrator "Escrevo embaixo: 'vistas pela Lia'. A linha sobe. A Yara não apaga."
- narrator "A Yara põe o fone. A Lia leva a caneca vazia pra copa."
- narrator "Pela porta, ouço duas palavras, bem baixinho, com a voz da Yara. A cafeteira não responde."

## Tempo livre

## Gancho

**Cenário:** `player_bedroom_night`

- narrator "Sábado, dez da noite. A Semana 2 acabou. Estou deitado, tentando pensar em nada, e o nada tem trezentas e quarenta contas."

**NekoSlack:** `iris`

- iris (chat) "O saldo das 340 é zero."

### RESPONDER

1. **"Elas gastaram as gemas?"**
   - iris (chat) "Não há compra. Não há item. Não há uso."
2. **"Zero? Mas elas ganharam o bônus."**
   - iris (chat) "Ganharam. Tenho os 340 recibos."
3. **"É sábado à noite, Íris."**
   - iris (chat) "Sim. Ela também não conseguiu dormir."
   - narrator "'Ela' é a tabela. Eu acho."
- iris (chat) "Ganharam gemas e não gastaram no jogo. Mesmo assim, as gemas não estão mais lá."
- iris (chat) "Eu sei onde tudo fica guardado. Isso, não."
- narrator "Três pontinhos. Somem. Voltam."
- iris (chat) "Segunda-feira eu desço."
- narrator "A Íris nunca desce. Tem gente que trabalha aqui há um ano e acha que ela é um programa."
- narrator "Apago a luz. Em algum lugar do prédio, um elevador ganhou um compromisso."

**Sábado, 6h10:** se ele aceitou o convite da Lia nesta sexta, toca aqui o Bond Event Lia 2 (`bond-lia-2.md`).

### Tempo livre · Copa

**Cenário:** `pixelneko_break_room`

- narrator "A Lia está sozinha com a cafeteira. De costas pra porta. Falando baixo."
- lia (neutral) "Boa, Lia."
- narrator "Ela muda a voz. Mais grave. Ajeita um fone que não existe."
- lia "Boa. Lia."
- narrator "A cafeteira apita. Ela faz uma reverência."
- mc "Ela concordou?"
- lia (panic) "HÁ QUANTO TEMPO VOCÊ TÁ AÍ?"
- mc "Uma boa Lia e meia."
- narrator "Ela enfia a cara na caneca. Está vazia. Ela bebe assim mesmo."

### Tempo livre · Lobby

**Cenário:** `pixelneko_lobby_night`

- narrator "A Yara está parada diante do telão. A linha dos jogadores atravessa a tela, lisa. Não sobe. Não desce."
- mc "Tá bonita."
- yara (neutral) "Está lisa."
- mc "Isso é ruim?"
- narrator "Ela demora. O telão reflete nos olhos dela, um risco ciano em cada um."
- yara "Quando muita gente entra de uma vez, ela treme. Hoje entraram trezentas e quarenta no mesmo segundo."
- narrator "Olho pra linha. Ela não tremeu."
- yara (sad) "Vai pra casa. É sexta."
- narrator "Ela não sai do lugar. Eu fico mais um pouco. Ela não me manda embora de novo."
