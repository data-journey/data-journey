# Delta Spec: correções da revisão do Capítulo 2 (`ch02-review-fixes`)

## Propósito
Contrato verificável de cada achado. O ID é estável. Um item só fecha quando o aceite passa e o QA Gate completo está verde.

## ADDED Requirements

## Grupo A: impede de jogar

### Requirement: CH2-A1 — Todo conceito do Caderno é alcançável
**Âncora:** `game/screens/notebook_glossary.rpy`, aba Conceitos. A lista DEVE rolar (mouse, arrasto e barra), e os conceitos DEVEM vir agrupados por arco.
#### Scenario: Caderno cheio
- **GIVEN** um save com todas as notas liberadas
- **WHEN** o jogador abre a aba Conceitos
- **THEN** ele consegue rolar até a última nota e abri-la, e nenhum botão passa da moldura

### Requirement: CH2-A2 — Todo retrato do Guia Mangá existe
**Âncora:** `game/engines/data/glossary_ch02.py`, página 4 de `super`. Cada par mentora + expressão do glossário DEVE ter imagem declarada em `placeholders.rpy`.
#### Scenario: Página final de `super()`
- **WHEN** o jogador abre a última página do Guia de `super()`
- **THEN** o retrato da Lia aparece, e um teste percorre todas as páginas de todos os Guias

### Requirement: CH2-A3 — O terminal mostra o nome do erro
**Âncora:** `game/engines/screenplay/python_errors.py`. Um erro que o Python de verdade levanta DEVE aparecer como `NomeDoErro` antes da frase amigável. Erros próprios do notebook (comando não permitido, lento demais) não têm nome técnico.
#### Scenario: 2.1 A, primeira rodada
- **WHEN** o jogador testa o rascunho
- **THEN** o terminal mostra `ValueError`, que é o nome que a Yara manda ler

### Requirement: CH2-A4 — Texto entre aspas não é linha vazia
**Âncoras:** `rules.py` de `count_countries`, `who_came_back`, `read_hour`, `read_csv`, `match_ids`, `sort_points`, `unique_ids`, `collect_ids` e `skip_blank`. O diagnóstico de vazio DEVE usar `is_blank`.
#### Scenario: Zero entre aspas
- **GIVEN** o desafio de contar países com `"0"` na linha 5 e `counts[country] + 1` na linha 6
- **WHEN** o jogador testa
- **THEN** a Lia explica que aquilo não é número, e não diz que a linha está vazia

### Requirement: CH2-A5 — Texto de desafio não contradiz a história nem a tarefa
A explicação do `import` DEVE dizer que o arquivo é do protagonista. O passo a passo do 2.9 B DEVE dizer "some 1 na contagem daquele horário".

## Grupo B: desafios

### Requirement: CH2-B1 — Publicar antes de parar não passa
`reward_expected_error` NÃO DEVE premiar um caso que já imprimiu algo antes do erro.
#### Scenario: Publica e depois para
- **GIVEN** `print("published:",total);raise ValueError("x")` no desafio `stop_report`
- **WHEN** o jogador testa
- **THEN** o resultado é reprovado com a fala de "ainda publicou"

### Requirement: CH2-B2 — "Mais de 1" não é "diferente de 1"
Os casos de `who_came_back` e `player_answers` DEVEM incluir uma conta com 0 dia.
#### Scenario: Conta que nunca jogou
- **WHEN** o jogador responde `self.days != 1` ou `player["days"] != 1`
- **THEN** o desafio reprova

### Requirement: CH2-B3 — A dica 3 acrescenta algo ao cartão
A dica 3 dos 18 desafios DEVE mostrar a linha do próprio arquivo com uma lacuna `___`. O código dela NÃO PODE ser igual a uma linha do exemplo do Cartão de Missão, nem resolver o desafio sozinho.
#### Scenario: Pedir a última dica
- **GIVEN** que o jogador já leu o Cartão de Missão
- **WHEN** ele pede a dica 3
- **THEN** ela traz nomes do arquivo dele e deixa uma parte por completar

### Requirement: CH2-B4 — Diagnósticos certos em casos de borda
`import local_time; local_hour = local_time.local_hour` NÃO DEVE receber "você copiou". `self == level` NÃO DEVE receber "você perdeu o `self`".

### Requirement: CH2-B5 — Escolher às cegas nunca passa
Nos desafios do Capítulo 2 com mais de uma linha, escolher a mesma posição em todas as listas de blocos NUNCA DEVE passar. O teste de 2.1 sobre o custo do Rank S DEVE exigir mais falhas que o limite.

### Requirement: CH2-B6 — Peças repetidas moram num lugar só
As linhas de fichas de `collect_ids` e `sort_cards` DEVEM vir de `challenges/shared/`. A classe de apoio `ChallengeChecks` dos testes DEVE existir uma vez. Em `registry.py`, o tipo e o nome da lista de motores DEVEM dizer que ela aceita funções.

## Grupo C: telas

| ID | Requisito | Aceite |
| :-- | :-- | :-- |
| CH2-C1 | Texto entre aspas simples recebe a cor de texto | Em `text = '[{"id": 7}]'`, tudo entre as aspas simples tem uma cor só |
| CH2-C2 | `try`, `except`, `pass`, `lambda`, `not`, `and`, `or`, `assert`, `True`, `False`, `None` têm cor de palavra-chave; comentário usa a cor apagada | Teste de `highlight_code_line` |
| CH2-C3 | Saída longa do terminal termina em `…` e pode ser lida inteira | No 2.3 A, o valor completo aparece ao focar a célula |
| CH2-C4 | Com ilustração na tela, o menu de escolhas fica embaixo | No 2.8, o rosto da Lia fica visível durante os dois menus |
| CH2-C5 | A aba Vínculos mostra o estado real do próximo Bond Event | Rank 2 com evento na fila mostra "Convite esperando no tempo livre" só em episódio que convida; depois do sim, "Convite aceito: a cena já vem" |
| CH2-C6 | O fim do conteúdo salva sozinho e diz que salvou | Quem termina o 2.9 e fecha o jogo continua do fim do 2.9 |
| CH2-C7 | O contorno do campo inativo tem contraste de 3:1 ou mais | Teste em `tests/test_contrast.py`, com os pares do chat |
| CH2-C8 | O Zeca tem avatar e cor diferentes dos do jogador | Conversa do 2.4 |
| CH2-C9 | Ação não parece mensagem nas respostas do chat, e a última mensagem não encosta nelas | Opção `is_action` aparece em itálico, com a marca "(ação)" |
| CH2-C10 | `hop` respeita "Reduzir movimento"; a tabela de `zorder` cobre o chat e o resumo | Spec `ui-ux-wireframes` |
| CH2-C11 | Os outros arquivos do projeto aparecem no painel do IDE | 2.5 A lista `local_time.py`; 2.6 A lista `players.csv` |
| CH2-C12 | O campo avisa quando chega ao limite de caracteres | Contador aparece no limite |
| CH2-C13 | Sair de um desafio aberto em silêncio mantém o silêncio | No 2.9, a música não volta entre o desafio B e "Roda com a semana inteira" |
| CH2-C14 | Roda de perguntas e escolhas têm o menu rápido | Salvar e Caderno acessíveis nas duas |
| CH2-C15 | Depois de trocar de modo, a mentora não comemora um teste que precisa ser refeito | Acertar digitando e ir para blocos limpa a fala de acerto |

## Grupo D: história

### Requirement: CH2-D1 — Lia 1 reconhece a confissão do 2.7
#### Scenario: Convite atrasado
- **GIVEN** que o jogador passou do 2.7 sem ver Lia 1
- **WHEN** a cena toca
- **THEN** a Lia não esconde de novo o que já contou, e o segredo da cena passa a ser "a carta era pra outra pessoa"

### Requirement: CH2-D2 — Lia 2 acontece no sábado
O convite DEVE sair só a partir do 2.9. A cena toca no sábado às 6h10, antes da última mensagem da Íris, que passa para a noite de sábado. O 2.8 não faz convites.
#### Scenario: Ordem do fim do capítulo
- **WHEN** o jogador aceita o convite da Lia no 2.9
- **THEN** ele vê a padaria e depois a mensagem "Segunda-feira eu desço", que é a última cena

### Demais itens
| ID | Requisito |
| :-- | :-- |
| CH2-D3 | No 2.5, a Yara manda perguntar às duas fontes e não explica a diferença entre elas. O título e o elogio do 2.6 B não entregam "quem ficou" |
| CH2-D4 | O pedido "quem é novo?" à Íris acontece em cena antes do 2.6 |
| CH2-D5 | No 2.4, as fichas contadas são as da semana, não as do jogo inteiro (200 mil) |
| CH2-D6 | O contador do 2.8 diz `suspects this week`, para não conflitar com as 611 |
| CH2-D7 | A tampa fica no mesmo lugar entre o 2.8 e o 2.9: de pé na mesa, entre os dois monitores |
| CH2-D8 | Em Yara 2, o ensaio é revisão depois do fato |
| CH2-D9 | No 2.9, a Yara pergunta quem assina o relatório |
| CH2-D10 | O Bento conta as semanas que faltam, no 2.1 e no 2.9 |
| CH2-D11 | O recap do 2.8 fica na voz do protagonista, e o do 2.6 não conta a divergência |
| CH2-D12 | Retorno de escolha só aparece para quem escolheu: caneta (2.1), nome das 611 (2.1, lembrado no 2.5 e no 2.9), sapato (2.9) |
| CH2-D13 | Detalhes: quem cita o chat do Zeca, onde aparece a pasta da Íris, o nome da Dalva na padaria, e "alguma voltou?" respondida no 2.9 |

## Grupo E: falas

### Requirement: CH2-E1 — Passe de corte
As 30 falas apontadas pela revisão DEVEM ser trocadas. Finais de 2.1, 2.5, 2.6 e 2.9 DEVEM terminar na imagem, sem resumo. Falas de desafio mudam nos 3 idiomas juntos.

### Requirement: CH2-E2 — Tiques repetidos diminuem
| Tique | Antes | Limite no capítulo |
| :-- | :-- | :-- |
| "Como quem..." | 12 | 6 |
| Objeto que reage como gente | 20 ou mais | 10, com a cafeteira e o elevador incluídos |
| "Abre a boca" e não fala | 5 | 2 |
| Ler duas ou três vezes | 8 | 3 |
| "Não comenta" e variações | 4 | 2 |

## Grupo F: arte e som

| ID | Requisito | Como |
| :-- | :-- | :-- |
| CH2-F1 | `118 → 458` aparece na tampa das duas ilustrações | Código |
| CH2-F2 | A fita aparece na copa do 2.3 e do 2.8, vista de perto no chão: a cafeteira fica na borda do cenário, e a caixa de texto cobriria a fita em volta dela | Código |
| CH2-F3 | `p59`, `p62` e `p63` mostram a mãe sem o bolso, e `p61` mostra o calendário vazio | Codex CLI |
| CH2-F4 | A linha dos jogadores aparece no telão do lobby à noite | Código |
| CH2-F5 | O incidente do 2.9 tem música própria | `tools/make_bgm.py` |
| CH2-F6 | Tampa e caixa da ilustração 1 iguais ao objeto; copa de dia; mapa no chão; projetor; `p4`, `p5`, `p8`, `p51`, `p52`, `p57`; relógio do quarto; janelas da padaria | Codex CLI (pedido do criador em 2027-01-01), com os pedidos em `art/prompts-cap2.md` |

Enquanto CH2-F6 não chega, nenhum arquivo falta e nada trava.

## Grupo G: processo e documentos

| ID | Requisito |
| :-- | :-- |
| CH2-G1 | `config.version` passa de `0.2.1-alpha`, que já tem tag, para `0.3.0-alpha`. O bundle avisa quando a versão já tem tag |
| CH2-G2 | A regra de publicação tem uma versão só: nada novo no itch.io até o criador jogar o Cap. 2 e a página dizer Alpha |
| CH2-G3 | O inventário de arte, o resumo do 2.9, a fase e os riscos refletem o que existe |
| CH2-G4 | `game/prototype.rpy` não ganha entrada de capítulo |
| CH2-G5 | Cada fala mudada na cena muda também em `openspec/specs/story-script/dialogue/` |

## Depende só do criador
- Jogar 2.1 a 2.9 marcando o tempo, e testar o Cap. 0 com 2 iniciantes (Gates 3A e 3B).
- Conferir os termos comerciais dos geradores de imagem (`CREDITS.md`).
- Aprovar as imagens de CH2-F6, feitas pelo Codex CLI.
