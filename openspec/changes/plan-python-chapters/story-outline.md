# Roteiro resumido do jogo inteiro (rascunho 1)

**Situação:** histórico. O roteiro vigente está em `openspec/specs/story-script/` (49 episódios mais os finais). Aprovado em 2026-12-27: a causa dos bots, a entrada pelo Ctrl+V, a semana de teste e os 5 finais. O resto é proposta, inclusive títulos, os nomes **Íris** (DBA) e **Maya** (Analytics), 1 capítulo por semana (7 semanas) e 50 episódios.
**Nível:** o que acontece e o que muda. Falas e escolhas detalhadas vêm antes de produzir cada capítulo.

## A história em um parágrafo
Um fã que não sabe programar entra na PixelNeko querendo impressionar a Tech Lead. Procurando por que os jogadores estão sumindo, ele descobre que muitos deles nunca existiram: são contas falsas, criadas por uma rede que revende gemas. A porta por onde entram é um código colado pela Lia e aprovado pela Yara. Para salvar o jogo que ama, ele precisa deixar de ser torcedor e virar alguém em quem os outros confiam.

## Fios que atravessam o jogo
| Fio | Começa | Volta | Termina |
| :-- | :--- | :--- | :--- |
| "Dez giros grátis" | Cap. 0: a ideia ridícula dele | Cap. 6: um erro dá giros a todo mundo de verdade | Final: ele é quem diz não |
| O print grampeado | Cap. 0: a Yara fica com ele e nega | Cap. 4: aparece de relance na gaveta dela | Final da Yara |
| O fone mudo | Cap. 0: não toca nada | Cap. 4: ele descobre por quê | Final da Yara: toca alguma coisa |
| O Ctrl+V | Cap. 0: "Que Ctrl+V?" | Cap. 2: o comentário `# depois eu arrumo` | Cap. 5: o mesmo comentário na porta dos bots |
| "Quem promete me dá medo" | Cap. 0 | Cap. 6: ela promete algo pela primeira vez | Cap. 7: ele não promete, ele faz |
| A cafeteira proibida | Cap. 0 | Muda a cada capítulo | Final: ele ganha acesso |
| A linha vermelha | Cap. 0: parou de cair | Fecha cada capítulo no telão do lobby | Cap. 7: sobe |

## Arcos
- **Protagonista:** de fã a responsável. Medo: ser só um turista ali. No Cap. 3 um erro dele machuca um jogador de verdade; no 7, o time espera a decisão dele.
- **Yara:** de quem controla tudo sozinha a quem deixa alguém segurar junto.
- **Lia:** de quem esconde o medo atrás da piada a quem assina o próprio código.
- **Íris (DBA):** guarda tudo, nunca apaga nada. Mudou tanto de cidade que teme ser esquecida. Aprende a deixar ir.
- **Maya (Analytics):** calma, lê todo mundo e nunca diz o que ela mesma quer; usa os dados para não ter que escolher. Aprende a escolher sem ter certeza.

---

## Cap. 1 · Café, Gambiarras e Seu Primeiro Script Python (Semana 1, 9 eps.)
**Quer:** passar no teste e ganhar o contrato na sexta. **Emoção:** vergonha → orgulho.

| Ep. | O que acontece |
| :-- | :--- |
| 1.1 | 8h45, café duplo, primeiro `print`. A Yara chega às nove em ponto, já tendo visto tudo pela câmera do lobby |
| 1.2 | A mensagem dele sai para os jogadores com nomes tortos. Primeiro erro vermelho; a Lia ensina que erro é o computador pedindo ajuda |
| 1.3 | Reunião: as gemas somam "30050". O CEO comemora. Alguém precisa contar para ele |
| 1.4 | A regra de jogador ativo classifica o próprio protagonista como "abandonou o jogo" |
| 1.5 | No Top 3 aparece um amigo da guilda dele. Primeira vez que um dado tem rosto |
| 1.6 | A soma finalmente está certa, e não bate com o telão do lobby |
| 1.7 | Montando as fichas, ele acha jogadores quase iguais |
| 1.8 | A primeira função dele. No dia seguinte, descobre que a Yara já está usando, sem comentar |
| 1.9 | **Sexta, 17h:** com os dados limpos, o jogo tem bem menos gente. Ele estraga a boa notícia da empresa e acha que perdeu a vaga. A Yara entrega o contrato: "Você trouxe o número certo. Ninguém queria." |

**Gancho:** se eles não são jogadores, quem são?

## Cap. 2 · Fita Isolante (Semana 2, 9 eps.)
**Quer:** provar que o contrato não foi sorte. **Emoção:** confiança → susto → parceria com a Lia.

| Ep. | O que acontece |
| :-- | :--- |
| 2.1 | A Yara mostra a função dele ao vivo. Ela cai na terceira linha |
| 2.2 | Para montar o ranking do evento, nada fica em ordem. Primeira disputa: o jeito da Yara ou o jeito da Lia? |
| 2.3 | Uma tal de Íris, de outro andar, corrige o pedido dele por mensagem. Com numeração |
| 2.4 | Contando por país, um país minúsculo tem jogadores demais |
| 2.5 | Datas: todas as contas estranhas nasceram de madrugada |
| 2.6 | Duas fontes discordam. A Íris defende a dela como se fosse um filho |
| 2.7 | Para arrumar, é preciso abrir o script do Ctrl+V. A Lia ri demais. Lá dentro: `# depois eu arrumo` |
| 2.8 | Os dois reescrevem tudo de madrugada, com pizza quente desta vez. Conta normal e conta suspeita viram coisas diferentes no código |
| 2.9 | **Sexta, 17h:** a ideia é da Lia: comparar o segundo da criação. Centenas de contas nascem juntas, pegam o bônus e somem. A Yara: "Boa, Lia." A Lia não sabe o que fazer com as mãos |

**Gancho:** bots. E alguém está ganhando com isso.

## Cap. 3 · SELECT * FROM suspeitos (Semana 3, 8 eps.)
**Quer:** descobrir para onde vão as gemas. **Emoção:** euforia de detetive → culpa.

| Ep. | O que acontece |
| :-- | :--- |
| 3.1 | A Íris desce em pessoa. O `SELECT *` dele esquenta o servidor e ela desliga o monitor da tomada |
| 3.2 | Ela ensina a pedir só o que precisa. Etiqueta até a caneca dele |
| 3.3 | Campos vazios: o que não está escrito também é pista |
| 3.4 | Agrupando, as gemas correm todas para o mesmo lado |
| 3.5 | Ele cruza as tabelas e acha a lista de culpados. Está orgulhoso |
| 3.6 | A lista bloqueia as contas, inclusive a do amigo da guilda. O cruzamento tinha multiplicado linhas |
| 3.7 | Ele pede desculpas ao amigo como funcionário, não como fã. Ciúme cômico: três mentoras querem consertar o mesmo erro |
| 3.8 | **Sexta, 17h:** com a consulta certa, as gemas de milhares de contas param em doze. É um mercado de revenda |

**Gancho:** isso começou muito antes do botão da mochila.

## Cap. 4 · O Número Bonito (Semana 4, 5 eps.)
**Quer:** preparar o relatório dos investidores. **Emoção:** pressão → coragem. **Meio do jogo.**

| Ep. | O que acontece |
| :-- | :--- |
| 4.1 | A Maya chega para montar a apresentação. Em dez minutos, sabe quem gosta de quem no escritório |
| 4.2 | Separando os jogadores por semana de chegada, os novos não voltam nunca |
| 4.3 | **Virada:** sem os bots, o número prometido aos investidores está inflado há meses |
| 4.4 | O CEO pede para esperar passar o evento. A Yara fica quieta, e ele descobre por quê: na empresa antiga, ela sabia de uma falha e se calou. O fone é para não ouvir perguntarem |
| 4.5 | **Sexta, 17h:** a apresentação. **Escolha lembrada até o final:** ele conta a verdade, ou abre espaço para a Yara contar. Nos dois casos ela sai. Os investidores dão um prazo: a noite do evento |

**Gancho:** têm três semanas para fechar a porta. Que ninguém achou.

## Cap. 5 · Tente Novamente Mais Tarde (Semana 5, 5 eps.)
**Quer:** achar a porta. **Emoção:** caçada → tristeza. **Capítulo da Lia.**

| Ep. | O que acontece |
| :-- | :--- |
| 5.1 | O sistema de pagamento parceiro só responde "não". A Lia traduz os erros como fofoca |
| 5.2 | Os registros do parceiro mostram milhares de pedidos do mesmo bônus |
| 5.3 | Quem insiste demais é bloqueado, menos no serviço de boas-vindas da PixelNeko, que nunca diz não |
| 5.4 | **Virada:** ele abre o serviço e lê `# depois eu arrumo`. A Lia vê a tela dele. Ela sai para buscar café e não volta |
| 5.5 | **Sexta, 17h:** ele a encontra na copa, com a máquina desligada, sem piada nenhuma. Os dois fecham a porta juntos, e ela assina o código com o próprio nome |

**Gancho:** todo código passa por aprovação. Quem aprovou aquele?

## Cap. 6 · Rodar Duas Vezes (Semana 6, 6 eps.)
**Quer:** automatizar tudo antes do evento. **Emoção:** cansaço → desastre → união. **Capítulo da Yara.**

| Ep. | O que acontece |
| :-- | :--- |
| 6.1 | A Maya desenha a semana inteira numa parede. Ninguém pode ficar doente |
| 6.2 | As tarefas rodam sozinhas de madrugada. O time dorme pela primeira vez |
| 6.3 | **Desastre:** uma tarefa falha, roda de novo e paga em dobro. Todo mundo ganha dez giros grátis. A piada do primeiro dia aconteceu |
| 6.4 | O fórum ama. A economia sangra. Eles precisam tirar sem trair quem jogou limpo |
| 6.5 | **Fundo do poço:** a aprovação do Ctrl+V é da Yara. Ela escreve a carta assumindo tudo e promete que resolve sozinha. É a primeira promessa dela, e ele tem medo |
| 6.6 | **Sexta, 17h:** o relatório do incidente precisa de um responsável. Um por um, todos assinam. O sistema agora aguenta rodar duas vezes sem estragar nada. Eles também |

**Gancho:** a rede percebeu que a porta fechou. Vai tentar entrar à força, na noite do evento.

## Cap. 7 · A Noite do Mega Evento (Semana 7, 7 eps. + finais)
**Quer:** manter o jogo no ar até meia-noite. **Emoção:** medo → festa.

| Ep. | O que acontece |
| :-- | :--- |
| 7.1 | Os dados não cabem mais numa máquina só. A Yara ensina a dividir. Ela, que nunca dividiu nada |
| 7.2 | Ensaio geral: nada acontece até alguém pedir o resultado. Metáfora que as quatro entendem ao mesmo tempo |
| 7.3 | Uma máquina recebe quase todo o trabalho e as outras ficam paradas. A Lia aponta para a Yara. A Yara aponta para a Lia |
| 7.4 | Véspera. Ele escolhe com quem passar a última noite de trabalho |
| 7.5 | Últimos ajustes. O amigo da guilda organiza os jogadores para denunciar contas falsas |
| 7.6 | **Mega Evento, parte 1:** dez vezes mais gente, mais o ataque. A Yara passa o comando para ele |
| 7.7 | **Mega Evento, parte 2:** ele precisa barrar os bots sem barrar ninguém de verdade: é o erro do Cap. 3, agora certo. Meia-noite. No telão, a linha sobe |

**Desfecho:** revender gemas deixa de dar lucro e a rede some. Os investidores ficam, porque o número é menor e é verdadeiro. Ele é efetivado como Júnior.

## Finais
| Final | Cena |
| :-- | :--- |
| **Yara** | Terraço, amanhecendo. Ela divide o fone, e desta vez toca alguma coisa. O print do Abismo está na mesa dela, num porta-retrato |
| **Lia** | Ela mostra um código novo, sem nada colado, e pede que ele revise. No comentário, onde ficava `# depois eu arrumo`, tem um convite |
| **Íris** | Ela apaga a primeira coisa da vida: a etiqueta "provisório" do crachá dele |
| **Maya** | Ela tem um gráfico com todos os motivos para dizer sim. Fecha o notebook e diz sem ele |
| **Equipe** | Festa na copa. Ele ganha acesso à cafeteira e quebra a cafeteira. Um calouro novo olha o telão e sugere dez giros grátis |

O último quadro é igual em todos: alguém novo no lobby, assustado, e ele atravessando a recepção com dois cafés.

## Romance por capítulo
| Cap. | Yara | Lia | Íris | Maya |
| :-- | :--- | :--- | :--- | :--- |
| 1 | Usa a função dele em segredo | Conta metade da história do Ctrl+V | | |
| 2 | Elogia a Lia, não ele, e repara que ele reparou | Madrugada reescrevendo o script | Só mensagens | |
| 3 | Ciúme disfarçado de revisão de código | Ciúme sem disfarce nenhum | Etiqueta a caneca dele | |
| 4 | Conta o passado | Segura a mão dele na apresentação e finge que foi sem querer | Guarda o rascunho dele | Lê os sentimentos dele em voz alta |
| 5 | Cobre a ausência da Lia sem dizer | A copa, sem piada | Procura quem aprovou, para proteger alguém | Erra uma leitura pela primeira vez |
| 6 | Deixa que ele a ajude | Defende a Yara | Apaga um backup por ele. Quase | Pede ajuda |
| 7 | Passa o comando | Assina embaixo | Fica até o fim | Escolhe sem dados |

## Pontos para o criador ajustar
1. **Tom do Cap. 5:** a Lia triste por um capítulo, com a graça voltando no fim. Mais leve?
2. **Escolha do Cap. 4:** quem conta a verdade. É a única que o final inteiro lembra.
3. **Nomes e conflitos** da Íris e da Maya.
4. **Último quadro:** ele recebendo o próximo calouro.
