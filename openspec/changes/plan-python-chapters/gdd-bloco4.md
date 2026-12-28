# GDD · Bloco 4: sistemas e telas

**Situação:** FECHADO em 2026-12-28, com S1 a S13 aprovadas e sincronizadas nos specs. A pessoa do café é a Dalva; falta o criador ler a ficha e as cenas (tarefa G4c).

## 1. Rodada 1: escrever e testar código
| # | Decisão | Recomendação | Situação |
| :-- | :--- | :--- | :--- |
| S1 | O que o iniciante digita | Degraus: um pedaço (1.1 a 1.3), linhas inteiras (1.4 a 1.6), corpo curto da função (1.7 a 1.9). No Cap. 1 cada linha é um campo; o editor livre fica para o Cap. 2 | **Aprovada** em 2026-12-28 |
| S2 | Montar com blocos | Botão em todo desafio digitado, desde o começo, com o mesmo Rank | **Aprovada** em 2026-12-28 |
| S3 | Saída e tabelas | "Esperado" e "Saiu" lado a lado; espaço vira `·` na linha que falhou; tabela com rolagem, falhas no topo e contagem | **Aprovada** em 2026-12-28 |
| S4 | Abas do Notebook | Cada aba só existe quando serve: Editor e Dados no Cap. 1; Monitor a partir do Cap. 3; pedido no Cartão de Missão | **Aprovada** em 2026-12-28 |

### Detalhes
- **S1:** o recuo já vem pronto até 1.6; de 1.7 em diante, o jogador recua a linha por tecla ou botão. O campo do Ren'Py não aceita várias linhas direito (gap B2), e um campo por linha adia essa dúvida técnica.
- **S2:** os blocos montam o mesmo código, que passa pelo mesmo teste. Há peças erradas entre as certas, para montar não ser só clicar. Trocar de modo guarda o rascunho dos dois. Custo: escrever as peças de cada desafio digitado.
- **S3:** o `·` nunca aparece dentro do editor, só no resultado. Antes de usar, incluir na tabela de glifos e no teste de fonte.
- **S4:** muda o requisito das 4 abas em `in-game-tech-engines/spec.md`, que pedia todas desde o Arco 1.

## 2. Rodada 2: conversa e tempo livre
| # | Decisão | Recomendação | Situação |
| :-- | :--- | :--- | :--- |
| S5 | Roda de perguntas | Lista que volta depois de cada resposta; pergunta feita ganha `✓` e pode ser repetida; pergunta nova entra logo abaixo da que a abriu; a saída é sempre o último botão, com outra cor | **Aprovada** em 2026-12-28 |
| S6 | NekoSlack | Tela própria de chat durante a cena, com a resposta escolhida ali mesmo; reler conversas antigas fica para depois | **Aprovada** em 2026-12-28 |
| S7 | Histórico | Guardar também a escolha feita, a pergunta e as mensagens do chat | **Aprovada** em 2026-12-28 |
| S8 | Tempo livre | Menu com 2 cartões (lugar, quem está lá, `★` se houver Bond Event); mapa clicável só depois do Cap. 1 | **Aprovada** em 2026-12-28 |

### Detalhes
- **S5:** no máximo 6 botões na tela, contando a saída. As perguntas feitas ficam no save, para voltar e carregar não perderem a marca.
- **S6:** muda `office-life-hub/spec.md`, que pedia o chat acessível pelo HUD.
- **S7:** hoje o histórico mostra só quem falou e o quê (`screen history`); a opção escolhida não entra na lista.
- **S8:** resolve a divergência entre `office-life-hub` (mapa) e o delta `python-chapters` (menu simples). Todo episódio já é escrito com 2 lugares.

## 3. Rodada 3: saves e Bond Events
| # | Decisão | Recomendação | Situação |
| :-- | :--- | :--- | :--- |
| S9 | Passar de um capítulo para o outro | O mesmo save segue: o card final ganha "Continuar para o Capítulo N"; save parado no card do Cap. 0 também entra no Cap. 1 | **Aprovada** em 2026-12-28 |
| S10 | Saves automáticos | Um save no começo de cada episódio, em página própria, com os 10 últimos; a roda de perguntas não gera save automático | **Aprovada** em 2026-12-28 |
| S11 | "Onde eu parei" | Cartão de abertura em todo episódio (semana, dia, título); resumo de 3 linhas ao voltar depois de 3 dias ou mais, e sempre à mão no Caderno | **Aprovada** em 2026-12-28 |
| S12 | Fila de Bond Events | A `★` no cartão do tempo livre é um convite; a cena acontece no fim do episódio, no máximo 1 por episódio | **Aprovada** em 2026-12-28 |

### Detalhes
- **S9:** quem não tem save do Cap. 0 joga o Cap. 0 (cerca de 20 min). Começar direto no Cap. 1 fica de fora.
- **S10:** o Ren'Py salva a cada menu (`autosave_on_choice`) e guarda 10 saves; uma roda comum mostra o menu de 4 a 8 vezes, então duas rodas podem empurrar para fora tudo o que havia antes. O nome do save mostra episódio e nome do protagonista.
- **S11:** as 3 linhas são: o que aconteceu, o que ele quer agora e se há convite esperando. Custo: 2 linhas escritas por episódio; a terceira o jogo monta.
- **S12:** o convite é uma fala no fim da cena de tempo livre. Combina com o roteiro, em que os eventos do Cap. 1 são à noite ou no fim do expediente. Convite não aceito continua na fila; o que sobrar aparece na semana seguinte ao evento, antes da escolha do final. A ordem de 1 a 5 de cada mentora não muda.

## 4. S13: mapa da cidade (pedido do criador, 2026-12-28)
**Pedido:** um mapa por onde o protagonista anda, para ir a um café e conhecer outra pessoa, estudar em casa e ir para o trabalho. O menu de 2 cartões do S8 continua valendo dentro do escritório.

| # | Decisão | Recomendação | Situação |
| :-- | :--- | :--- | :--- |
| S13a | Como ele anda | O jogador clica no lugar, e o boneco faz o caminho sozinho | **Aprovada** em 2026-12-28 |
| S13b | Quando o mapa abre | De manhã, uma vez por dia da história; casa e café são opcionais, "Trabalho" segue a história | **Aprovada** em 2026-12-28 |
| S13c | Quem ele conhece no café | Pessoa nova que atende na padaria da esquina, joga Starlight e não entende de computador; amizade, sem romance nem pontos | **Aprovada** em 2026-12-28 |
| S13d | O que se faz em casa | Abre a área de Estudos e a "Revisão surpresa" | **Aprovada** em 2026-12-28 |

### Detalhes
- **S13a:** controlar com as setas pede sprite andando em várias direções, colisão e tela em tempo real; teria de ser feito e testado à parte.
- **S13b:** são 5 manhãs por capítulo, 35 no jogo. O dia só avança em "Trabalho", então dá para visitar os dois lugares sem perder nada. Todo o mapa funciona por teclado.
- **S13c:** ele explica o que aprendeu com palavras simples, o que revisa a matéria. A pessoa nunca revela pista obrigatória. Com romance, seria preciso refazer a conta de afinidade, os Bond Events e os finais, já fechados.
- **Arte nova:** mapa, boneco e retrato da pessoa. A padaria (`corner_bakery.png`) já está na lista do Cap. 2; passa para o Cap. 1 e vira Essencial. O quarto dele está na lista do Cap. 5 só de madrugada: falta a versão de dia.
- **Texto novo:** uma cena curta de café por dia: 5 no Cap. 1 e perto de 30 nos Caps. 2 a 7.
