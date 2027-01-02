# Proposta: episódio 2.2 completo, "O empate"

**Situação:** montado em 2027-01-01 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch02-ep1`.

## O que muda
- **Episódio jogável,** em `game/chapters/ch02_ep2.rpy`. O texto é o de `openspec/specs/story-script/dialogue/ch02-ep2.md`.
- **Estado novo:** `ch02_method` (regra no papel, rodar primeiro ou meio a meio), para o 2.8 e o 6.1.
- **Executor de Python:** aceita `lambda`, com o mesmo freio de passos das funções.
- **Terminal:** a coluna "Esperado" com mais de uma linha aparece numa linha só, com `⏎`, como "Saiu" já fazia.
- **Guia Mangá:** notas "Ordenar com sorted" e "A função lambda", 4 quadros cada.

## Pontos de afinidade
`ch02_method` paga 2 pontos em qualquer opção (Yara +2, Lia +2 ou +1 para cada). Nada mais paga.

## Desafio 2.2 A · `sorted` (`sort_points`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | `sorted` põe em ordem, e `reverse=True` inverte |
| Já sabe / sai sabendo | Lê uma lista (1.5) / ordena do maior para o menor |
| Arquivo | `points.py`; só a linha 2 é dele |
| Dados | 3 listas: misturada, com empate e já pronta |

Erros explicados: nada escrito, ordem crescente, lista sem ordenar, lista incompleta e erro de escrita.

## Desafio 2.2 B · `lambda` (`sort_cards`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | O `key` recebe uma função curta que diz qual campo comparar |
| Já sabe / sai sabendo | Lê a ficha (1.7), escreve função (1.8), `reverse=True` (2.2 A) / ordena fichas inteiras |
| Arquivo | `ranking.py`; só a linha 8 é dele |
| Dados | 3 filas: empate no terceiro lugar, sem empate e todos iguais |

Erros explicados: nada escrito, texto no lugar da função, campo sem `lambda`, ficha inteira, mesma resposta para todos, ordem invertida, empate fora da chegada, outro campo e erro de escrita.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | As fichas do 2.2 B têm código (`P12`), e não nome | O post-it cobre os nomes até a regra ficar pronta |
| E2 | A chamada do `sorted` ocupa 5 linhas | Com a `lambda` digitada, uma linha só não cabia no editor |
| E3 | O quadro 1 da folha do `lambda` teve duas fichas trocadas por edição local | As fichas já começavam em ordem, e a troca não aparecia |
| E4 | As duas cenas do tempo livre e o gancho foram escritos pelo agente | O roteiro trazia só o resumo |

## Fora desta mudança
- EN e JA das cenas, a revisão-relâmpago da Lia (D5, sistema ainda não feito), a arte nova do Cap. 2 e o episódio 2.3.
