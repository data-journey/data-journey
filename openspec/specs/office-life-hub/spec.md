# Especificação: Rotina Viva de Escritório (NekoSlack, Calendário, Tempo Livre e Mapa da Cidade)

## Propósito

Garantir que **Data Journey** (a partir do **Arco 1 / Capítulo 1**) seja um jogo rico e imersivo de *slice-of-life* com autonomia real — e não apenas uma sequência linear de slides e quizzes curtos — através de rotina semanal, chat interno (**NekoSlack**) e escolha de companhia nos intervalos.

> **Escopo por Marco:** O Capítulo 0 (Prólogo de Open House) permanece linear e enxuto (~20 min) para acolher iniciantes. O Hub de Escritório, Calendário e NekoSlack entram oficialmente a partir do **Arco 1 (1º Dia de Estágio)**. **Exceção aprovada em 2026-12-27:** no Prólogo, o NekoSlack aparece só como DM de leitura no Cartão de Missão, numa sessão de visitante já aberta no notebook emprestado pela Yara. A conta própria chega no Arco 1.

---

## Requisitos

### Requirement: Calendário Semanal e Contagem Regressiva do Mega Evento

A partir do Arco 1, a campanha principal DEVE transcorrer ao longo de **7 Semanas de Estágio (Segunda a Sexta)** em contagem regressiva para o **Mega Evento de Aniversário de 1 Ano de *Starlight Chronicles***:
- **Segunda a Quinta:** ciclos jogáveis com abertura no NekoSlack, investigação/desafio técnico e escolha de tempo livre no escritório;
- **Sexta-Feira às 17h:** **"Incidente de Sexta-Feira às 17h"** — mini-boss cômico/tenso da semana que combina os conceitos aprendidos e avança o mistério principal da startup.

#### Scenario: Transição de período do dia no escritório
- **GIVEN** que o jogador concluiu a tarefa técnica da manhã na terça-feira da Semana 1
- **WHEN** o período muda para `Intervalo / Almoço` ou `Pós-Expediente`
- **THEN** o jogo DEVE abrir o **menu de Tempo Livre**, com os 2 lugares do episódio e quem está em cada um

---

### Requirement: Chat Interno da Startup ("NekoSlack")

O jogo DEVE incluir um chat corporativo fictício (**NekoSlack**) em tela própria, aberta pela cena, em que o jogador lê e escolhe a resposta ali mesmo (aprovado em 2026-12-28). Reler conversas antigas fora do histórico fica para depois do Cap. 1. Canais:
- **`#geral`:** anúncios do CEO/PM, contagem regressiva do Mega Evento e pedidos de negócio muitas vezes vagos ou engraçados que originam os desafios;
- **`#dados-alertas`:** alertas automáticos de queda de servidor, anomalias de gemas, falhas de API e pipelines quebrados;
- **`#random-memes`:** humor *slice-of-life*, memes da Lia sobre café/gacha e reações secas da Yara;
- **`#manutencao`:** chamados do prédio e da sala de servidores;
- **`Mensagens Diretas (DMs)`:** convites para almoço/estudo, dicas extras e gatilhos de *Bond Events* com as personagens.

A janela ocupa a direita da tela, e a cena continua com a mentora à esquerda. Resposta que é ação ("Virar o celular") não vira mensagem. Reações (o gatinho da Lia, o ponto da Yara) ficam na narração. Uso no capítulo: `docs/capitulos.md`.

#### Scenario: Pedido real de negócio chegando pelo NekoSlack
- **GIVEN** que inicia um novo episódio a partir do Arco 1
- **WHEN** aparece uma notificação de nova mensagem no `#geral` ou `#dados-alertas`
- **THEN** o jogador DEVE ler a conversa (com banter natural entre o time) para extrair o requisito real do problema antes de abrir o Notebook do Estagiário

---

### Requirement: Menu de Tempo Livre

Durante as janelas de tempo livre (*Almoço*, *Pausa do Café* ou *Pós-Expediente*), o jogador DEVE escolher entre **2 cartões**, um por lugar do episódio (aprovado em 2026-12-28). O mapa da cidade, abaixo, cuida do que fica fora do escritório. Lugares mais usados:
- **Copa do Café:** ponto clássico da Lia e conversas descontraídas;
- **Sala de Servidores / Ilha de Arquitetura:** onde Yara costuma ficar revisando pipelines e gráficos;
- **Arquivo do 3º andar:** espaço da Íris (Cap. 3 em diante);
- **Mesa de Analytics, na sala de dados:** espaço da Maya (Cap. 4 em diante);
- **Terraço / Varanda da Startup:** palco de *Bond Events* emocionais ao entardecer.

Cada cartão DEVE mostrar o nome do lugar, o mini-retrato de quem está lá e uma `★` quando houver um **Bond Event** disponível.

**A `★` é um convite (aprovado em 2026-12-28):** a cena do cartão acontece normalmente e termina com o convite. O Bond Event vem no fim do episódio, no máximo 1 por episódio. Convite não aceito, ou aceito e não tocado, continua na fila; o convite de cada evento só aparece a partir do episódio marcado em `BOND_INVITE_EPISODES` (`game/engines/story/free_time.py`); o que sobrar aparece na semana seguinte ao Mega Evento, antes da escolha do final.

#### Scenario: Escolha de personagem no intervalo
- **GIVEN** que o jogador tem 1 ação de Tempo Livre no almoço e tanto Yara (Sala de Servidores) quanto Lia (Copa do Café) estão disponíveis
- **WHEN** o jogador clica no cartão da Sala de Servidores
- **THEN** o jogo DEVE disparar a cena *slice-of-life* com a Yara e avançar o relógio do dia
- **AND** se o cartão tinha `★`, a cena DEVE terminar com o convite, e o Bond Event DEVE vir no fim do episódio

---

### Requirement: Mapa da Cidade
Pedido do criador, aprovado em 2026-12-28, com o custo de arte e texto. Do Cap. 1 em diante, o jogo DEVE abrir de manhã, uma vez por dia da história, um mapa com 3 lugares:
- **Casa:** abre a área de Estudos e a "Revisão surpresa". Até elas existirem, abre os Desafios de treino.
- **Café (padaria da esquina):** 1 cena curta por dia com a **Dalva**, dona do balcão.
- **Trabalho:** segue a história. É o único lugar que faz o dia avançar.

Regras:
- O mapa é 8-bit, visto de cima, e o boneco anda na rua e dentro da casa, da padaria e do estúdio (aprovado em 2026-12-31). O jogador anda com setas ou WASD, ou clica no lugar e o boneco faz o caminho sozinho. Porta abre ao pisar; mesa e balcão, com Enter, Espaço ou clique. Enter e Espaço DEVEM usar o que está perto do boneco, nunca um atalho com foco.
- Os 3 lugares DEVEM ter atalho de 1 clique, para quem não quer andar. Com "Reduzir Movimento", o clique leva o boneco direto ao destino e ninguém se mexe sozinho. Tudo DEVE funcionar por teclado.
- Toda porta, mesa e balcão DEVE ser alcançável de qualquer ponto de chegada (`tests/test_city_map.py`).
- Casa e café são opcionais, e dá para visitar os dois no mesmo dia. Nenhum dos dois paga afinidade.
- A Dalva joga Starlight e não entende de computador. O protagonista explica a ela o que aprendeu, com palavras simples. É amizade, sem romance. Não é o padeiro citado no 1.7.
- Pista obrigatória nunca fica só no café.
- Se a noite anterior virou trabalho (ex.: 2.8 para 2.9), o mapa não abre naquela manhã.
- Se um episódio atravessa a noite, o mapa abre no meio dele (ex.: sexta da Semana 1, entre as cenas 3 e 4 do 1.8).
- Ficha da Dalva: `story-script/dalva.md`. Cenas do Cap. 1: `story-script/dialogue/ch01-cafe.md`.

#### Scenario: Manhã com as duas visitas
- **GIVEN** que o mapa abriu na terça da Semana 1
- **WHEN** o jogador vai ao café, depois a casa, e então ao trabalho
- **THEN** as duas visitas DEVEM acontecer e o episódio 1.3 DEVE começar em seguida

#### Scenario: Jogador que vai direto ao trabalho
- **GIVEN** que o mapa abriu
- **WHEN** o jogador escolhe Trabalho sem visitar nada
- **THEN** ele DEVE entender a história e ter a mesma afinidade de quem visitou tudo
