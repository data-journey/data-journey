# Proposta: episódio 1.9 completo, "Ninguém queria"

**Situação:** montado em 2026-12-30 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch01-ep7`.

## O que muda
- **Episódio jogável da abertura ao fim do capítulo,** em `game/chapters/ch01_ep9.rpy`. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep9.md`.
- **Cargo novo:** o jogador vira Estagiário Sobrevivente ao assinar o contrato, no lobby.
- **Bond Event 1 da Yara,** com convite a partir deste episódio: `game/chapters/bond_yara_1.rpy`, texto em `dialogue/bond-yara-1.md`.
- **Terminal:** saída com mais de uma linha aparece numa linha só, com `⏎` no lugar da quebra, em todos os desafios digitados.


## Pontos de afinidade
Nenhuma escolha e nenhum desafio do 1.9 pagam pontos.

## Desafio 1.9 A · `assert`
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Um teste compara o resultado com a resposta que você já sabe |
| Já sabe / sai sabendo | Compara com `==` (1.3) / escreve um teste que barra função quebrada |
| Arquivo | `test_count.py`; só a linha 13 é dele, com `print(result)` |
| Dados | 5 fichas conhecidas e 3 funções: a certa e 2 quebradas de propósito. O teste passa se aprovar a certa e parar as quebradas |

Erros explicados: sem `assert`, um `=` só, resposta entre aspas, resposta errada e teste frouxo (`> 0`).

## Desafio 1.9 B · revisão da semana
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Nenhum: junta 1.2, 1.3, 1.4, 1.6, 1.7 e a f-string de 1.1 |
| Arquivo | `weekly.py`; as linhas 8 a 11 são dele, 3 delas com recuo |
| Dados | 3 servidores: nome com espaço, nome em maiúsculas e servidor sem ninguém ativo |

Erros explicados: linha faltando, recuo errado, variável que não nasceu, comparar texto com número, sem o `f`, guardar a ficha inteira, contar quem tem 0 e nome sem limpar.


## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | As testemunhas aparecem 2 por linha | Com 1 por linha, a linha do jogador ficava escondida embaixo do terminal |
| E2 | O 1.9 B não abre nota nova do Guia Mangá | É revisão; cada conceito já tem a sua |
| E3 | O texto do Bond Event foi escrito pelo agente | Só existia o resumo em `ch01.md`, e o convite começa no 1.9 |


## Fora desta mudança
- EN e JA das cenas, arte definitiva (sala de reunião, terraço, sala de servidores, CG do elevador) e o episódio 2.1.
