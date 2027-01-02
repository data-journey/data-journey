# 3.3 · Vazio não é zero (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `ch03.md`, episódio 3.3.
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas: o jogador faz quantas quiser, na ordem que quiser, e sai quando quiser. **RESPONDER** é uma escolha única.
**Pontos:** nenhuma escolha paga.
**Quando:** terça, das 9h30 ao meio-dia; tempo livre na hora do almoço; gancho às 14h50.

---

## Cena 1 · Três caixas

**Cenário:** `pixelneko_gift_storage`

- narrator "Terça, nove e meia. O depósito de brindes tem cheiro de plástico novo e uns quarenta Dragões Estelares de pelúcia me encarando."
- narrator "O gato de papelão do mural também mora aqui. Está de castigo, virado pra parede."
- iris (neutral) "Bom dia. Não encoste nas prateleiras."
- mc "Nem nas de baixo?"
- iris "As de baixo são as que mais se assustam."
- narrator "Na prateleira do meio tem três caixas. Iguais. Mesmo papelão, mesmo tamanho."
- iris (explaining) "Chaveiros do Dragão Estelar. Diga quantos há em cada uma. Sem abrir."
- narrator "A primeira tem etiqueta: 'cinco'."
- mc "Cinco."
- narrator "A segunda está com a tampa levantada. Dá pra ver o fundo. Só tem fundo."
- mc "Zero."
- narrator "A terceira está lacrada. Não tem etiqueta nenhuma. Encosto o ouvido. Ela não colabora."
- mc "Zero também."
- narrator "A Íris cobre a lateral da caixa com a mão, como quem tapa um ouvido. Tarde demais."
- iris (sad) "Primeiro: você não abriu. Segundo: você disse zero. Terceiro: ela ouviu."
- mc "É uma caixa."
- iris "É uma caixa sobre a qual você mentiu."

### RESPONDER

1. **"Abrir."** *(ação, não vira mensagem)*
   - narrator "Puxo a fita. Ela sai inteira, com um suspiro. Dentro tem dois chaveiros e um bilhete: 'conferir'."
   - iris (neutral) "Agora são dois. Antes de você abrir, eram o quê?"
   - mc "...Não sei."
   - iris (happy) "Isso. Era isso."
2. **"Sacudir."** *(ação, não vira mensagem)*
   - narrator "Sacudo. A caixa faz 'tec'. A Íris faz um barulhinho também."
   - mc "Tem alguma coisa."
   - iris (panic) "Alguma coisa tonta."
3. **"Etiquetar com 'não sei'."**
   - narrator "Escrevo 'não sei' numa etiqueta e colo no meio da tampa. Fica torta. Ela não endireita."
   - iris (blush) "Posso ficar com a caneta que você usou?"
   - mc "É a da tampinha dourada."
   - iris (neutral) "Eu sei. Por isso perguntei sentindo que não."
- narrator "Tem. Não tem. Ninguém olhou. Eu passei a vida achando que as duas últimas eram a mesma coisa."

## Cena 2 · A teoria

- narrator "Abro o caderno. 'SEM PAÍS = CULPADO', com dois sublinhados. De dia ela parece mais gorda."
- mc "Tá, a caixa é inocente. Mas conta sem país é outra história. Quem esconde o país tá escondendo alguma coisa."
- iris (neutral) "Mostre-me essas pessoas, então."
- narrator "Escrevo a consulta com a letra mais firme que eu tenho. País igual a vazio. Aperto."
- tela `WHERE country = NULL\n0 rows`
- mc "Zero linhas. Sumiram!"
- mc "Eles sabem. Eles sabem que a gente tá olhando. Apagaram as provas!"
- narrator "Chego a olhar por cima do ombro. Só tem dragão de pelúcia."
- iris (explaining) "Ninguém apagou nada. Você perguntou quem é igual ao vazio. Vazio não é igual a nada."
- mc "Nem a outro vazio?"
- iris "Nem a outro vazio. Duas caixas lacradas. Você juraria que têm a mesma coisa dentro?"
- narrator "Olho pra terceira caixa. Dessa vez eu fico quieto."

**→ Guia Mangá: `null`**

**→ Desafio A · `NULL`** *(trocar a pergunta do `WHERE` para `IS NULL`)*

- narrator "Agora elas aparecem. Desço a lista com cara de quem já ganhou. Apelidos iguais, apelidos iguais, apelidos iguais."
- narrator "E uma linha que não tem nada a ver com as outras."
- tela `P40   country:        guild bosses in a row: 214`
- mc "Duzentos e quatorze chefes de guilda seguidos. Sem faltar um dia."
- iris (happy) "Conta do beta. Quando esta pessoa chegou, a pergunta do país ainda não existia."
- mc "Então o país tá em branco porque..."
- iris (neutral) "Em branco quer dizer que ninguém perguntou. Não quer dizer culpa."
- narrator "`P40`. Esse número me lembra alguma coisa. Deve ser vaga de estacionamento."
- narrator "Não pergunto de quem é. Isso eu aprendi na escada do lobby: abre só o que precisa, depois fecha."
- mc "Esse aí é gente."
- narrator "Digo em voz alta, com a mão no peito. Até os dragões ouviram."
- narrator "Arranco a folha do caderno. Amasso. Acerto a lixeira de primeira."
- narrator "A Íris vai até a lixeira e resgata a folha."

### RESPONDER

1. **"Um minuto de silêncio por ela."**
   - mc "Viveu uma noite e acusou muita gente. Nem evento limitado acaba tão rápido."
   - iris (neutral) "Um minuto. Eu marco."
   - narrator "Ela marca mesmo. É um minuto muito comprido pra se passar olhando uma lixeira."
2. **"Por que guardar uma ideia errada?"**
   - iris (explaining) "Para reconhecer a prima dela quando aparecer."
   - narrator "Ela desamassa o papel com a régua e escreve no canto: 'usada uma vez'."
3. **"Melhor queimar."**
   - iris (panic) "Aqui? Com papelão?"
   - narrator "Os olhos dela medem a distância até o extintor. Depois voltam e me pegam rindo."
   - iris (neutral) "Ah. Era humor. Avise quando for humor."
- narrator "A teoria vai pra uma pasta. A pasta vai pra debaixo do braço dela. Acho que é onde ficam as coisas que ainda vão servir."

### PERGUNTAR · Íris (saída: "Descer da prateleira")

- **"Por que `= NULL` não funciona?"** (abre `no_error`)
  - iris (explaining) "Você perguntou se era igual a uma coisa que ninguém sabe qual é."
  - mc "E o banco responde que não?"
  - iris "Responde que também não sabe. Linha sem resposta fica de fora."
- **"E por que ele não avisa que eu errei?"** (`no_error`, só depois de aberta)
  - iris (neutral) "Porque a pergunta está bem escrita. Só não tem quem responda."
  - iris "Desconfie de zero linhas. Às vezes é resposta. Às vezes é educação."
- **"Já te deixaram em branco?"**
  - narrator "Ela pega a terceira caixa e tira dela um pó que não existe."
  - iris (neutral) "Quando ninguém pergunta o que tem dentro, começam a empilhar coisas em cima."
  - mc "A gente ainda tá falando da caixa?"
  - iris "Ela prefere que sim."
- **"Duzentos e quatorze chefes seguidos é muito?"**
  - iris (happy) "Duzentos e quatorze dias sem faltar. Eu abriria uma pasta só para essa pessoa."
  - mc "Deve pôr despertador."
  - iris (neutral) "É alguém pontual. Eu não mexeria com alguém pontual."
- **"Posso ficar com um chaveiro?"**
  - iris (panic) "Da caixa de cinco? Então ela passa a ter quatro."
  - narrator "Ela já está com o formulário na mão. Não vi de onde saiu. Deve ficar no inventário dela."
  - mc "Tem que assinar?"
  - iris (neutral) "Aqui. E aqui, em nome do dragão."

## Cena 3 · Esquentou

- narrator "A Íris gosta tanto de campo vazio que resolve procurar mais. Abre a fila de chamados do prédio."
- iris (explaining) "Chamados sem informação. Posso arquivar hoje mesmo."
- narrator "Lâmpada da escada: preenchido. Torneira do primeiro andar: preenchido. Ela desce a tela. Para."
- tela `Chamado: Tá quente aqui.\nMotivo: esquentou.\nTemperatura em que esquentou:`
- iris (neutral) "'Esquentou.' Quanto?"
- mc "O visor sempre diz dezesseis."
- iris "O visor diz quanto está. O formulário pergunta quanto ficou. Em branco."
- narrator "Ela pega o carimbo. Ela trouxe o carimbo."
- tela `ARQUIVADO: falta de temperatura.`
- narrator "A porta do depósito abre. É a Yara, com uma lâmpada na mão que ninguém pediu."
- yara (neutral) "Quem arquivou meu chamado?"
- iris (neutral) "Eu. Bom dia. Faltava a temperatura."
- yara (explaining) "O chamado é válido. Houve variação perceptível em ambiente controlado. Foi aberto no mesmo dia, com motivo."
- iris "O motivo é 'esquentou'."
- yara "Sensação térmica é um dado."
- iris (happy) "Então preencha."
- narrator "Quarenta segundos de defesa. Eu contei. Foi o maior discurso da carreira dela."

*Se `ch00_farewell` for `CH00_FAREWELL_YARA` ou `ch00_first_impression` for `CH00_IMPRESSION_BOLD`:*

- narrator "Eu sei que dia foi. Sei quase o minuto. Eu estava na frente dela. Examino um dragão de pelúcia com enorme interesse."

*Em todos os casos:*

- narrator "As duas olham pra mim. Testemunha."

### RESPONDER

1. **"Eu também senti calor."**
   - yara (blush) "...Está vendo."
   - iris (neutral) "Duas pessoas com calor. A dezesseis graus. No mesmo dia?"
   - narrator "A lâmpada range na mão da Yara."
2. **"Eram dezesseis."**
   - yara (shock) "De que lado você está?"
   - mc "Do lado do termômetro."
   - iris (happy) "É um lado confortável."
3. **"Assobiar."** *(ação, não vira mensagem)*
   - narrator "Assobio a música do menu do jogo. A Yara reconhece. Erra a postura por meio segundo."
   - iris (neutral) "Ele está assobiando em branco."
- iris (neutral) "Só me falta um campo. Esquentou quando?"
- narrator "A Yara abre a boca. Olha pra mim. Olha pra lâmpada."
- yara (blush) "Tenho uma reunião."
- narrator "Ela sai. A lâmpada vai junto. No corredor, os passos dela não têm a menor ideia de onde fica a reunião."

## Cena 4 · Segundo a própria

- narrator "A porta nem fechou. A Lia entra por ela de lado, segurando um chaveiro com a ponta de dois dedos."
- lia (panic) "Achei quem tava fazendo isso comigo! Ele! É ele que dá azar no gacha!"
- narrator "É um Dragão Estelar de borracha. Um olho está um pouco mais baixo que o outro."
- iris (neutral) "Há quantos anos ele dá azar?"
- lia (neutral) "Hã?"
- iris "É para a ficha."
- lia (grin) "Minha média de sorte é ótima se você não contar os dias que eu joguei!"
- narrator "Ela estende o chaveiro na minha direção. Bem devagar."
- lia (neutral) "Segura ele pra mim um segundinho?"

### RESPONDER

1. **"Segurar."** *(ação, não vira mensagem)*
   - narrator "Pego. O celular vibra na mesma hora: 'Sua energia acabou.'"
   - lia (panic) "Viu?!"
   - mc "Ela acaba todo dia, Lia."
   - lia (neutral) "E todo dia eu tava com ele. Aqui do lado. ...Desculpa."
2. **"Só com recibo."**
   - iris (happy) "Duas vias. O azar vai com o cedente ou com o objeto?"
   - lia (panic) "Que cedente?!"
   - narrator "A Lia descobre que transferir azar dá trabalho. Guarda o chaveiro no bolso."
3. **"Se é azar, divide comigo."**
   - lia (blush) "Metade? Ninguém nunca quis metade."
   - narrator "Ela tenta partir o Dragão Estelar no meio. Ele não colabora com o clima."
   - lia (grin) "Então reveza! Terça e quinta é seu! Hoje é terça!"
- mc "Tá. Agora é sério. Eu quero saber quantas dessas contas da escada ninguém preencheu."
- iris (explaining) "Há duas maneiras de contar. Uma conta as pastas. A outra conta as pastas que têm algo escrito."
- mc "E dá diferente?"
- lia (excited) "Dá! É tipo convidado e quem levou refrigerante!"
- narrator "A Íris considera a frase. Anota."

**→ Guia Mangá: `aggregate`**

**→ Desafio B · `COUNT` e o vazio** *(`COUNT(*)` conta pastas; `COUNT(level)` conta pastas preenchidas; a média já vem pronta)*

- narrator "Os dois números ficam lado a lado. Um é bem maior. A diferença é gente que nunca teve nível. Se é que é gente."
- narrator "Ponho o saldo na conta. Milhares de contas. Todas ganharam o bônus, passaram as gemas adiante e zeraram."
- mc "Milhares."
- lia (neutral) "De quantas?"
- mc "Duzentas mil. É o que diz o telão."
- lia (grin) "Ah, então é arranhão! A gente passa uma cera e nem aparece!"
- narrator "A Yara voltou. Diz que é por causa da escada. Não tem escada no depósito."
- yara (neutral) "Duzentas mil contando o quê?"
- mc "Como assim?"
- narrator "Ela não responde. Tira um papelzinho do bolso da jaqueta e escreve três palavras."
- tela `refazer o total`
- narrator "Dobra. Guarda. A Íris acompanha o papel com os olhos até ele sumir no bolso."
- iris (neutral) "Gostaria que eu arquivasse?"
- yara "É só um lembrete. Eu vejo ainda esta semana."

### PERGUNTAR · Lia (saída: "Sair antes que ele olhe")

- **"Média com vazio dá certo?"** (abre `zero_there`)
  - lia (explaining) "O `AVG` pula o vazio! Ele só divide pelos dias que têm coisa anotada!"
  - mc "Então a sua média de SSR por dia tá certa."
  - lia (neutral) "Tá certa pros dias que eu anotei. Nos outros eu tava... sem caneta."
- **"E se eu puser zero onde tá vazio?"** (`zero_there`, só depois de aberta)
  - lia (explaining) "Aí o zero entra na conta e puxa tudo pra baixo!"
  - lia (neutral) "E a culpa cai num dia que ninguém viu. Coitado do dia."
- **"Você acredita em azar?"**
  - lia (grin) "Eu? Imagina! Sou uma pessoa da lógica!"
  - narrator "Ela pôs o chaveiro dentro de um copo, com um pires em cima."
  - mc "E o pires?"
  - lia (neutral) "Ele olha."
- **"Quantos anos de azar você declarou?"**
  - lia (neutral) "Três. Ela escreveu 'três' e, do lado, 'segundo a própria'."
  - mc "E qual foi o pior?"
  - lia (panic) "Quatro espadas iguais no mesmo dia! Eu jogo de arqueira!"
- **"Milhares é muito, perto de duzentos mil?"**
  - lia (grin) "É farelo! Duzentos mil é o pão!"
  - mc "Quem contou o pão?"
  - lia (neutral) "...O padeiro? Olha, chaveiro!"

- narrator "Meio-dia e pouco. Estou no elevador quando o celular vibra. Ninguém tinha perguntado nada."

**NekoSlack:** `yara`

- yara (chat) "O chamado era tecnicamente válido."

### RESPONDER

1. **"Reabro?"**
   - yara (chat) "Não."
   - narrator "Digitando."
   - yara (chat) "Mas era válido."
2. **"Qual era a temperatura?"**
   - narrator "Ela manda uma foto do visor. Desfocada."
   - narrator "Meia hora depois, volta perguntando de outra planilha."
3. **"Qual era o motivo, mesmo?"**
   - yara (chat) "Esquentou."
   - mc (chat) "Quando?"
   - narrator "Fica como lida. É a segunda vez hoje que essa pergunta termina assim."

## Tempo livre

## Gancho

**Cenário:** `pixelneko_data_room`

- narrator "Dez pras três. Na página dois do caderno, escrevo 'Fato 2'. Milhares de contas mandaram tudo embora."
- mc "Se saiu de milhares de bolsos, entrou em algum."
- yara (neutral) "Presente tem dois lados."
- narrator "Alguma coisa pousa na minha mesa. É um rolo de barbante vermelho, do tamanho de um melão."
- iris (neutral) "Está emprestado. Eu medi."
- mc "Pra que serve?"
- narrator "Ela põe do lado do barbante uma pilha de cartões com retratinho de conta. E um aviso: 'Trazer meias.'"
- narrator "Meias?"

### Tempo livre · Depósito de brindes, com a Íris

**Cenário:** `pixelneko_gift_storage`

- narrator "A Íris ficou. Está sentada num banquinho, com a terceira caixa no colo."
- iris (neutral) "Numa das minhas escolas, a professora fazia chamada. Meu nome não estava na lista."
- mc "Ela te pulou?"
- iris "Ela não sabia que havia o que pular. Eu levantei a mão. Ela disse 'pois não?'."
- narrator "Ela diz isso do jeito que lê inventário."
- iris "Aprendi a chegar com um papel. Papel ninguém acha que é engano."
- mc "'Ninguém preencheu.'"
- iris (sad) "Acontece com gente também."
- narrator "Pego uma etiqueta. Escrevo 'presente'. Estendo sem saber direito pra quem é. Ela decide: cola no lado de dentro do cardigã."
- narrator "Não comento. Ela devolve a caixa pra prateleira e confere se dá pra ver da porta."

### Tempo livre · Copa, com a Lia

**Cenário:** `pixelneko_break_room_day`

- narrator "A Lia espalhou oito chaveiros do Dragão Estelar na bancada. Todos iguais. Ela está suando."
- lia (neutral) "Eu troquei ele por um novo. Pra ver se passava o azar."
- mc "E passou?"
- lia (panic) "Eu misturei! Agora eu não sei qual é!"
- narrator "Examinamos um por um. Todos têm um olho um pouco mais baixo que o outro."
- mc "Lia. Acho que é o modelo."
- lia (neutral) "...Então todo mundo que comprou..."
- narrator "Ficamos olhando os oito. Os oito ficam olhando a gente."
- lia (grin) "Amuleto! Se todo mundo tem, não é azar! É comunidade!"
- narrator "Ela guarda sete. O oitavo, põe de volta no copo, com o pires em cima. Por comunidade."
