# Proposta: episódio 2.1 completo, "Terceira linha"

**Situação:** montado em 2027-01-01 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch01-ep9`.

## O que muda
- **Primeiro episódio do Capítulo 2,** em `game/chapters/ch02_ep1.rpy`. O 1.9 já terminava apontando para ele. O texto é o de `openspec/specs/story-script/dialogue/ch02-ep1.md`.
- **Executor de Python:** aceita `try`, `except` e `else`. `finally` continua recusado.
- **Guia Mangá:** notas "try e except" e ".get e None", 4 quadros cada.

## Pontos de afinidade
Nenhuma escolha e nenhum desafio do 2.1 pagam pontos.

## Desafio 2.1 A · `try/except` (`skip_blank`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | O `except` segura um erro pelo nome e o arquivo segue |
| Já sabe / sai sabendo | Lê o nome do erro (1.2) / pula a ficha ruim e conta quantas pulou |
| Arquivo | `report.py`; as linhas 11 e 12 são dele |
| Dados | 4 grupos: uma em branco, todas completas, duas em branco e a surpresa, que deve parar com `KeyError` |

Erros explicados: sem `except`, outro nome de erro, rede que pega tudo, sem ação, pulou sem contar, contou como jogador e conta errada.

## Desafio 2.1 B · `.get` (`missing_level`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | `.get(campo, reserva)` pede um campo que pode não existir |
| Já sabe / sai sabendo | Lê a ficha com colchete (1.7) / pede com reserva e separa "em branco" de "não existe" |
| Arquivo | `levels.py`; só a linha 7 é dele |
| Dados | 3 grupos: falta 1, todas completas e um nível em branco, que deve continuar em branco |

Erros explicados: colchete, sem reserva, outra reserva, perdeu o nível de quem tem e trocou o nível em branco.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | O campo em branco do 2.1 A é `matches`, e não `level` | A função apresentada é a do 1.8, que lê `matches` |
| E2 | A ficha surpresa tem de parar o arquivo | É o que separa `except ValueError:` de `except:`, como a Yara pede no roteiro |
| E3 | Os dois lugares do tempo livre e o gancho foram escritos pelo agente | O roteiro trazia só o resumo |
| E4 | A lista da Dora põe quem tem 40 pontos no alto | É a abertura já escrita do 2.2 |

## Fora desta mudança
- EN e JA das cenas, a arte nova do Cap. 2 (depois das falas) e o episódio 2.2.
