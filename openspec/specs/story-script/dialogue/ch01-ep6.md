# 1.6 · Mil e duzentos, menos alguém (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch01.md`, episódio 1.6.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única. Só "Quem ele chama primeiro" paga ponto (1 ponto).

---

## Cena 1 · O braço

**Quarta, 18h20. Lobby quase vazio.**

- narrator "Dezoito e vinte. A luz do lobby tem sensor. Se ninguém se mexe por três minutos, ela conclui que o prédio morreu."
- narrator "Escuro."
- narrator "Levanto o braço. A luz volta."
- narrator "Tô há uma hora no chão, com o notebook no colo. O piso range quando eu respiro. A gente já tem uma relação."
- mc "Mil e duzentos."
- narrator "É quanta gente o telão conta hoje no servidor 7. O da guilda. Eu li esse número do alto da escada e não consegui mais desler."

**Se `ch00_lobby_focus` = telão**
- mc "{i}(No domingo eu quis consertar essa linha com um palpite. Hoje eu trouxe a conta.){/i}"

**Nos outros casos**
- mc "{i}(No domingo eu nem olhei direito pra esse telão. Hoje a gente tá se encarando.){/i}"

- narrator "Ninguém pediu isso. Não tem tarefa, não tem prazo, não tem Dora. Eu tô trabalhando por gosto. Minha mãe não pode saber."
- narrator "A lista tem vinte e quatro linhas, uma por hora. Cada linha diz quanta gente nova no dia passou na regra de ontem: entrou **e** jogou."
- mc "Soma tudo, dá mil e duzentos, eu janto. Um plano simples."
- tela `total = 45`
- mc "Quarenta e cinco."
- narrator "Quarenta e cinco pessoas não enchem nem o ônibus do Zeca."
- narrator "Olho a última hora da lista. Quarenta e cinco. O computador contou as vinte e quatro e só se lembrou da que acabou de sair."
- narrator "Escuro. Braço. Luz."
- narrator "O NekoSlack apita."

**NekoSlack · `#dados-alertas`**
- Alerta "Movimento no lobby após o expediente. Duração: 1h02. Padrão: repetitivo."

### RESPONDER · O alarme do próprio braço
1. **"Sou eu. É o meu braço."**
   - Alerta "Mensagem não reconhecida: 'braço'."
   - Lia "kkkkk qual dos dois"
   - mc "{i}(O esquerdo. O direito tá de folga.){/i}"
2. **"Alarme falso. Está tudo sob controle."**
   - Alerta "Movimento no lobby após o expediente. Duração: 1h03."
   - narrator "A Yara reage com um ponto. No alarme, não em mim."
3. **"Dá pra manter a luz acesa? Tô no meio de uma conta."**
   - Lia "que conta??"
   - Yara "Que conta."
   - narrator "A mesma pergunta duas vezes. Só uma me fez ajeitar a coluna."

- mc "Tá. A conta tem que lembrar das horas anteriores. Eu já vi esse filme no domingo, com mochila."

**→ Guia Mangá: `for` com soma (o do Cap. 0). → DESAFIO A.**

---

## Cena 2 · Novecentos e sessenta e oito

- tela `total = 968`
- mc "Agora sim! Novecentos e..."
- narrator "Olho o telão. Mil e duzentos. Olho o notebook. Novecentos e sessenta e oito."
- narrator "Refaço. 968."
- narrator "Desligo o notebook, conto até dez, ligo. Ele me dá boa-noite pelo nome. 968."
- mc "Eu esperava errar por uns três. Gente que entra, olha o menu e vai embora."
- mc "Duzentos e trinta e dois não é gente olhando o menu. É uma escola inteira."
- narrator "Na recepção, o gato do logo sorri pra mim. Está sorrindo assim desde domingo. Pode ser que ele saiba."

### RESPONDER · Antes da quarta conta, ao gato do logo
1. **"Se der mil e duzentos, eu nunca mais peço um SSR."**
   - narrator "Espero três segundos pelo milagre."
   - tela `total = 968`
   - mc "Tá. O combinado foi desfeito. Eu quero o SSR."
2. **"Fala a verdade. Foi você."**
   - narrator "O gato sustenta o olhar. Ele é de fibra de vidro. Tem vantagem."
   - tela `total = 968`
   - mc "Isso não te inocenta."
3. **Não dizer nada. Só encostar a mão na pata dele.**
   - narrator "Fria. Um pouco de pó. Alguém escreveu 'me lava' atrás da orelha."
   - tela `total = 968`

- mc "Fiz quatro vezes. Deu igual. Eu nunca fiz nada igual quatro vezes na vida."
- narrator "Então o errado sou eu. Penso nisso e fico quase aliviado. É um lugar que eu conheço, já sei onde fica o banheiro."
- narrator "Só que eu preciso de alguém que olhe e diga."

### RESPONDER · Quem ele chama primeiro
1. **Chamar a Yara.** *(+1 Yara)*
   - mc "{i}(Digito: 'tá ocupada?'. Apago. Digito: 'travei'. Envio.){/i}"
   - narrator "O elevador abre em quarenta segundos. A Yara sai de casaco, com a bolsa no ombro."
   - yara (neutral) "Eu tava passando."
   - narrator "O visor do elevador ficou parado no andar dela desde as seis. Eu vi. Eu tava precisando de alguma coisa pra olhar."
2. **Chamar a Lia.** *(+1 Lia)*
   - mc "{i}(Digito: 'você sabe contar?'. Ela responde antes de eu mandar o ponto.){/i}"
   - narrator "A escada treme. A Lia desce de dois em dois degraus, com um pacote de salgadinho aberto na boca."
   - lia (excited) "Fei! Até fuzentos! Fepois eu invento!"
   - narrator "Ela tira o pacote dos dentes e senta no chão do meu lado sem perguntar por que a gente mora no chão."
3. **Chamar o gato.** *(sem pontos; a escolha volta, sem esta opção)*
   - mc "Você viu tudo. Vai testemunhar?"
   - narrator "Escuro."
   - narrator "Levanto o braço. O gato não levantou nada. Preciso de um ser humano."

### PERGUNTAR · A quem chegou primeiro

*As três perguntas são iguais; a resposta é de quem ele chamou.*

- **"Por que o total voltava pro zero?"**
  - *Com a Yara:*
  - yara (explaining) "Você zerava dentro da repetição. Cada hora começava do nada e apagava a anterior."
  - mc "Eu contratei um caixa que esvazia a gaveta a cada cliente."
  - yara (smug) "E ele foi muito pontual."
  - *Com a Lia:*
  - lia (explaining) "O zero tava morando dentro do `for`! Toda volta ele acordava e dizia 'bom dia, vamos começar!'"
  - mc "E a hora anterior?"
  - lia (neutral) "Virou lenda. Agora ele acorda uma vez só, do lado de fora."
- **"O que você tava fazendo aqui a essa hora?"**
  - *Com a Yara:*
  - yara "Trabalhando."
  - mc "De bolsa no ombro?"
  - yara (blush) "Trabalhando em ir embora."
  - *Com a Lia:*
  - lia (grin) "Esperando o ônibus esvaziar! O das seis é um boss de trinta pessoas!"
  - narrator "Ela confere a hora no pulso. Não tem relógio nesse pulso. Nunca teve."
  - lia (neutral) "...Tá, eu vi o alerta. Ninguém devia fazer conta triste sozinho."
- **"O telão já errou antes?"**
  - *Com a Yara:*
  - yara (neutral) "Ele mostra o que entregam pra ele."
  - mc "Isso não foi um não."
  - narrator "Ela olha o telão por cima do meu ombro. Depois escolhe um pedaço do chão para olhar."
  - *Com a Lia:*
  - lia (grin) "Uma vez ele ficou de cabeça pra baixo! O Bento comemorou a queda a tarde inteira!"
  - mc "E alguém percebeu?"
  - lia (neutral) "A Yara. Ela virou o pescoço, anotou e desvirou."
- **[Vem ver a conta]**

**Se chamou a Yara**
- narrator "A porta da escada bate. A Lia aparece com um pacote de salgadinho e a cara de quem não foi convidada pra festa."
- lia (excited) "Conta misteriosa à noite e NINGUÉM me chama? Eu trouxe comida!"

**Se chamou a Lia**
- narrator "O elevador apita. A Yara está dentro, de casaco, olhando pra frente, como se o elevador tivesse decidido sozinho."
- yara (neutral) "Ouvi mastigação."

---

## Cena 3 · Outra testemunha

- narrator "Viro a tela pras duas. O telão, em cima. O meu número, embaixo. Parece jogo dos sete erros, só que com um."
- yara (neutral) "Ninguém te pediu essa conta."
- mc "Eu sei."
- yara "...Continua."
- lia (neutral) "Duzentos e trinta e dois a menos? É pouco ou é muito? Pera, eu vou ver!"
- narrator "Ela abre um guardanapo no chão e começa a enfileirar salgadinhos. Um por jogador."
- yara (neutral) "Você contou como?"
- mc "Hora por hora. Só quem jogou de verdade. Quatro vezes."
- yara "Do mesmo jeito, as quatro?"
- mc "...Do mesmo jeito, as quatro."
- lia (panic) "Quarenta e sete, quarenta e oito... alguém falou 'quatro'! Agora eu não sei mais!"

### RESPONDER · "De quem é o erro?", pergunta a Yara
1. **"Meu."**
   - yara (neutral) "Quatro contas dizem que não."
   - mc "As quatro são minhas. Elas me protegem."
   - yara (smug) "Então arruma uma que não te conheça."
2. **"Do telão."**
   - yara (neutral) "Cuidado. É caro ter razão."
   - mc "Dá pra parcelar?"
   - narrator "Ela não ri. Olha pro telão e faz a conta de quantas parcelas."
3. **"Do gato."**
   - lia (grin) "Ele tem histórico!"
   - yara "Ele nunca recebeu uma advertência."
   - lia (neutral) "É assim que eles agem."

- yara (explaining) "Errar quatro vezes igual acontece. Se a régua está torta, medir de novo não ajuda. Conta de outro jeito."
- mc "Que outro jeito? Eu só tenho um. Eu aprendi ele no domingo."
- lia (explaining) "Não soma nada! Pega a lista de jogadores e abre a porta da festa, um por um!"
- lia (excited) "Jogou? Entra! Não jogou? Vai conversar com o segurança! O `append` é a porta!"
- mc "E no fim eu olho quanta gente tem na festa."
- lia (grin) "Isso! E ninguém precisou de conta de mais!"
- yara (neutral) "Lista vazia primeiro. Uma lista cheia de ontem já começa mentindo."
- narrator "A Lia aproveita a frase e come a primeira fileira de jogadores."

**→ Guia Mangá: `append` com filtro. → DESAFIO B.**

---

## Cena 4 · A mesma resposta

- narrator "A porta da festa fecha. Pergunto quantos entraram."
- tela `len(played) = 968`
- narrator "Ninguém fala nada. A luz apaga. Ninguém levanta o braço."
- lia (neutral) "...Deu igual."
- narrator "Levanto o braço. A luz volta. O número também."

### RESPONDER · A primeira conta certa
1. **"Eu acertei?"**
   - yara (neutral) "Duas vezes. Por dois caminhos."
   - mc "Eu achei que ia ser mais gostoso."
   - narrator "A Lia me passa um salgadinho. Aceito. Era um jogador."
2. **"Eu preferia ter errado."**
   - lia (neutral) "Eu sei. Quando é erro meu, pelo menos eu sei onde ele dorme."
   - narrator "A Yara olha pra Lia por um segundo. Depois volta pro telão."
3. **Olhar pro telão e não dizer nada.**
   - narrator "Mil e duzentos, em azul, com sombra. É um número muito bem vestido."
   - narrator "Do meu lado, a Yara também não diz nada. A gente não diz nada no mesmo ritmo."

- mc "Então o telão tá errado?"
- narrator "Espero ela dizer 'arredondamento'. Seria tão fácil. Eu ia pra casa. Eu ia jantar."
- yara (neutral) "...Imprime as duzentas e trinta e duas."
- mc "As que sobraram?"
- yara "As que o telão conta e você não. Uma lista só. Nome, nível, partidas."
- lia (neutral) "E quem vai ler tudo isso?"
- yara "Ele. Amanhã."
- mc "Duzentas e trinta e duas pessoas, amanhã cedo. Vou levar café."
- lia (grin) "Pra elas? Que educado!"
- narrator "A Yara põe o fone nos ouvidos."
- narrator "O cabo do fone não está ligado em nada. Balança como se tivesse vento. Não tem."
- narrator "Tem perguntas que eu sei que são perguntas porque ninguém faz. A Lia olha o cabo, olha pra mim e oferece salgadinho."
- mc "Posso avisar no `#geral`?"
- yara "Ainda não."

### RESPONDER · "Ainda não"
1. **"Ainda não quer dizer que um dia sim."**
   - yara (neutral) "Quer dizer que hoje eu não sei explicar."
   - narrator "Ela fala isso baixo, pro notebook. Acho que ele também não esperava."
2. **"O Bento ia querer saber."**
   - yara "O Bento ia querer um motivo. Você tem um?"
   - mc "Tenho duzentos e trinta e dois e nenhum."
   - lia (neutral) "E ele ia mandar um bolo. De qualquer jeito, ele ia mandar um bolo."
3. **Guardar o celular no bolso.**
   - narrator "Ela vê o gesto. Não agradece. Afasta o meu notebook dois dedos da borda do balcão."
   - lia (grin) "Nota sete, esse aí."

- lia (excited) "A impressora da recepção é geniosa, tá? Ela demora pra esquentar. Tem que falar com ela de lado."

### PERGUNTAR · Às duas, enquanto a impressora esquenta
- **"Contar por outro caminho prova o quê?"**
  - yara (explaining) "Prova que o erro não mora no caminho. Pode morar na lista. Pode morar na regra."
  - mc "Então ainda pode ser eu."
  - yara (smug) "Pode. Mas agora você tem concorrência."
- **"Então `append` é o contrário de somar?"**
  - lia (explaining) "Somar guarda só o tamanho! O `append` guarda as pessoas! No fim você sabe quantos E sabe quem!"
  - mc "Com o total eu nunca ia poder imprimir ninguém."
  - lia (neutral) "Total não tem cara. Lista tem."
- **"Yara, quantas vezes você já conferiu esse telão?"**
  - narrator "Ela não ouve. Está de fone."
  - narrator "O fone não está ligado em nada."
  - yara (neutral) "...Hoje?"
- **"Quem são as duzentas e trinta e duas?"**
  - yara "Contas que entraram e não jogaram."
  - mc "Isso é o que elas fizeram. Eu perguntei quem são."
  - yara (neutral) "Eu também."
  - → abre **"Não pode ser gente que desistiu?"**
    - lia (grin) "Pode! Eu já desisti de jogo na tela de aceitar os termos!"
    - yara "Alguns, sim. Duzentos, no mesmo servidor?"
    - narrator "A Lia mastiga mais devagar."
- **[Ajudar a impressora]**

---

## Tempo livre · Até a impressora acordar

*O jogador escolhe um dos dois lugares.*

### Lobby, com a Lia
- narrator "Escuro. Desta vez quem levanta o braço é a Lia. Os dois braços. E um joelho."
- lia (excited) "Seu método é triste! Três minutos parado e um aceno? A luz merece coreografia!"

**PERGUNTAR**
- **"Qual é o passo?"**
  - lia (explaining) "Braço, braço, gira, desvia do gato! No refrão a gente finge que esqueceu alguma coisa e volta!"
  - narrator "Eu desvio do gato. O gato não coopera."
  - lia (grin) "Você dança igual a boneco de treino! Eu tô falando como elogio!"
- **"Você perdeu a conta dos salgadinhos?"**
  - lia (neutral) "Cheguei em cento e doze. Aí eu comi a prova."
  - mc "Então são quantos, afinal?"
  - lia "Uma barriga e meia. É muita gente, [player_name]."
- **"Por que você desceu tão rápido?"**
  - narrator "Ela para no meio do giro, com um pé no ar."
  - lia (neutral) "Eu já fiquei aqui embaixo com um número que não batia. Eu fiz ele bater. Não dormi bem."
  - lia (grin) "O seu você deixou torto! Achei chique!"
- **"Se eu apagar a luz de novo, você dança comigo?"** *(flerte leve)*
  - narrator "Escuro. Os dois parados. Ninguém levanta o braço. Um, dois, três segundos."
  - lia (neutral) "...Tem um salgadinho no meu cabelo, né?"
  - narrator "A luz volta. Tem dois."
- **[Voltar]**

### Escada de emergência, com a Yara
- narrator "Ela sobe quatro degraus e para. O casaco continua fechado. A bolsa continua no ombro. Ela continua não indo embora."
- yara (neutral) "Aqui não tem sensor. Pode ficar parado."

**PERGUNTAR**
- **"Quantas vezes você confere uma coisa?"**
  - yara "Eu contava. Parei."
  - mc "Por quê?"
  - yara (neutral) "O número começou a parecer de outra pessoa."
  - narrator "Ela testa o corrimão com a mão. Duas vezes. Percebe. Põe a mão no bolso."
- **"E como você sabe a hora de parar?"**
  - yara (explaining) "Dois caminhos, o mesmo resultado. Aí você para."
  - mc "Funciona?"
  - yara "Com número."
- **"Eu devia ter ido pra casa às seis?"**
  - yara (smug) "Devia. Está na política da empresa."
  - narrator "Ela tira da bolsa uma barra de cereal, parte ao meio e fica com a metade menor."
  - yara "Isso também. Página nove."
- **"O elevador ficou parado no seu andar desde as seis."**
  - yara (blush) "Manutenção."
  - mc "Tinha alguém dentro."
  - yara "Manutenção acompanhada. Come a barra."
- **[Voltar]**

---

## Gancho

- narrator "A impressora acorda com um gemido. A primeira folha sai. A segunda. A terceira."
- narrator "Eu recorto. A Lia empilha. A Yara confere. Nome, nível, partidas. Nome, nível, partidas."
- narrator "Na vigésima, eu paro a tesoura. Volto uma. Volto duas."
- mc "Yara. A impressora travou na mesma folha?"
- yara (neutral) "Não travou."
- narrator "A luz apaga. No escuro, ela continua imprimindo."
