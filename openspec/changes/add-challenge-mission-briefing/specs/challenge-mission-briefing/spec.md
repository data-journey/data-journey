# Spec: Cartão de Missão e enunciado dos desafios

## ADDED Requirements

### Requirement: Enunciado curto em 3 linhas
Todo desafio do Notebook SHALL ter um enunciado no topo com 3 linhas, nesta ordem: Situação, Resultado certo (explícito) e O que você mexe. O verbo SHALL descrever a tarefa real (consertar ≠ montar).

#### Scenario: Jogador abre o desafio 2
- **WHEN** a tela do desafio 2 abre
- **THEN** o topo mostra que a função já existe e soma errado, que o certo é 35 e quais controles usar

### Requirement: Cartão de Missão
Todo desafio SHALL ter um Cartão de Missão com: Missão (voz da mentora), Dados da mochila (do dataset canônico), Conceito novo (2–3 linhas, mini-exemplo, link para o Caderno), Resultado esperado (calculado pelo motor) e Controles.

#### Scenario: Primeira entrada
- **WHEN** o jogador entra num desafio cujo id não está em `mission_seen`
- **THEN** o cartão abre sozinho; ao fechar, o id entra em `mission_seen`

#### Scenario: Reabrir
- **WHEN** o jogador clica em "Missão" no topo
- **THEN** o cartão abre de novo, sem mudar tentativas, dicas nem Maestria

### Requirement: Conceito ensinado antes do desafio
Os desafios 2 (`for` + acumulador) e 3 (testes) do Cap. 0 SHALL ser precedidos por um Guia Mangá de 4 painéis, com nota própria no Caderno.
