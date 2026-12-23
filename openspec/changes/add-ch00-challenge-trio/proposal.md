# Proposta: Trio de Desafios do Notebook (Capítulo 0)

## Por quê

Hoje o Notebook do Cap. 0 tem um único desafio (filtro `IF/ELSE` da mochila, `BackpackFilterEngine`). O criador quer que este momento seja uma **sequência de 3 desafios seguidos**, cada um com uma ideia nova, para que o jogador saia do prólogo tendo visto condição, repetição e leitura/correção de código real.

Decisões do criador (2026-12-23):
1. **Trio visual no Cap. 0:** `IF/ELSE` (existe) → laço `for` → consertar funções com erro. **Orientação a objetos sai do Cap. 0 e vai para o Arco 1**, junto do editor Python real.
2. **3º desafio = consertar o bug:** o jogador recebe o código Python real de **1–2 funções** com erros plantados e precisa fazê-las funcionar.
3. **Forma de correção = clicar e escolher:** o jogador clica na linha suspeita e escolhe a correção entre 2–3 opções; os testes mostram `✓`/`✗` por caso. Sem digitação e sem sandbox AST no Cap. 0.
4. **Duração:** o prólogo passa de ~10–15 min para **~20 min**.
5. **Quando:** ~~só depois do Gate 3A~~ → o criador pediu para implementar já (2026-12-23). Implementado nesta mudança.
6. **Rank S com limite:** nos desafios 2 e 3, mais de 5 testes reprovados com 0 dicas dá Rank A (`max_failed_tests_for_s = 5`). Desafio 1 continua sem limite.
7. **Marcar o erro:** só no desafio 2 (o slot do erro principal ganha ✗); no desafio 3 nada marca a linha com bug, mas a dica 2 destaca as 2 linhas.
8. **Realce de sintaxe:** só palavras-chave (`def`, `for`, `in`, `if`, `return`) em rosa.
9. **`None`:** a mochila vazia mostra `None` no desafio 3 (mantido).
10. **Botão de entrega:** "Entregar ✓" nas 3 telas.

## O que muda

- Dois motores novos em `game/engines/` (laço e conserto de funções), no mesmo contrato `BaseChallengeEngine` + `*Session`, registrados no `ChallengeRegistry`, com testes.
- Notebook passa a encadear 3 desafios; cada um tem dicas em 3 níveis, feedback diagnóstico e Maestria própria; o Rank do capítulo combina os 3.
- Quem usou a Dica 3 e ainda errou um teste pode abrir o passo a passo da Lia (4 passos com a linha de pensamento), nos 3 desafios.
- Roteiro do Cap. 0 ganha 2 pontes curtas de diálogo entre os desafios (revisão pelo `narrative-designer`).
- Specs vivos atualizados na implementação: `learning-curriculum`, `game-concept` (duração e critério do *Fun Risk*), beat sheet, QA-07 e `playtest-log.md` do bootstrap, `ch00-m1-demo-release`.

## Fora de escopo

- Orientação a objetos no Cap. 0 (vai para o Arco 1).
- Editor de texto / sandbox AST no Cap. 0.
- Novos itens no dataset: os desafios reutilizam a tabela canônica `items`.

## Capacidades impactadas

- **Nova (delta spec):** `ch00-challenge-trio`.
- **Depende de:** nada bloqueante (o criador liberou a implementação antes do Gate 3A).
