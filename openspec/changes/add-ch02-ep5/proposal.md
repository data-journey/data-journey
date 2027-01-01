# Proposta: episódio 2.5 completo, "Onze fusos"

**Situação:** montado em 2027-01-01 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch02-ep4`.

## O que muda
- **Episódio na história principal,** em `game/chapters/ch02_ep5.rpy`. Começa quando o 2.4 termina. O texto é o de `openspec/specs/story-script/dialogue/ch02-ep5.md`.
- **Executor de Python:** aceita `import` dos arquivos do desafio e as partes de uma data (`datetime`). Qualquer outro módulo é recusado antes de rodar.
- **Editor de código:** `from` e `import` ganham a cor de palavra-chave, e comentário sai sem cor de código.
- **Guia Mangá:** notas "Trazer de outro arquivo" e "Perguntar a hora à data", 4 quadros cada.

## Pontos de afinidade
Nenhuma escolha paga.

## Desafio 2.5 A · módulo e `import` (`import_hour`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | `from arquivo import funcao` traz uma função que mora em outro arquivo |
| Já sabe / sai sabendo | função e `return` (1.8) / usa a mesma função em dois lugares, sem cópia |
| Arquivo | `night_report.py`; só a linha 2 é dele |
| Dados | 3 versões de `local_time.py`: hoje (+15 h), no verão (+14 h) e Japão (+12 h) |

Erros explicados: linha vazia, função copiada, função usada como arquivo, nome errado, só o arquivo e erro de escrita.

## Desafio 2.5 B · datas (`read_hour`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Uma data de verdade responde pelas partes: `.hour`, sem parênteses |
| Já sabe / sai sabendo | texto x número (1.3) / lê a hora de uma data escrita em texto |
| Arquivo | `created_at.py`; só o valor da linha 4 é dele |
| Dados | Uma conta da ilha (3h12), uma do Peru (3h47) e a do Zeca (21h05) |

Erros explicados: linha vazia, hora pedida ao texto, parênteses, erro de escrita, data inteira, minutos, pedaço do texto e outra hora.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | O arquivo importado muda a cada teste | A cópia passa no primeiro teste e falha depois do conserto. É a lição da Yara, provada pelo teste |
| E2 | `fromisoformat` já vem escrito | O conceito do desafio é perguntar a parte; o nome comprido não é para decorar |
| E3 | As datas dos testes são de 10 de março, no horário do estúdio | Com essa data, as horas de Peru, Finlândia, Japão e Tuvalu ditas na cena estão certas |
| E4 | O gancho é às 14h30 | O 2.6 começa na quarta, às 15h |
| E5 | A folha "Datas" teve o ponteiro das horas redesenhado em 2 quadros, por edição local | Ele estava solto do centro e apontava para outro lado |
| E6 | As cenas do tempo livre e as ligações entre os blocos do roteiro foram escritas pelo agente | O roteiro trazia só o resumo |

## Fora desta mudança
- EN e JA das cenas, a revisão-relâmpago da Lia (D5, sistema ainda não feito) e o episódio 2.6.
