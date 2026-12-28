# Especificação: Rotina Viva de Escritório (NekoSlack, Calendário e Tempo Livre)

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
- **`Mensagens Diretas (DMs)`:** convites para almoço/estudo, dicas extras e gatilhos de *Bond Events* com as personagens.

#### Scenario: Pedido real de negócio chegando pelo NekoSlack
- **GIVEN** que inicia um novo episódio a partir do Arco 1
- **WHEN** aparece uma notificação de nova mensagem no `#geral` ou `#dados-alertas`
- **THEN** o jogador DEVE ler a conversa (com banter natural entre o time) para extrair o requisito real do problema antes de abrir o Notebook do Estagiário

---

### Requirement: Menu de Tempo Livre

Durante as janelas de tempo livre (*Almoço*, *Pausa do Café* ou *Pós-Expediente*), o jogador DEVE escolher entre **2 cartões**, um por lugar do episódio (aprovado em 2026-12-28). O mapa clicável só volta à conversa depois do Cap. 1. Lugares mais usados:
- **Copa do Café:** ponto clássico da Lia e conversas descontraídas;
- **Sala de Servidores / Ilha de Arquitetura:** onde Yara costuma ficar revisando pipelines e gráficos;
- **Arquivo do 3º andar:** espaço da Íris (Cap. 3 em diante);
- **Mesa de Analytics, na sala de dados:** espaço da Maya (Cap. 4 em diante);
- **Terraço / Varanda da Startup:** palco de *Bond Events* emocionais ao entardecer.

Cada cartão DEVE mostrar o nome do lugar, o mini-retrato de quem está lá e uma `★` quando houver um **Bond Event** disponível.

**A `★` é um convite (aprovado em 2026-12-28):** a cena do cartão acontece normalmente e termina com o convite. O Bond Event vem no fim do episódio, no máximo 1 por episódio. Convite não aceito continua na fila; o que sobrar aparece na semana seguinte ao Mega Evento, antes da escolha do final.

#### Scenario: Escolha de personagem no intervalo
- **GIVEN** que o jogador tem 1 ação de Tempo Livre no almoço e tanto Yara (Sala de Servidores) quanto Lia (Copa do Café) estão disponíveis
- **WHEN** o jogador clica no cartão da Sala de Servidores
- **THEN** o jogo DEVE disparar a cena *slice-of-life* com a Yara e avançar o relógio do dia
- **AND** se o cartão tinha `★`, a cena DEVE terminar com o convite, e o Bond Event DEVE vir no fim do episódio
