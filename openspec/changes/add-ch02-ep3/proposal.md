# Proposta: episódio 2.3 completo, "Primeiro. Segundo."

**Situação:** montado em 2027-01-01 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch02-ep2`.

## O que muda
- **Episódio na história principal,** em `game/chapters/ch02_ep3.rpy`. Começa quando o 2.2 termina. O texto é o de `openspec/specs/story-script/dialogue/ch02-ep3.md`.
- **Íris no NekoSlack:** primeira aparição dela, só por mensagem. Ganhou nome, cor e avatar no chat.
- **Executor de Python:** aceita *comprehension* de lista, conjunto e dicionário, `{a, b}` e `set()`, com os freios de passos e de tamanho.
- **Chat:** a conversa longa rola até a última mensagem. Antes, a janela guardava a rolagem antiga e escondia o que chegava.
- **Roda de perguntas:** com o chat aberto, fica à esquerda dele. Trechos de código nas perguntas saem na fonte de código, sem as crases.
- **Guia Mangá:** notas "Lista em uma linha" e "Sem repetidos com set", 4 quadros cada.

## Pontos de afinidade
Nenhuma escolha paga.

## Desafio 2.3 A · *comprehension* (`collect_ids`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Um `for` dentro de colchetes monta a lista numa linha |
| Já sabe / sai sabendo | `for` com `append` (1.6), lê a ficha (1.7) / tira um campo de todas as fichas |
| Arquivo | `request.py`; só a linha 5 é dele |
| Dados | 3 dias com 4 fichas; no primeiro, o `P12` aparece duas vezes, o que prepara o B |

Erros explicados: nada escrito, fichas inteiras, sem `for`, sem colchetes, erro de escrita e outra lista.

## Desafio 2.3 B · `set` (`unique_ids`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | O `set` guarda cada valor uma vez só |
| Já sabe / sai sabendo | `sorted` (2.2), lista de ids (2.3 A) / tira repetidos |
| Arquivo | `unique.py`; só a linha 2 é dele |
| Dados | 3 listas: um repetido, vários e nenhum |

Erros explicados: nada escrito, erro de escrita, repetidos no resultado e outros ids.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | A linha 3 do `unique.py` usa `sorted` para mostrar | A ordem de um `set` muda a cada execução, e o teste precisa de um resultado fixo |
| E2 | A diferença que a Íris pede é 9.888 | 50.000 prometidos menos os 40.112 contados no 1.9 |
| E3 | A folha do `set` perdeu os dois quadrados por edição local | A caixa não tem furo quadrado: eles sumiam, e um `set` não perde ninguém |
| E4 | As cenas do tempo livre e as ligações entre os blocos do roteiro foram escritas pelo agente | O roteiro trazia só o resumo |

## Fora desta mudança
- EN e JA das cenas, a revisão-relâmpago da Lia (D5, sistema ainda não feito), a imagem da fita no chão (`tape_arc.png`, "Bom ter") e o episódio 2.4.
