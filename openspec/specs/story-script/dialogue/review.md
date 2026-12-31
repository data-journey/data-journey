# Revisão do diálogo: 1.1 completo e plano para os outros 48 episódios

**O que é:** análise de roteirista, leitura do 1.1 como 4 tipos de jogador e lista de conversas que faltam de 1.2 a 7.7.
**Atenção:** as 4 personas são uma simulação feita pelo roteirista, não um teste com pessoas. Falta medir com jogadores de verdade.

## Resumo

| Jogador | Caixas antes | Caixas depois | Veredito antes | Veredito depois |
| :-- | :-: | :-: | :-- | :-- |
| A. Iniciante tímido | 114 | 127 | pouco | suficiente |
| B. Fã de romance | 114 | 123 | pouco | suficiente, no limite de baixo |
| C. Apressado | 97 | 99 | suficiente | suficiente |
| D. Curioso, caça pistas | 135 | 160 | pouco no mistério | suficiente, no limite de cima |
| Menor caminho possível | 91 | 95 | | |
| Maior caminho possível | não medido | 165 | | |

| No 1.1 | Antes | Depois |
| :-- | :-: | :-: |
| Rodas PERGUNTAR no arquivo | 4 | 5 |
| Rodas que um jogador consegue ver (escolhe 1 lugar no tempo livre) | 3 | 4 |
| Perguntas escritas | 17 | 29 |
| Escolhas RESPONDER | 7 | 7 (uma virou roda, uma é nova) |

**Conclusão:** o 1.1 tinha diálogo suficiente para quem pula, e pouco para quem quer conversar. O problema maior não era o total de falas: era faltar a pergunta certa. Nos outros 48 episódios, quase todos têm só 2 escolhas planejadas e nenhuma roda. A parte 4 traz 2 rodas e 2 respostas extras para cada um.

---

## Como contei
- 1 caixa = 1 linha de narração, fala, tela ou mensagem que aparece para o jogador.
- Não contam: texto da opção do menu, títulos, Guia Mangá e desafios.
- O tempo livre conta **um lugar só**, porque a regra em `python-chapters` é 1 escolha por episódio. Antes, o arquivo não dizia isso; agora diz.
- As falas que dependem do Cap. 0 contam conforme o caminho.
- Conferência da versão nova: o arquivo tem 218 caixas ao todo (87 fora de opções e 131 dentro delas), e a soma das partes bate com esse número.

**Parte que todos leem (o tronco):** antes, 75 caixas. Depois, 76.

---

## Parte 1. Análise do 1.1 (versão antiga) e o que mudou

### O que já funcionava e ficou igual
- A abertura dos três metros, o iogurte, a nota do copo, a Capivara e o gancho do nome gritado.
- O "Demorou um segundo a mais", da Lia. É a melhor linha de subtexto do episódio.
- O teste de esconder o nome: Yara e Lia se reconhecem em quase todas as falas.

### Contradições
| Problema | Conserto |
| :-- | :-- |
| No corredor, a Yara diz "Li as três. A do chapéu tem argumento." No Cap. 0, **as três** são sobre o chapéu. A do beta seria outra. | "Essa e as três do chapéu. A segunda tem argumento." |
| Ninguém avisa que a semana é um teste. Só aparecia "Sexta a gente conversa", numa pergunta opcional. É o que está em jogo no capítulo. | Entrou no tronco: "Até sexta é teste. Sexta sai contrato." / "Ou?" / "Ou não sai." |
| A pista do serviço que "nunca disse não" só existia dentro de uma pergunta. | Foi para o tronco, na boca da Lia, antes do Enter. |
| A Lia se gaba de ter derrubado o site inteiro. Combina mal com 3.6, quando ela diz que ninguém viu o primeiro erro dela. | Trocada por "Você só descobre onde já tava rachado". |
| A regra dos dez minutos também era opcional, e 1.2 usa essa regra ("Pediu cedo"). | Entrou no tronco, em uma caixa. |

### Voz
- **Lia:** gritava uma palavra em maiúsculas em quase toda cena. Ficou 1 por cena, no máximo. Ganhou mais falas baixas, porque é nelas que o jogador vê quem ela é.
- **Yara:** respondia quase sempre no mesmo formato, frase curta com número. Ganhou respostas de outro tipo: silêncio, objeto e desvio ("Chama com vergonha").
- **Protagonista:** fazia pouca pergunta de quem não sabe nada. Agora pergunta o que é Python.

### Piadas fracas ou explicadas
- "Ela põe café dentro, **pra disfarçar**": cortei a explicação.
- "Acho que esperava uma piada": cortei. O copo parado no ar já diz isso.
- "Guardo a palavra. Ela não combina com o resto do rosto": trocada por um gesto da Lia com o pacote de bolacha.
- "Três contas de teste. Três mensagens.": cortei. As três telas vêm logo depois.

### Alguém fala sozinho demais?
- Depois do desafio A havia 5 caixas seguidas sem conversa. Agora são 4. A fala da Lia que vem em seguida perdeu a piada do flash, e a confissão dela chega mais rápido.
- A narração continua sendo cerca de um terço do tronco (28 de 75 antes, 27 de 76 agora). É o normal do Cap. 0. Não recomendo cortar mais.

### Respostas que soavam iguais
- Na primeira escolha, "parecer que sei" e "medo de quebrar" recebiam a mesma Lia eufórica. A do medo agora recebe a Lia calma.
- "Isso é bom?" e "Quanto você esperava?" eram duas perguntas disfarçadas de resposta, e escolher uma escondia a outra. Virou uma roda, e o silêncio continua como saída.
- As duas primeiras respostas do `#geral` tinham 1 caixa. Agora têm 2.

### Perguntas óbvias que faltavam
O que é Python. O que é `print`. A diferença entre variável e f-string. "E se eu esquecer tudo?". O que a Lia faz fora dali. Se a Yara dormiu. E a maior delas: **qual é a outra metade da queda**, a pergunta que fecha o Cap. 0.

### Ritmo
A cena 3 é a mais longa do tronco: cresceu de 24 para 28 caixas. A escolha nova parte o trecho ao meio. Se cansar no playtest, corte primeiro o trecho "Abriu chamado?" até "Tinha rima".

---

## Parte 2. As 4 personas

### A. Iniciante total, tímido
**Quer:** entender a matéria sem passar vergonha.
**Caminho antes:** café no Cap. 0 · despedida com a Lia · "Do zero" · pote, trocar o pote e aspas · Hello · "Errado como?" · "Viu a parte em que deu certo?" · errar, escrever cada nome e travar · "Confere comigo?" · "Isso é bom, né?" · "Feliz de estar aqui" · lobby: poder usar e por que chegou cedo.
**Conta antes:** tronco 75 + despedida 1 + respostas 3, 3, 1, 2, 2, 2, 1 + perguntas 9, 9 + lobby 6 = **114**.
**Caminho depois:** o mesmo, mais Python e `print`; na escolha nova, "E se até sexta eu ainda não souber nada?"; na frente do contador, "Isso é bom" e "Como ele conta sozinho?"; no lobby, também "E se amanhã eu esquecer tudo?".
**Conta depois:** 76 + 1 + respostas 3, 3, 2, 2, 2, 2, 2 + perguntas 12, 9, 4 + lobby 9 = **127**.

- **Sentiu falta:** de alguém dizer o que é Python antes de mandar digitar. De ouvir que esquecer é normal.
- **Cansou:** nas piadas em sequência na cena 3, enquanto esperava saber o que era para fazer.
- **Pergunta que não existia:** "O que é Python?", "`print` imprime em papel?", "E se eu tiver vergonha de chamar?".
- **Resposta que não existia:** "E se eu ainda não souber nada até sexta?".
- **Veredito:** antes, **pouco**. Depois, **suficiente**.

### B. Fã de romance
**Quer:** conversar e flertar com as duas.
**Caminho antes:** café · despedida com a Yara · "Do zero" · "Como é trabalhar com a Yara?" e "E isso é bom?" · Dragão · "Tira uma comigo?" · "Viu a parte em que deu certo?" · "E se eu travar?" · "Aperta comigo, Lia" · olhar o contador · ex-VISITOR · corredor com as 3 perguntas.
**Conta antes:** 75 + despedida 3 + respostas 3, 3, 2, 2, 3, 1, 3 + dragão 1 + perguntas 5, 3 + corredor 10 = **114**.
**Caminho depois:** o mesmo, com "E você? O que faz...?", "Cinco dias te vendo às nove? Fechado.", "E se eu tiver vergonha de chamar?", "Yara, você dormiu?" e, no corredor, "Fui bem?", a reclamação do beta e "Você sorriu".
**Conta depois:** 76 + 3 + respostas 3, 3, 3, 2, 3, 3, 3 + dragão 1 + perguntas 8, 3, 2 + corredor 10 = **123**.

- **Sentiu falta:** de poder falar algo com segundas intenções, mesmo bobo. Só a foto permitia.
- **Cansou:** pouco. Pulou as perguntas da matéria.
- **Pergunta que não existia:** o que a Lia faz fora do trabalho; se a Yara dormiu; o sorriso da Yara.
- **Resposta que não existia:** um flerte com a Yara e uma promessa à Lia ("Amanhã eu chego cedo por você").
- **Ainda fica faltando:** ver as duas no tempo livre. A regra só deixa um lugar, e isso é bom para rejogar.
- **Veredito:** antes, **pouco**. Depois, **suficiente**, só 3 caixas acima da meta.

### C. Apressado
**Quer:** chegar ao desafio. Pula todas as perguntas.
**Caminho antes:** despedida com as duas · "Parecer que eu sei" · help · mandar para a mãe · "Desde quando?" · apertar de uma vez · "Isso é bom, né?" · "Consertei hoje cedo" · lobby, e sai.
**Conta antes:** 75 + 1 + respostas 3, 4, 3, 3, 3, 2, 1 + lobby 2 = **97**.
**Caminho depois:** o mesmo, com "O copo tirou quatro" na escolha nova e saída direta da roda do contador.
**Conta depois:** 76 + 1 + respostas 3, 4, 3, 3, 2, 3, 2 + lobby 2 = **99**.

- **Sentiu falta:** antes, saía sem saber que a semana era um teste. Isso é um erro de história, não de quantidade.
- **Cansou:** entre a chegada da Yara e o desafio B.
- **Pergunta que quis fazer:** nenhuma.
- **Resposta que não existia:** "Tá, o que eu faço?". Não criei: a frase da Yara antes do desafio já resolve.
- **Veredito:** **suficiente** nas duas versões. Agora também entende o que está em jogo.

### D. Curioso que caça pistas
**Quer:** tudo, principalmente o mistério.
**Caminho antes:** foi curioso com o Ctrl+V · despedida com as duas · "Medo de quebrar" · todas as perguntas à Lia · Dragão · "Errado como?" · "Então você viu a Lia ajudando" · todas as perguntas à Yara · "Confere comigo?" · "Quanto você esperava?" · ex-VISITOR · corredor inteiro.
**Conta antes:** 75 + 1 + respostas 3, 3, 1, 4, 2, 2, 3 + dragão 1 + perguntas 17, 13 + corredor 10 = **135**.
**Caminho depois:** o mesmo, com "E se eu ainda não souber nada?" e a roda do contador inteira.
**Conta depois:** 76 + 1 + respostas 3, 3, 2, 4, 2, 2, 3 + dragão 1 + perguntas 23, 14, 10 + corredor 16 = **160**.

- **Sentiu falta:** de perguntar da outra metade da queda. Terminou o Cap. 0 com essa dúvida e ninguém tocava nela.
- **Cansou:** no fim da roda da Lia, que é a mais longa (23 caixas). Está no limite.
- **Pergunta que não existia:** "Dá pra saber quem são?", "A outra metade da queda. O que é?".
- **Resposta que não existia:** ficar com a pergunta e também com o silêncio diante do contador. Agora dá para fazer os dois.
- **Pistas que ganhou:** "Todo mundo gasta" (as contas falsas não gastam, em 2.9), "Quem, ainda não" e o papel com o número.
- **Veredito:** antes, **pouco** no mistério. Depois, **suficiente**. Mais do que isso seria demais.

---

## Parte 3. As mudanças principais no 1.1
1. A semana de teste entrou no tronco, com uma escolha nova ("Cinco dias").
2. A escolha do contador virou roda: agora dá para perguntar tudo e ainda ficar em silêncio.
3. Entraram as perguntas de iniciante: Python, `print`, vergonha de chamar, esquecer tudo, variável e f-string.
4. Entraram conversas pessoais: raid com a Lia, sono e sorriso da Yara, "Amanhã eu chego cedo por você".
5. Pista do serviço e regra dos dez minutos saíram do opcional. A contradição do chapéu foi corrigida.

---

## Parte 4. Os outros 48 episódios

**Como ler.** (M) é pergunta sobre a matéria, (P) sobre a pessoa, (H) sobre a história. As perguntas são ideias curtas; a resposta é escrita no diálogo completo. "RESPONDER extra" soma às escolhas que o capítulo já tem. Com 2 planejadas e 2 extras o episódio chega a 4; a quinta sai da resposta do NekoSlack, quando ela tiver 3 opções com retorno próprio.

**Risco alto de pouca fala ou pouca escolha:**

| Ep. | Por quê | O que fazer |
| :-- | :-- | :-- |
| 2.3 | Tudo por mensagem com a Íris | A Lia comenta em voz alta cada resposta |
| 2.6 | Briga por texto e recibo, com pouca gente na sala | Pôr a Yara de árbitra e abrir roda por mensagem com a Íris |
| 3.6 | Cena de culpa, sem piada nem roda | Escolhas de silêncio e de gesto |
| 4.4 | Monólogo da Yara; quem pergunta estraga a cena | Uma roda antes, com o Bento, e outra depois |
| 5.3 | Só vozes e janelas | Cada janela aceita uma pergunta, em sussurro |
| 5.4 | Ele fica sozinho e a Lia some | Escolhas durante a contagem e a busca |
| 6.2 | A noite é toda em quadros mudos | Concentrar a conversa na cafeteira e na calçada |
| 6.5 | Confissão e porta trancada | Uma roda com a Yara antes de a porta fechar, outra no corredor |
| 7.6 | Ação sem pausa | Decisões rápidas em vez de perguntas |
| 7.7 | Clímax com onze minutos de espera | Escolhas curtas; a espera fica quase muda |

**Risco médio:** 1.6 (ele passa um bom tempo só), 1.9 (muita virada e pouca conversa), 3.5 (narração de detetive), 3.7 (o Zeca só escreve), 4.5 (a reunião engole a sala), 5.5 (o chão da copa pede silêncio), 6.3 (corrida contra o relógio), 7.4 (véspera curta). Os demais têm risco baixo.

### Capítulo 1

**1.2 · Bem-vindo, espaço espaço LUNA** (risco baixo)
- *PERGUNTAR à Lia, na bancada:* "O computador não vê que é o mesmo nome?" (M) · "Qual foi o seu nome mais torto?" (P) · "Por que quase ninguém passou do tutorial?" (H; ela chama de segunda-feira animada)
- *PERGUNTAR à Yara, quando ela passa:* "O número da linha é sempre o culpado?" (M) · "Você guarda erro impresso por quê?" (P) · "Você já fechou o notebook na cara de um erro?" (P)
- *RESPONDER extra:* o voto dele no concurso do nome mais torto · o que ele diz ao notebook depois de abrir de novo ("Desculpa" / "Fala mais baixo" / nada)

**1.3 · Trinta mil e cinquenta aplausos** (risco baixo)
- *PERGUNTAR à Lia, aos cochichos, embaixo da mesa:* "Por que ele grudou em vez de somar?" (M) · "Dá pra ver pela tela se é texto ou número?" (M) · "Você já errou na frente do Bento?" (P)
- *PERGUNTAR à Yara, depois da reunião:* "`==` e `=` são coisas diferentes?" (M) · "Você sabia antes de eu falar?" (P) · "Quanto custa um número errado?" (H)
- *RESPONDER extra:* como ele recebe as palmas ("Obrigado" / olha o papel / bate palma junto) · o que diz quando a Lia guarda os zeros

**1.4 · Sentimos sua falta** (risco baixo)
- *PERGUNTAR à Yara, na mesa dela:* "Quando eu uso `elif` e não outro `if`?" (M) · "Quem decidiu que dois dias é perdido?" (H) · "Você joga?" (P; ela nega a conta)
- *PERGUNTAR à Lia, na cadeira de rodinhas:* "`and` e `or`: qual é o mais chato?" (M) · "Você já desistiu de um jogo?" (P) · "Entrar e não jogar é comum?" (H; ela só ri da academia)
- *RESPONDER extra:* o que ele faz com a caneca fora do limite · a frase que escreve no lugar de "Sentimos sua falta"

**1.5 · O terceiro lugar pega ônibus** (risco baixo)
- *PERGUNTAR à Lia, segurando a escada:* "Se começa no zero, qual é o número do último?" (M) · "Por que a fatia para antes?" (M) · "Você já esteve num Top 3?" (P)
- *PERGUNTAR à Yara, depois que ela baixa a tampa:* "Posso abrir histórico quando tem motivo?" (M) · "O que o seu histórico ia contar?" (P) · "Eu fiz mal?" (P)
- *RESPONDER extra:* o que ele escreve e apaga para o Zeca · o que responde à Dora sobre "menos retângulo"

**1.6 · Mil e duzentos, menos alguém** (risco médio: abre com ele sozinho. Trazer a pessoa chamada mais cedo)
- *PERGUNTAR a quem ele chamou primeiro:* "Por que o total voltava pro zero?" (M) · "O que você tava fazendo aqui às sete?" (P) · "O telão já errou antes?" (H)
- *PERGUNTAR às duas, enquanto a impressora esquenta:* "Contar por outro caminho prova o quê?" (M) · "Yara, quantas vezes você conferiu?" (P) · "Quem são as 232?" (H; ninguém sabe)
- *RESPONDER extra:* o que ele diz ao gato do logo antes da quarta conta · a reação ao "Ainda não" sobre postar no `#geral`

**1.7 · O vento mistura as pessoas** (risco baixo)
- *PERGUNTAR à Lia, com os pregadores:* "Por que chave e não posição?" (M) · "Dá pra pôr lista dentro da ficha?" (M) · "O que tem na sua gaveta de cabos?" (P)
- *PERGUNTAR à Lia, no chão, depois da rajada:* "Como eu acho uma ficha sem ler todas?" (M) · "Você tem irmãos?" (P) · "Dez iguais ainda é coincidência?" (H; ela muda de assunto, sem falar em contas falsas)
- *RESPONDER extra:* qual ficha ele salva primeiro na rajada · o nome que dá à família StarLuna

**1.8 · A primeira coisa com o nome dele** (risco baixo)
- *PERGUNTAR à Lia, na copa:* "`return` e `print` não dão no mesmo?" (M) · "O que vai dentro dos parênteses?" (M) · "Por que o garfo parou?" (P; ela fala do macarrão)
- *PERGUNTAR à Yara, enchendo a garrafa:* "Por que `total` sumiu?" (M) · "Você lê código dos outros por gosto?" (P) · "Pra onde vai isso que eu mandei?" (H)
- *RESPONDER extra:* o que ele diz à máquina que engoliu a nota · como reage a uma correção de um espaço só

**1.9 · Ninguém queria** (risco médio: pôr as rodas antes das 17h e depois da assinatura)
- *PERGUNTAR à Lia e à Yara, antes do teste:* "Por que escolher a resposta antes de rodar?" (M) · "Lia, dez mil é muito?" (H) · "Yara, você já sabia?" (P; "Desconfiar não é saber")
- *PERGUNTAR à Yara, no elevador:* "Um teste prova que está certo?" (M) · "Por que imprimiu às 8h12?" (P) · "Quem são os outros dez mil?" (H; ela não sabe)
- *RESPONDER extra:* o que ele faz quando chega o "ok" sem emoji · onde pendura a vela

### Capítulo 2
Aqui a Íris existe só por mensagem. Até 2.9, ninguém fala em bots.

**2.1 · Terceira linha** (risco baixo)
- *PERGUNTAR à Yara, depois da reunião:* "Por que não testar com todos os dados?" (M) · "`try` não é esconder o erro?" (M) · "Você ficou brava?" (P)
- *PERGUNTAR à Lia, limpando o café que não derramou:* "`None` e texto vazio são iguais?" (M) · "Você ia derramar mesmo?" (P) · "611 é muito?" (H)
- *RESPONDER extra:* o que ele responde quando o Bento pede o vermelho no pôster · a primeira coisa que assina com a caneta nova

**2.2 · O empate** (risco baixo)
- *PERGUNTAR às duas ao mesmo tempo:* "O que é `lambda`, em uma frase?" (M; vêm duas frases) · "Quem ensinou vocês?" (P) · "Vocês sempre discordam?" (P)
- *PERGUNTAR à Yara, com o post-it no monitor:* "Ordenar muda a lista de verdade?" (M) · "Você já teve que decidir contra um amigo?" (P) · "E se dois empatarem até na chegada?" (M)
- *RESPONDER extra:* o que ele escreve depois de "q orgulho. te odeio" · qual bandeira desenha primeiro para a Dora

**2.3 · Primeiro. Segundo.** (risco alto: a Lia precisa falar em cena durante a troca de mensagens)
- *PERGUNTAR à Íris, por mensagem:* "Por que o `set` joga fora os repetidos?" (M) · "Você numera tudo?" (P) · "O que é uma pessoa a menos, pra você?" (H)
- *PERGUNTAR à Lia, lendo por cima do ombro:* "*Comprehension* é só um `for` espremido?" (M) · "Você tem medo dela?" (P) · "Alguém já foi ao andar dela?" (H)
- *RESPONDER extra:* o que ele faz com o ponto de interrogação corrigido · o que cola na porta que diz "Porta."

**2.4 · Todo mundo mora na ilha** (risco baixo)
- *PERGUNTAR à Lia, com os grãos:* "Como conto sem saber os países antes?" (M) · "De onde você é?" (P) · "Cabe tanta gente lá?" (H)
- *PERGUNTAR à Yara, agachada:* "Por que cruzar por id e não por nome?" (M) · "Você anota tudo em papel?" (P) · "Alguém mentiu o país?" (H; "Alguém escreveu.")
- *RESPONDER extra:* o que ele faz com o mapa no fim · como responde ao "Aguarde" da Íris

**2.5 · Onze fusos** (risco baixo)
- *PERGUNTAR à Yara, com a caneca no teclado:* "O que o `import` traz junto?" (M) · "Por que a data vem como texto?" (M) · "Você já consertou o lado errado de uma cópia?" (P; ela muda de assunto e não cita a empresa antiga)
- *PERGUNTAR à Lia, no terraço:* "O que acontece se eu mudar o arquivo importado?" (M) · "Por que você fala de biscoito quando fica nervosa?" (P) · "Quem joga às três da manhã?" (H)
- *RESPONDER extra:* que nome ele dá à teoria morta · mostrar ou esconder a mão escrita

**2.6 · Recibo** (risco alto: muita briga por texto; pôr a Yara na sala)
- *PERGUNTAR à Íris, por mensagem:* "Por que a vírgula quebrou tudo?" (M) · "O senhor?" (P; ela explica por que não usa "você") · "Quem não voltou deixa rastro?" (H)
- *PERGUNTAR à Yara, que faz de árbitra:* "CSV ou JSON: qual é o certo?" (M) · "Você já brigou com a Íris?" (P) · "As duas podem estar certas?" (H)
- *RESPONDER extra:* o que ele põe no elevador junto com o recibo · com quem comenta o Rei, o Breve primeiro

**2.7 · `# depois eu arrumo`** (risco baixo)
- *PERGUNTAR à Lia, antes de ela abrir a tampa:* "Pra que uma classe, se eu tenho quatro listas?" (M) · "Quer que eu olhe sozinho?" (P) · "Quem usa esse script hoje?" (H)
- *PERGUNTAR à Yara, depois da leitura:* "Método é função com dono?" (M) · "Você achou ruim?" (P; "Achei cansado.") · "E esse `limit`?" (H; "Sobra. Apaga." Não insistir na pista)
- *RESPONDER extra:* aceitar o passeio, o lanche ou o simulado · o que ele diz quando a Yara pergunta "quanto tempo?"

**2.8 · Pizza quente** (risco baixo)
- *PERGUNTAR à Lia, durante os acenos:* "O que a ficha filha herda?" (M) · "Pra que chamar o `super()`?" (M) · "Você sempre fica até tarde?" (P)
- *PERGUNTAR à Lia, na janela:* "Suspeita tem que provar o quê?" (M) · "O que você queria ser antes daqui?" (P) · "Quem é Y.?" (H)
- *RESPONDER extra:* a coreografia do aceno · com o que ele cobre a Lia quando ela dorme

**2.9 · Boa, Lia** (risco baixo; as rodas ficam antes da pista e depois do "Boa, Lia")
- *PERGUNTAR à Yara, diante da tela vermelha:* "Por que fazer o programa parar de propósito?" (M) · "Você já publicou um número errado?" (P; responde metade) · "A gente avisa a Dora?" (H)
- *PERGUNTAR à Lia, na copa, depois:* "Como você pensou em olhar o segundo?" (M) · "Quer que eu repita as duas palavras?" (P) · "O que um bot ganha com isso?" (H; ainda não sabem, só em 3.8)
- *RESPONDER extra:* o que ele faz quando a Lia pede desculpas · onde guarda a tampa

### Capítulo 3
A revenda em 12 contas só pode ser dita em 3.8.

**3.1 · Primeiro: boa tarde** (risco baixo)
- *PERGUNTAR à Íris, religando o monitor:* "Por que não posso pedir tudo?" (M) · "`LIMIT` escolhe quais dez?" (M) · "O que tem nas caixas?" (P; "Mudança.")
- *PERGUNTAR à Lia e à Yara, durante a disputa do disco:* "Olhar também custa quanto?" (M) · "Vocês duas se dão bem?" (P) · "Pra quem elas deram as gemas?" (H)
- *RESPONDER extra:* o que ele escreve na capa do caderno · como ajuda com o carrinho

**3.2 · A caneca existe** (risco baixo)
- *PERGUNTAR à Íris, no guichê:* "O que o `%` faz no `LIKE`?" (M) · "Você sempre atende com senha?" (P) · "A ordem vem sozinha?" (M)
- *PERGUNTAR à Yara, com a xícara:* "Por que ordenar mostrou a escada?" (M) · "Os quatorze comentários são bons?" (P) · "Máquina dá presente?" (H)
- *RESPONDER extra:* o que pede quando o carimbo sai VAGO de novo · como segura a xícara

**3.3 · Vazio não é zero** (risco baixo)
- *PERGUNTAR à Íris, entre as caixas:* "Por que `= NULL` não funciona?" (M) · "Já te deixaram em branco?" (P; ela fala da caixa) · "De quem é a conta dos 214 chefes?" (H; "De alguém pontual.")
- *PERGUNTAR à Lia, com o chaveiro:* "Média com vazio dá certo?" (M) · "Você acredita em azar?" (P) · "Milhares é muito perto de 200 mil?" (H)
- *RESPONDER extra:* o que ele faz com a teoria no lixo · quem defende na briga do chamado

**3.4 · Todo barbante tem duas pontas** (risco baixo)
- *PERGUNTAR à Íris, nos montinhos:* "Por que não uso `WHERE` no lugar de `HAVING`?" (M) · "Por que junta por quem recebeu?" (M) · "Você tem pena de registro?" (P)
- *PERGUNTAR à Yara, sentada no chão:* "Quanto custa guardar tudo?" (M) · "Você já jogou algo fora e se arrependeu?" (P) · "Pra onde os 27 mandam?" (H; ninguém sabe)
- *RESPONDER extra:* como ajuda a Lia a se soltar · o que responde à Dora sobre a sala das 16h

**3.5 · O detetive assina embaixo** (risco médio: narração longa; pôr a Íris para interromper o seriado)
- *PERGUNTAR à Íris, antes da reunião do disco:* "O que some no `INNER JOIN`?" (M) · "Por que quer ver antes?" (M) · "Você já mandou uma lista errada?" (P)
- *PERGUNTAR à Lia, na trilha sonora:* "`LEFT` é porque fica à esquerda?" (M) · "Quer ser minha parceira de caso?" (P) · "Vinte e sete parece pouco?" (H)
- *RESPONDER extra:* a frase de detetive para o seriado · mexer ou não no fone. Nenhuma pode parecer capaz de evitar o erro

**3.6 · Quarenta mil e quinhentas** (risco alto; **sem roda**)
- *Entra no lugar 1:* três escolhas de gesto: sentar na cadeira ou ficar em pé; virar a tela para as três ou esconder; ler o nome do Zeca em voz alta ou apontar.
- *Entra no lugar 2:* a Íris pergunta e ele responde. "Quantas linhas entraram?" "Quantas saíram?" "O que você não olhou?" A matéria aparece na resposta dele.
- *RESPONDER extra:* o que faz ao rolar as 31 reclamações (ler em voz baixa / anotar os nomes / só rolar) · ficar na sala ou ir à calçada, com 3 caixas de silêncio cada

**3.7 · O quarto da fila** (risco médio: o Zeca só escreve; deixar as três comentarem)
- *PERGUNTAR à Íris, com as cadeiras:* "Como conto as horas entre duas datas?" (M) · "O que é uma consulta dentro da outra?" (M) · "Você guarda desculpa dos outros?" (P)
- *PERGUNTAR ao Zeca, por mensagem, depois da resposta dele:* "Que horas você joga agora?" (P) · "Cada um perdeu o quê?" (M: a conta das 31, com ele de exemplo) · "A guilda sabe que fui eu?" (H)
- *RESPONDER extra:* o que responde à mãe sobre "essas moças" · o que diz ao desconhecido do "ok"

**3.8 · Doze barracas** (risco baixo)
- *PERGUNTAR à Íris, com a caneta:* "Como a tabela sabe que a linha é repetida?" (M) · "E se duas pessoas erram juntas?" (M) · "Por que você guardou a caixa?" (P)
- *PERGUNTAR à Yara, no chão da sala:* "Por que não bloquear as doze hoje?" (H) · "Como você conferiu?" (M) · "Você conferiu porque desconfia de mim?" (P)
- *RESPONDER extra:* o nome que ele dá a uma das barracas · o que faz às 18h em ponto

### Capítulo 4
O total inflado só é descoberto em 4.3. O passado da Yara só é contado em 4.4.

**4.1 · A moça da cadeira** (risco baixo)
- *PERGUNTAR à Maya, carregando a cadeira:* "Dá pra consultar um arquivo sem banco?" (M) · "Por que o guarda-chuva?" (P) · "O que você lê em alguém?" (P)
- *PERGUNTAR à Íris, abraçada ao servidor:* "Coluna é mais rápida por quê?" (M) · "Você confia em arquivo solto?" (M) · "Vocês já se conheciam?" (P)
- *RESPONDER extra:* onde ele sugere pôr a cadeira · como conta à Maya o que aconteceu até ali

**4.2 · As canecas que não voltam** (risco baixo)
- *PERGUNTAR à Maya, no balcão:* "Por que dar nome a cada etapa?" (M) · "Qual destas é a sua caneca?" (P; ela não escolheu) · "Por que as novas ficam vazias?" (H)
- *PERGUNTAR à Íris, sentada:* "`ROW_NUMBER` recomeça quando?" (M) · "Você gostou dela?" (P) · "O que é a segunda visita?" (H)
- *RESPONDER extra:* o veredito no caso das três canecas da Lia · o que diz à Maya depois da gaveta (nada / "Você viu?" / "Tá chovendo ainda"). A Yara não ouve

**4.3 · Cinquenta e dois mil** (risco baixo)
- *PERGUNTAR à Íris e à Yara, antes do total:* "O que o `LAG` põe do lado?" (M) · "Yara, desde quando você ia refazer isso?" (P) · "Por que os degraus são tão iguais?" (H)
- *PERGUNTAR à Maya, à noite:* "Soma acumulada esconde o quê?" (M) · "O que você sentiu quando escreveu a nota?" (P) · "O Bento sabe?" (H; ainda não)
- *RESPONDER extra:* o que diz à cafeteira ao apertar · quem ele acha que deve contar ao Bento

**4.4 · Você sabia?** (risco alto: a confissão da Yara não aceita roda no meio)
- *PERGUNTAR ao Bento, na chamada, antes do silêncio:* "Quantas pessoas trabalham aqui?" (P) · "O que os investidores já viram?" (H) · "Se eu mostrar só quem volta, muda?" (M)
- *PERGUNTAR à Maya ou à Íris, à noite, depois do corredor:* "`QUALIFY` é o `HAVING` das janelas?" (M) · "Quem volta em 30 dias volta sempre?" (M) · "Por que você deixou os cafés?" (P; Maya)
- *RESPONDER extra:* o que faz com o corpo no corredor (sentar longe / perto / ficar de costas para a grade) · o que responde quando ela chega dez centímetros para o lado, com o silêncio valendo

**4.5 · Alguém vai perguntar** (risco médio: a reunião engole a sala; as rodas ficam antes e depois)
- *PERGUNTAR à Íris, com a barra em 9%:* "Como eu leio um plano?" (M) · "Por que ele visita a cidade inteira?" (M) · "Você tem medo de quê hoje?" (P)
- *PERGUNTAR à Maya, com a tela apagada:* "Por que o número menor convence mais?" (M) · "Você percebeu que sentou?" (P) · "Que porta é essa que eles querem fechada?" (H; ninguém sabe)
- *RESPONDER extra:* qual nó de gravata fica · o que diz ao Bento depois que ele assume o pedido

### Capítulo 5
A Lia desconfia desde 5.2 e cala. Íris e Maya só sabem em 5.5.

**5.1 · A Vizinha do 404** (risco baixo)
- *PERGUNTAR à Dona Nanci (Lia):* "O que é 200?" (M) · "E se eu perguntar errado?" (M) · "A senhora gosta de mim?" (P)
- *PERGUNTAR à Yara, com a pipoca:* "Pra que servem os parâmetros?" (M) · "Você também conversa com servidor?" (P) · "Eles pararam depois da reunião?" (H)
- *RESPONDER extra:* o presente que leva à portaria · o que faz com o papel impresso do chapéu

**5.2 · Caixa Dentro de Caixa** (risco baixo)
- *PERGUNTAR à Íris, no chão:* "Como eu sei em que caixa estou?" (M) · "Por que a chave vence?" (M) · "Você treinou essa torre?" (P)
- *PERGUNTAR à Yara, enquanto ele lê a mão dela:* "401 é porta fechada ou sem crachá?" (M) · "Você escreve sempre na mão?" (P) · "Quem mais tem essa chave?" (H)
- *RESPONDER extra:* o que faz com os nove minutos que sobram · como age com a última caixa. Nada de perguntar à Lia sobre o serviço além do que o capítulo já tem

**5.3 · Só Mais Uma Vez** (risco alto: só vozes; cada janela aceita uma pergunta sussurrada)
- *PERGUNTAR à Yara, sob o cobertor:* "Quando a culpa não é minha?" (M) · "Você dorme de luz acesa?" (P) · "O `while` sabe quando parar?" (M)
- *PERGUNTAR nas janelas, durante a espera:* Íris: "Por que o uniforme?" (P) · Maya: "Como você sabia a hora?" (M: ela leu o padrão das madrugadas) · Lia: "Tá aí?" (H; o microfone acende e apaga)
- *RESPONDER extra:* o que faz quando o vizinho bate · o que digita para a Lia e envia, ou não

**5.4 · 30 Segundos** (risco alto; **sem roda** a partir da contagem)
- *Entra no lugar 1:* antes, com a Yara, uma conversa curta em que **ela** pergunta sobre páginas e ele responde: "Uma basta?", "Quantas faltam?", "Como você sabe que acabou?". A paginação vem daí.
- *Entra no lugar 2:* na contagem, três momentos de silêncio com escolha de olhar: a tela, a caneca ou a Lia. Nenhum muda o resultado.
- *RESPONDER extra:* o que faz com a caneca dela (tampar / lavar / não tocar) · o que responde à Dora quando a Yara cobre a ausência

**5.5 · Quem É Que Tá Aí?** (risco médio: a copa fica sem perguntas; as rodas vêm quando ela pede o teclado)
- *PERGUNTAR à Lia, escrevendo juntos:* "Como a porta sabe que já pagou?" (M) · "O que acontece com o novato de verdade?" (M) · "Quer que eu digite ou que eu fique?" (P)
- *PERGUNTAR à Íris e à Maya, enquanto a Yara lê:* "Por que devolver a mesma resposta?" (M) · "Vocês tão bravas com ela?" (P) · "Trinta e um minutos é normal?" (H; a Íris: "Primeiro. Não.", sem saber por quê)
- *RESPONDER extra:* o que diz na quarta tentativa de conserto · como leva a água à Yara. Ele vê o post-it e não pergunta

### Capítulo 6
A Yara esconde a aprovação até 6.5. A Íris descobre em 6.4 e avisa só a ela.

**6.1 · Ninguém Pode Ficar Doente** (risco baixo)
- *PERGUNTAR à Maya, diante do vidro:* "Quem vem antes, o relatório ou a contagem?" (M) · "O que é um ciclo?" (M) · "Cadê a sua folha?" (P)
- *PERGUNTAR à Yara, com o barbante na mão:* "Dá pra rodar duas tarefas juntas?" (M) · "Quando você tirou férias?" (P) · "Por que tudo passa por você?" (H)
- *RESPONDER extra:* a quarta seta que ele põe na própria folha · quem cuida da Yara se ela espirrar de novo

**6.2 · Boa Noite, Computador** (risco alto: a noite é muda; concentrar a fala antes)
- *PERGUNTAR à Maya e à Íris, marcando a hora:* "Por que 2h12 e não meia-noite?" (M) · "Qual dia essa execução cobre?" (M) · "Íris, você já saiu às seis?" (P)
- *PERGUNTAR às quatro, na calçada:* "Tentar de novo tem limite?" (M; a Lia responde "três") · "O que vocês fazem em casa?" (P) · "Alguém sente que esqueceu algo?" (H; ninguém liga os pontos)
- *RESPONDER extra:* o último adeus à cafeteira · o que ele escreve para a Yara, que está com o celular na gaveta

**6.3 · Dez Giros Grátis** (risco médio: corrida; rodas curtas, uma no lobby e outra depois das 8h10)
- *PERGUNTAR à Yara, embaixo do telão:* "Pagou duas vezes por quê?" (M) · "Você achou que fui eu?" (P) · "A linha tá certa?" (H)
- *PERGUNTAR à Lia e à Íris, depois do verde:* "Como rodar de novo sem mudar nada?" (M) · "Lia, o monitor gostou do abraço?" (P) · "A Feirinha também recebeu?" (H)
- *RESPONDER extra:* o que faz com os giros dele no ônibus · o que diz quando a Maya narra o relógio

**6.4 · O Presente Chegou Cedo** (risco baixo)
- *PERGUNTAR à Íris, em frente à prateleira:* "Pra que guardar a versão errada?" (M) · "O que muda da Bronze pra Silver?" (M) · "Você tá mais calada hoje?" (P; ela numera uma caixa e não conta)
- *PERGUNTAR à Yara, com o visor em 22:* "Como essa conta fecha?" (M) · "Tá quente aqui?" (P) · "Quem ganha se a gente tirar tudo?" (H)
- *RESPONDER extra:* a oração que ele escreve para o Santo Bug · o que faz ao ver o envelope pelo vidro

**6.5 · Eu Prometo** (risco alto: uma roda antes de as outras chegarem, outra no corredor)
- *PERGUNTAR à Yara, com os dois cafés:* "Quem tá em cada linha da carta?" (M: autor por etapa) · "Você dormiu?" (P) · "Por que um papel em branco?" (H)
- *PERGUNTAR à Lia, à Íris e à Maya, no corredor:* "O que o teste recusou?" (M) · "Lia, quer falar disso?" (P) · "Íris, por que só pra ela?" (H)
- *RESPONDER extra:* o que ele faz com a carta na mão · bater ou não na porta, com o silêncio valendo

**6.6 · Responsável(is)** (risco baixo; não perguntar do passado da Yara)
- *PERGUNTAR à Yara, no chão do corredor:* "Quando o alarme deve tocar?" (M) · "O que vai escrito no log?" (M) · "Cadê o fone?" (P; ela olha para a mesa)
- *PERGUNTAR às outras, com a pizza:* "Como a gente prova que não acontece de novo?" (M) · "Maya, foi difícil escolher a caneta?" (P) · "O Bento pode assinar?" (H)
- *RESPONDER extra:* quem ele põe no primeiro plantão · o que faz com o quinto pedaço de pizza

### Capítulo 7

**7.1 · Divide Comigo** (risco baixo)
- *PERGUNTAR à Yara, nas seis máquinas:* "Por que seis pequenas e não uma grande?" (M) · "Escolher coluna ajuda tanto?" (M) · "Você pôs seu nome em cinco?" (P)
- *PERGUNTAR à Íris, com as fichas:* "Como a gente sabe quem dorme?" (M) · "Você conhece alguma dessas pessoas?" (P) · "E se for veterano de verdade?" (H)
- *RESPONDER extra:* o que diz ao notebook apagado · como responde à pergunta da Maya sobre todas acordarem juntas

**7.2 · Ensaio Geral** (risco baixo)
- *PERGUNTAR à Maya, depois do 0,2 segundo:* "Então nada rodou?" (M) · "O que faz ele começar?" (M) · "Você guarda muita coisa sem perguntar?" (P)
- *PERGUNTAR à Yara, no mapa da parede:* "O que o `groupBy` junta aqui?" (M) · "Você já ensaiou uma festa?" (P) · "O que tem naquela barra?" (H; fica para 7.3)
- *RESPONDER extra:* o que faz com a cadeira que abraçou · como chama a barra gigante

**7.3 · Quem Está Carregando Isso?** (risco baixo)
- *PERGUNTAR à Lia, com o ventiladorzinho:* "Por que uma máquina ficou com quase tudo?" (M) · "Quebrar o grupo não estraga a conta?" (M) · "Por que você não contou das trinta?" (P)
- *PERGUNTAR à Yara, no chão, com os papéis:* "Como se escolhe a coluna que divide?" (M) · "Qual foi a mais difícil de soltar?" (P) · "Quem cuida da lista?" (H)
- *RESPONDER extra:* de quem ele tira uma tarefa escondido · o discurso para a funcionária do mês

**7.4 · Véspera** (risco médio: as 5 versões da véspera precisam ter tamanho parecido)
- *PERGUNTAR à Yara, com a cadeira na cabeça:* "Por que mover custa?" (M) · "O que faço antes de agrupar?" (M) · "Você sempre faz mudança na véspera?" (P)
- *PERGUNTAR a quem passa a véspera com ele:* "Uma linha por conta basta?" (M) · "Do que você tem medo amanhã?" (P) · "E se eu errar de novo?" (H). Na mesa grande, quem responde é a Íris e a Maya
- *RESPONDER extra:* o que faz com `nunca_mais.sql` · o que responde ao salgadinho do Zeca

**7.5 · Fotos** (risco baixo)
- *PERGUNTAR à Yara, depois do cache:* "Quando a cópia pequena ajuda?" (M) · "A lista guardada se atualiza?" (M; ela repete que foto não pisca, sem entregar o erro) · "Você tá calma?" (P)
- *PERGUNTAR ao Zeca, por mensagem:* "Como você organiza 63 pessoas?" (P) · "Como sabe que uma conta é falsa?" (M: o sinal que ele usa) · "A gente se ouve um dia?" (P)
- *RESPONDER extra:* o que diz às 17h01 · a desculpa para a asa que sumiu

**7.6 · Dez Vezes Mais Gente** (risco alto; **sem roda**)
- *Entra no lugar 1:* decisões rápidas para a Yara: o que cair primeiro (ranking, figurinhas ou neve). Uma caixa de resposta para cada.
- *Entra no lugar 2:* a Yara pergunta e ele responde lendo o plano: "De onde vem esse número?", "De que horas?", "Quem tirou a foto?". É a matéria do `explain`.
- *RESPONDER extra:* o que ele clica no Dragão da sala de espera · a primeira ordem que dá, em voz alta, depois que a Yara corre

**7.7 · Meia-Noite** (risco alto; **sem roda**)
- *Entra no lugar 1:* às 23h19, a escolha de quem lê a lista com ele: Íris (uma linha por vez), Lia (nomes em voz baixa) ou Maya (o que está faltando). Cada uma lembra um pedaço da regra. As três levam ao Zeca.
- *Entra no lugar 2:* nos onze minutos, três escolhas de gesto, sem fala: olhar a tela, o corredor ou as mãos. O silêncio é a resposta.
- *RESPONDER extra:* o que diz às 23h38, quando acha o símbolo ("É os dois" / "Troca um" / aponta) · o que escreve para o Zeca às 0h03 depois de apagar duas vezes

---

## Erros e pontas soltas em outros arquivos (não editei)
1. **`ch01.md`, Bond Event Yara 1:** libera "depois do 1.8, quinta à noite", mas o 1.8 termina na sexta às 8h50. A cena passa antes do fim do episódio que a libera. **Resolvido em 2026-12-30:** convida a partir do 1.9.
2. **`ch01.md`, Bond Event Lia 1 (depois do 1.4):** ela conta a história do Ctrl+V. Em 1.7, 1.8 e 2.7 ele ainda age como quem não sabe. Faltam falas alternativas, ou a cena deve liberar depois de 2.7. **Resolvido em 2026-12-28:** na cena ela não fala em colar; só diz que "rodou".
3. **`ch01.md`, 1.1:** duas falas-chave não batem com o diálogo completo: "Ela chutou" (aqui, "Ela só leu o que eu escrevi") e "Nove em ponto. Digita." (aqui, "Nove e seis, digita"). O tempo livre do corredor ainda fala da regra dos dez minutos, que foi para o tronco. A semana de teste não está nas cenas do 1.1.
4. **`ch01.md`, 1.2:** há muitos prints de jogadores e um concurso, mas o relatório fala em "três respostas humanas". Convém dizer três respostas *pelo jogo* e o resto pelo fórum.
5. **`ch02.md` 2.1 e `ch03.md` 3.2:** ele chega "com crachá de estagiário" e, na semana seguinte, a etiqueta diz "provisório". A Íris explica pelo cadastro, mas falta dizer se o crachá físico mudou.
6. **(Resolvido em 2026-12-27) `narrative-and-characters/spec.md`:** ainda dizia 6 semanas, "nome a definir" para a DBA e a Analytics, e estreia da Analytics no Arco 5. A bíblia diz Íris e Maya, nos Caps. 3 e 4. `game-concept` fala em 15 a 18 episódios; a bíblia, em 49.
7. **`spec.md`, regra de diálogo:** não diz se a resposta no NekoSlack conta entre as 5 a 7 escolhas nem quantos lugares do tempo livre entram na conta. Eu contei as duas coisas: sim, e um lugar só.

## Perguntas para o criador
1. **O limite de cima pode ser 165?** O caminho mais longo do 1.1 chega a 165 caixas, 5 acima da meta. *Recomendo aceitar:* só chega lá quem faz tudo.
2. **O flerte pode começar no 1.1?** Entraram dois, bem leves ("Cinco dias te vendo às nove? Fechado." e "Amanhã eu chego cedo por você."). *Recomendo sim:* sem pontos e sempre com desvio cômico.
3. **A opção de flerte aparece em toda conversa?** *Recomendo 1 por episódio*, para não virar botão.
4. **Tempo livre com um lugar só?** *Recomendo manter:* dá motivo para jogar de novo e segura o tamanho.

## O que não foi verificado
- Nenhuma pessoa jogou. Tempo de leitura, cansaço e graça das piadas precisam de playtest.
- O 1.1 não foi rodado no Ren'Py. O tamanho das caixas foi conferido pelo texto (nenhuma fala passa de 170 letras), não na tela.
- As perguntas de 1.2 a 7.7 são ideias curtas. As respostas ainda não existem.
- Os capítulos foram lidos enquanto outro agente os editava. Algum item da lista de erros pode já ter sido corrigido.
