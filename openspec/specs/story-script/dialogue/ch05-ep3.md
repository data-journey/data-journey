# 5.3 · Só Mais Uma Vez (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch05.md`, episódio 5.3.
**Leitura:** cada linha é uma caixa de texto. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Formato:** ninguém aparece em cena. `(voz)` é fala pela chamada, sem rosto nem sprite; `(chat)` é texto na janela. O protagonista sussurra o episódio inteiro.
**Pontos:** só o tempo livre paga: Yara +1 ou Maya +1.
**Quando:** quarta, das 2h50 às 3h30 da madrugada; tempo livre depois da chamada.
**Dona Nanci:** uma frase, pelo microfone, atrasada. A Lia fala pouco de propósito.

---

## Cena 1 · Chamada

**Cenário:** `player_bedroom_night`

- narrator "Quarta, dez pras três da manhã. Estou na cama, de fone, com o notebook no colo e a luz apagada."
- narrator "A parede do meu quarto é tão fina que eu sei o que o vizinho jantou. Por isso hoje eu só sussurro."
- narrator "Cinco janelas acesas no escuro. Nenhuma tem rosto."
- iris (voz) "Vou fazer a chamada. Quem estiver presente, faça um ruído, por gentileza."
- narrator "Uma caneta bate na mesa. Uma vez só, bem reta. É a própria Íris, dando o exemplo."
- narrator "Em outra janela, água correndo. Uma torneira. Ou chuva."
- maya (voz) "É a chaleira. Vocês a ouviram pensando?"
- narrator "Na terceira, um tecido pesado é puxado por cima de alguma coisa. Depois, uma voz de dentro de um travesseiro."
- yara (voz) "...Presente. Ninguém liga a câmera."
- mc "Ninguém ligou."
- yara (voz) "Continua assim."
- iris (voz) "Informo que estou de uniforme."
- mc "Ninguém tá vendo, Íris."
- iris (voz) "Por isso informo. Quarta janela. Lia."
- narrator "O microfone dela acende. Tiro um lado do fone, já esperando o grito. Vem um pacote de biscoito sendo fechado."
- lia (voz) "Tô aqui."
- narrator "Só isso. Confiro o meu volume. Está no máximo."
- narrator "Do outro lado da parede, o vizinho tosse. Ele não estava na lista, mas também está presente."
- maya (voz) "Está calmo. Vai deixar de estar às três e quatro."
- mc "Como é que você... Tá. Três e quatro. Até lá eu ensaio com o parceiro."
- narrator "Mando um pedido. Certinho. Com chave, com endereço, com filtro. Fiquei bom nisso."
- tela `503`
- mc "Cinco? Eu não conheço o cinco."
- narrator "Mando outro. `503`. Ela está brava. Só pode. Abro o campo de texto e digito bem baixinho."
- tela `"Desculpa o horário."   503`
- tela `"Desculpa de novo. Se eu fiz alguma coisa, me fala."   503`
- tela `"Desculpa."   503`
- narrator "Uma mola de colchão range na janela da Yara."
- yara (voz) "[player_name]. O que você tá escrevendo aí?"
- mc "Um pedido de desculpas."
- yara (voz) "Pra quem?"
- mc "Pro servidor."
- narrator "Ela boceja. Dá pra ouvir o bocejo perceber o que eu falei e parar no meio."
- yara (voz) "Começa com quatro, foi você. Começa com cinco, foi ela. Para de se desculpar com máquina quebrada."
- iris (voz) "As três desculpas estavam bem redigidas."
- mc "Então esse cinco..."
- yara (voz) "Ela caiu. Não é pessoal. É terça."
- iris (voz) "É quarta."
- yara (voz) "...É madrugada."

**→ Guia Mangá: `error_families`**

**→ Desafio A · 4xx x 5xx** *(classificar cada falha: corrigir o pedido ou tentar mais tarde; a chamada já vem pronta)*

- tela `4xx: fix the request\n5xx: try again later`
- narrator "Retiro as três desculpas. Guardo uma. Vai que eu preciso."

## Cena 2 · Duas portas fechadas

- mc "Se é só tentar mais tarde, eu mando ele tentar até dar certo. E vou buscar uma água."
- narrator "Escrevo um `while`. 'Enquanto não der certo, tenta.' Aperto. Ele sai correndo, feliz, feito filhote."
- narrator "Na cozinha, encho o copo. Bebo metade olhando a geladeira. Encho de novo. Volto na ponta do pé."
- narrator "O filhote ainda está correndo."
- tela `attempt 1198\nattempt 1199\nattempt 1200`
- mc "Para. Para, para, para."
- narrator "Não fui eu que parei. Foi ela."
- tela `Access suspended: pixelneko. Come back at 6:00.`
- narrator "'Voltem às seis.' Não é 'volte'. É 'voltem'. Ela fechou pra empresa inteira."
- iris (voz) "Mil e duzentas vezes. No lugar dela, eu também teria fechado a porta. Com um bilhete."
- mc "Mil e DUZENTAS?"
- narrator "Saiu alto. A parede responde na hora: três pancadas secas."
- narrator "Agora são duas portas fechadas."

### RESPONDER

1. **"Bater de volta, baixinho."** *(ação, não vira mensagem)*
   - narrator "Duas batidinhas. Pausa. Do outro lado, duas batidinhas."
   - iris (voz) "Isso foi um acordo ou uma ameaça? Preciso escolher a pasta."
2. **"Desculpa, parede. Desculpa, vizinho. Desculpa, servidor."**
   - yara (voz) "Dos três, você só acordou um."
   - mc "Qual?"
   - yara (voz) "O que paga aluguel."
3. **"Entrar debaixo do cobertor com o notebook."** *(ação, não vira mensagem)*
   - narrator "Agora somos eu, a tela e pouquíssimo oxigênio. Já ganhei raid nessas condições."
   - maya (voz) "O eco sumiu. Você entrou em uma caverna?"
   - yara (voz) "Entrou no método certo."
- mc "{i}(Eu já insisti assim num banner. O banner também não ligou de volta.){/i}"
- narrator "Alguém vai ter que contar ao parceiro que fui eu."

### RESPONDER

1. **"Eu mesmo escrevo."**
   - narrator "Escrevo duas linhas. O que foi, quem foi. Sem gatinho."
   - yara (voz) "Seis da manhã, então. Leva pão."
   - mc "É um sistema, Yara."
   - yara (voz) "Tem gente do outro lado dele. Gente come."
2. **"Íris, você tem uma carta pra isso?"**
   - iris (voz) "Tenho um modelo. Com três níveis de vergonha."
   - mc "Qual é o do meio?"
   - iris (voz) "'Lamentamos o entusiasmo.'"
3. **"Eu ligo às seis em ponto."**
   - narrator "E liguei. Mais tarde, com o sol nascendo. Uma voz de homem atendeu, tomando café."
   - narrator "Falei o meu nome e o da empresa. Ele ficou quieto um segundo."
   - narrator "'Ah', ele disse. 'O das mil e duzentas.'"

### PERGUNTAR · Yara, em sussurro (saída: "Voltar pro programa")

- **"Quando é que a culpa não é minha?"**
  - yara (voz) "Pedido certo, resposta quinhentos e pouco. Caiu do lado de lá. Espera e tenta depois."
  - mc "E com quatrocentos e pouco?"
  - yara (voz) "Repetir igual dá igual. Muda o pedido."
- **"O `while` não sabe quando parar?"**
  - yara (voz) "Não. A cada volta ele pergunta a mesma coisa: 'ainda vale?'"
  - mc "E se sempre valer? No gacha, pelo menos o pity me para."
  - yara (voz) "Você vai buscar água. Ele gasta o bom nome da empresa."
- **"Isso que eu ouvi é um cobertor?"** (abre `night_voice`)
  - yara (voz) "É isolamento acústico."
  - narrator "O isolamento acústico boceja."
- **"Sua voz fica diferente de madrugada."** (`night_voice`, só depois de aberta)
  - narrator "Silêncio. Uma mola de colchão."
  - yara (voz) "É compressão de áudio."
  - mc "Eu gostei da compressão."
  - yara (voz) "...Mil e duzentas vezes, [player_name]. Concentra."

- yara (voz) "Insistir pode. Com número. Diz quantas vezes ele tenta antes de desistir."
- mc "E testo isso onde? Ela não abre até as seis."
- yara (voz) "Testa na gente. O boas-vindas tem uma cópia de treino. Ali não chega gema de verdade."
- narrator "Faz sentido. Peço o mesmo presente várias vezes, a nossa porta me barra, e eu vejo o programa parar direitinho."
- narrator "O microfone da Lia acende. Apaga."

**→ Guia Mangá: `while`**

**→ Desafio B · `while`** *(condição de parada e contagem de tentativas; a chamada que pede o presente já vem pronta)*

## Cena 3 · Vinte

- narrator "Uma conta de teste pede o presente de boas-vindas. Recebe."
- narrator "Ótimo. Agora a mesma conta pede o mesmo presente. Agora vem o 'não'."
- tela `attempt 2: 200   gift sent`
- mc "...Deve ser o atraso. Vai barrar na terceira."
- tela `attempt 3: 200   gift sent`
- narrator "Quatro. Cinco. Seis. Ela entrega como quem dá bala em porta de loja."
- mc "Dez. Ela me deu dez, gente."
- iris (voz) "Onze."
- narrator "O meu programa para no vinte, porque agora ele sabe contar. Ela não."
- tela `attempts: 20   gifts: 20`
- narrator "Vinte pedidos. Vinte presentes. Uma conta só."
- narrator "Um segundo. Dois. Aí uma risada, atrasada, alta demais pra hora."
- lia (voz) "Olha só, o nosso é um amor de pessoa! Nem interfona!"
- narrator "É a voz da Dona Nanci. Era a vez de alguém emendar. A minha vez, acho."
- narrator "Abro a boca. Não acho a piada. Ninguém acha."
- narrator "O microfone dela apaga. Acende. Apaga."

### RESPONDER

1. **"Pedir o vinte e um."** *(ação, não vira mensagem)*
   - tela `attempt 21: 200   gift sent`
   - narrator "Veio. Passei a vida querendo um banner assim. Não tem graça nenhuma."
2. **"Parar."** *(ação, não vira mensagem)*
   - maya (voz) "Você parou. Ela não teria parado."
   - narrator "Tiro a mão do teclado. Ponho embaixo da perna, pra garantir."
3. **"Alguém quer ver mais uma?"**
   - narrator "Ninguém quer. Ouço a chaleira da Maya ser tirada do fogo."
   - iris (voz) "Vinte bastam. A ficha está completa."
- maya (voz) "Vocês ouviram? O serviço não hesitou nenhuma vez. Quem nunca hesita?"
- lia (voz) "É que ele é... ele é simpático, gente. Alguém fez ele simpático."
- yara (voz) "Quem?"
- lia (voz) "Sei lá. O campo de autor tá vazio."
- narrator "Ela sabe disso sem ninguém ter aberto o arquivo. Deve conhecer o corredor dela de cor."
- narrator "Abro uma janela só com ela. O ícone está sorrindo. É uma foto do verão passado, com a língua azul de sorvete."

### RESPONDER

1. **"Tudo bem aí?"**
   - narrator "Visto na hora. O 'digitando' aparece, some e aparece."
   - lia (chat) "tudo ótimo!! é sono!! vai dormir!!"
   - narrator "Seis exclamações. Ela costuma chegar lá com duas."
2. **"Enviar uma figurinha de biscoito."** *(ação, não vira mensagem)*
   - lia (chat) "esse é de maizena! isso é biscoito de hospital!"
   - mc (chat) "Era o que tinha no teclado."
   - narrator "Ela responde com um gatinho. O gatinho está olhando pro lado."
3. **"Não escrever nada."** *(ação, não vira mensagem)*
   - narrator "O ícone dela continua sorrindo. Ícone é sempre o último a saber."
   - narrator "Aumento um pouco a janela dela. Só um pouco. As outras se apertam."

- yara (voz) "Três e um."
- narrator "Ninguém responde. Faltam três minutos. No escuro, cabe uma pergunta pra cada janela."

### PERGUNTAR · Uma pergunta por janela (saída: "Olhar o relógio")

- **"Íris, por que o uniforme?"**
  - iris (voz) "É horário de serviço. E o crachá não prende em pijama."
  - mc "Você tentou?"
  - iris (voz) "O furo já tem ficha."
- **"Maya, como você sabia a hora?"**
  - maya (voz) "Você olhou para as contas, uma a uma. Eu olhei só para o relógio delas."
  - maya (voz) "Se chove toda noite na mesma hora, ainda é previsão?"
  - narrator "Ela fala baixinho, e eu confiro se a minha janela está fechada."
- **"Lia, cê tá aí?"**
  - narrator "O microfone acende. Ouço ela tomar ar. Apaga."
  - lia (chat) "tô! é que a Dona Nanci já foi deitar!"

## Cena 4 · Três e quatro

- mc "O parceiro só abre às seis. Então hoje eles não pegam nada, né?"
- yara (voz) "O parceiro entrega às seis. A nossa porta anota o pedido agora. E promete."
- narrator "Abro o registro do serviço. O de verdade. Está parado. Uma linha em branco, piscando."
- tela `03:04:02   new account   gift: promised`
- narrator "Uma."
- tela `03:04:02   new account   gift: promised\n03:04:02   new account   gift: promised\n03:04:02   new account   gift: promised`
- narrator "No mesmo segundo. Depois não dá mais pra ler uma por uma."
- narrator "A lista cresce. Cada linha acende um pouco o meu quarto. Devem estar as cinco caras azuis, cada uma na sua casa."
- narrator "Cada conta nova diz 'oi'. A nossa porta responde 'bem-vindo' e dá a mão. Pra todas. Com a mesma educação."

### RESPONDER

1. **"Contar as linhas, baixinho."** *(ação, não vira mensagem)*
   - narrator "No trinta e poucos eu me perco. A lista, não."
   - iris (voz) "Trinta e oito."
   - narrator "Ela segue contando de onde eu parei. Na quarenta e cinco, eu consigo entrar de novo."
2. **"Tá todo mundo vendo?"**
   - yara (voz) "Tô."
   - maya (voz) "Sim."
   - narrator "Faltam duas respostas. A Íris dá a dela batendo a caneta na mesa. A outra ninguém cobra."
3. **"Baixar o brilho da tela."** *(ação, não vira mensagem)*
   - narrator "As linhas continuam chegando. Só ficaram mais escuras."
   - yara (voz) "Não adianta."
   - mc "Como você sabe que eu baixei?"
   - yara (voz) "Eu baixei o meu."

**NekoSlack:** `general`

- bento (chat) "Também acordados?! 🦉 Que time!"
- narrator "São 3h11. Ninguém responde. Um minuto depois, ele reage à própria mensagem com um joinha."
- yara (voz) "Chega por hoje. Vão dormir."
- iris (voz) "Encerro a chamada às três e quatorze. Cinco presentes."
- narrator "As janelas se apagam uma por uma. A da Maya. A da Íris."
- narrator "A da Lia fica mais um pouco. Dá pra ouvir que ela está mexendo no mouse. Rolando alguma coisa. Bem devagar."
- narrator "Apaga."

## Tempo livre

## Gancho

**Cenário:** `player_bedroom_night`

- narrator "Três e meia. A lista parou de crescer faz pouco. Ela sempre para. Amanhã, às três e quatro, começa de novo."
- narrator "A gente achou a porta. Viu ela aberta, com a luz acesa. Eram cinco pessoas olhando, e ninguém disse quem foi que construiu."
- mc "{i}(O campo de autor tá vazio. Mas o arquivo está lá. Alguém digitou aquilo. Era só abrir e ler, não era?){/i}"

### Tempo livre · Ligação com a Yara

**Cenário:** `player_bedroom_night`

- *Yara +1*
- narrator "Quatro janelas se apagaram. A terceira, não."
- mc "Yara? Você esqueceu de desligar."
- narrator "Nada. Um teclado, ao longe. Quatro teclas, pausa. Quatro teclas."
- mc "Você não ia dormir?"
- narrator "O teclado para. Volta mais baixo. Acho que ela pôs alguma coisa embaixo dele."
- narrator "Podia desligar eu. O botão está bem aqui."
- narrator "Deito de lado, com o fone. Quatro teclas, pausa. Quatro teclas. Parece chuva com boa postura."
- mc "Isso é reunião?"
- yara (voz) "É."
- mc "Tem pauta?"
- narrator "Quatro teclas."
- narrator "Não sei quando eu dormi. Acordei às sete, com o fone torto. Chamada encerrada às 6h58. Duração: três horas e vinte e oito."

### Tempo livre · Mensagens com a Maya

**Cenário:** `player_bedroom_night`

- *Maya +1*
- maya (chat) "Seu quarto tem só uma cortina fina. Acertei?"
- narrator "Olho pra cortina. Olho pra câmera. Está desligada, com fita por cima."
- mc (chat) "Como você sabe?"
- maya (chat) "O eco. Tecido grosso engole o final das palavras. As suas chegaram inteiras."
- maya (chat) "A cama fica encostada na parede da direita. Há um copo em cima de algo de metal. E alguma coisa balança quando você ri."
- narrator "Viro o pescoço devagar. No puxador do armário tem um cabide. Um só. Com a minha camisa boa."
- mc (chat) "É um cabide."
- maya (chat) "Ele estava quieto hoje. Ninguém riu depois das três."
- narrator "Digito 'nem a Lia'. Não envio. Os três pontinhos da Maya aparecem e somem, como se ela tivesse lido."
- maya (chat) "Você também ouviu o que faltou?"
- narrator "Escrevo que sim. Lá no armário, o cabide não balança."
