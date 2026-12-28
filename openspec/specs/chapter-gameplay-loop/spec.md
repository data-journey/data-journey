# Especificação: Loop de Gameplay e Level Design por Capítulo

## Propósito

Definir a estrutura padrão de cada episódio/capítulo de **Data Journey**, garantindo equilíbrio entre humor corporativo, didática visual estilo *Guia Mangá*, prática real in-game e progressão de romance/afinidade — evitando que o jogo vire um "curso em slides".

---

## Requisitos

> **Limite de painéis:** 3 a 5 telas valem por explicação (1 conceito), não pelo capítulo. O Cap. 0 repete as batidas 2 e 3 três vezes: 4 painéis e 1 desafio por conceito, 12 painéis no total, dentro de ~20 min. O playtest do Gate 3B diz se esse tamanho fica.

### Requirement: Loop Padrão em 4 Batidas por Capítulo

Cada capítulo do jogo DEVE seguir um ciclo estruturado em 4 etapas claras para manter ritmo narrativo e retenção de aprendizado:

1. **Perrengue Cômico (Gancho Narrativo):** Um problema real e engraçado acontece no escritório (ex.: planilhas corrompidas, API fora do ar, relatório travado antes de uma reunião com a diretoria).
2. **Mentoria Estilo Guia Mangá (Explicação Visual):** A mentora especialista explica o conceito em 3 a 5 telas visuais usando analogias cotidianas, quadrinhos/diagramas e humor.
3. **Desafio Prático In-Game (Mão na Massa):** O jogo abre a interface do "notebook do estagiário" para o jogador resolver o problema escrevendo código, query ou montando um fluxo real.
4. **Recompensa & Afinidade (Fechamento):** A resolução gera consequência cômica na história, afinidade com a(s) personagem(ns) da cena (o desafio em si só paga no Cap. 0) e progressão de carreira.

#### Scenario: Execução completa de um capítulo
- **GIVEN** que o jogador inicia qualquer capítulo da trilha principal
- **WHEN** avança pelas cenas do capítulo
- **THEN** o fluxo DEVE apresentar o problema narrativo antes da teoria
- **AND** a teoria DEVE ser curta e visual antes de abrir o desafio prático in-game
- **AND** a conclusão do desafio DEVE retornar à cena de Visual Novel com reação contextual das personagens

---

### Requirement: Feedback Cômico e Dicas Progressivas

Nenhum jogador iniciante PODE ficar permanentemente travado em um desafio técnico. O sistema DEVE oferecer feedback diagnóstico amigável e dicas em níveis crescentes, integrados à personalidade das mentoras.

#### Scenario: Erro do jogador durante um desafio prático
- **GIVEN** que o jogador submete uma resposta incorreta (ex.: erro de sintaxe Python, query sem filtro ou DAG com ciclo)
- **WHEN** o motor de validação avalia a submissão
- **THEN** a mentora do capítulo DEVE reagir com uma fala cômica coerente com o erro encontrado
- **AND** o jogador DEVE poder solicitar dicas progressivas (Nível 1: dica conceitual -> Nível 2: estrutura parcial -> Nível 3: exemplo guiado)
- **AND** errar NÃO DEVE causar "Game Over" punitivo, mas PODE ajustar bônus opcionais de maestria

---

### Requirement: Minigames Visuais com CDD (decisão de 22/12/2026)
Minigames visuais em tempo real (Arco 1 · animação de ordenação/busca, Arco 5 · DAG arrastável, Arco 6 · shuffle de partições Spark) PODEM usar *Creator-Defined Displayables* (`renpy.Displayable`). O editor de regras do Notebook (Cap. 0) permanece em Screen Language. A CDD DEVE ser só a visão: regra e estado ficam numa `*Session` de `game/engines/` coberta por `unittest`, o objeto é *pickleable* (sem `Render` guardado) e todo minigame tem alternativa acessível por teclado/lista, respeitando "Reduzir Movimento". Referência verificada: seção 6.1 da KB do `renpy-dev`.

#### Scenario: Minigame de DAG arrastável no Arco 5
- **GIVEN** um `DagBuilderSession` testado em `tests/`
- **WHEN** o jogador arrasta um nó e liga duas tarefas na CDD
- **THEN** a CDD chama métodos da sessão e só redesenha o estado dela
- **AND** salvar, carregar e dar rollback mantêm o grafo montado
- **AND** a mesma montagem é possível pela lista acessível por teclado.

### Requirement: Arquitetura Modular por Episódios e "Incidente de Sexta-Feira às 17h"

O conteúdo do jogo DEVE ser estruturado em episódios independentes (15–25 min) que reutilizam os mesmos sistemas centrais (diálogo, afinidade, painéis de mangá e motores de desafio), permitindo entregar o jogo incrementalmente a partir de um Vertical Slice (Capítulo 0).
- Nos Caps. 1 a 7, cada capítulo DEVE ser organizado em **5 a 9 episódios curtos**, culminando em um **"Incidente de Sexta-Feira às 17h"** (mini-boss integrador que combina o conceito novo com conhecimentos dos arcos anteriores para retenção pedagógica real).

#### Scenario: Adição de um novo episódio técnico
- **GIVEN** que o núcleo do jogo (VN + afinidade + telas de desafio) já está implementado
- **WHEN** um novo capítulo é adicionado ao repositório
- **THEN** o capítulo DEVE depender apenas de seu roteiro (`.rpy`), definição dos casos de teste do desafio e assets específicos da cena, sem exigir reescrita do motor principal
