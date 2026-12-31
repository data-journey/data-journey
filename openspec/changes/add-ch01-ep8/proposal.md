# Proposta: episódio 1.8 completo, "A primeira coisa com o nome dele"

**Situação:** montado em 2026-12-30 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch01-ep7`.

## O que muda
- **Episódio jogável da abertura ao gancho,** em `game/chapters/ch01_ep8.rpy`. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep8.md`.
- **Duas notas novas** do Guia Mangá: "função e return" e "escopo".
- **O nome da função é do jogador:** os 3 nomes da cena gravam `ch01_function_name`, e os desafios de 1.8 e 1.9 A mostram e cobram esse nome. Sem nome (protótipo, treino), vale `count_active_players`. Save no meio do desafio volta com o nome com que foi aberto.
- **A manhã de sexta** abre o mapa entre as cenas 3 e 4, com o café.

- **Tempo livre:** episódio que termina de dia (1.5, 1.7 e 1.8) não convida para Bond Event, porque as cenas são à noite. O convite segue na fila.
- **Rank S no 1.8 A:** até 4 testes reprovados; descer as duas listas de blocos reprova 5.

## Pontos de afinidade
Nenhuma escolha e nenhum desafio do 1.8 pagam pontos.

## Desafio 1.8 A · função e `return`
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Dar nome a um trecho (`def`) e devolver a resposta (`return`) |
| Já sabe / sai sabendo | Conta com `for` e `if` (1.4 a 1.7) / escreve uma função que serve para qualquer servidor |
| Arquivo | `count.py`; as linhas 6 (`def`) e 11 (`return`, com recuo dele) são do jogador |
| Dados | 3 servidores de 3 fichas: 2, 3 e 0 ativos |

Erros explicados: linha vazia, sem `def`, sem dois-pontos, parênteses vazios, outro nome, outro parâmetro, `print` no lugar de `return`, `return` sem recuo, sem `return` e `return` dentro do `for`.

## Desafio 1.8 B · escopo
| Item | Decisão |
| :-- | :--- |
| Conceito novo | A variável de dentro da função não existe do lado de fora |
| Já sabe / sai sabendo | Escreve a função (1.8 A) / guarda o que ela devolve numa variável de fora |
| Arquivo | `report.py`; só a linha 12 é dele, com o erro `active = total` |
| Dados | Os mesmos 3 servidores |

Erros explicados: `total` do lado de fora, `players` do lado de fora, resultado não guardado, outro nome de variável, parênteses vazios, função sem chamar e número escrito à mão.


## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | O arquivo tem 1 linha a mais que o rascunho do roteiro, e a cena cita a linha 12 | A linha citada pelo protagonista é a mesma do editor |
| E2 | A tabela mostra o texto impresso | Um número só não diria de qual variável veio |


## Fora desta mudança
- EN e JA das cenas, arte definitiva (copa, 8 painéis).
