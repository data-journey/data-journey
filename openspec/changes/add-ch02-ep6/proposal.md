# Proposta: episódio 2.6 completo, "Recibo"

**Situação:** montado em 2027-01-01 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch02-ep5`.

## O que muda
- **Episódio na história principal,** em `game/chapters/ch02_ep6.rpy`. Começa quando o 2.5 termina. O texto é o de `openspec/specs/story-script/dialogue/ch02-ep6.md`.
- **Executor de Python:** aceita `with open(...)` nos arquivos do próprio desafio, `csv.reader`, `json.loads` e `split`. Nada toca o disco (`engines/python_runner/project_files.py`).
- **Editor de código:** `with` e `as` ganham a cor de palavra-chave.
- **Guia Mangá:** notas "Ler um arquivo CSV" e "Abrir um texto JSON", 4 quadros cada.

## Pontos de afinidade
Só a pausa do café: Yara +1 (quadro branco) ou Lia +1 (novela do Rei).

## Desafio 2.6 A · CSV (`read_csv`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | `csv.reader(arquivo)` separa as colunas e respeita as aspas |
| Já sabe / sai sabendo | lista e índice (1.5), `import` (2.5) / lê um CSV de verdade |
| Arquivo | `new_players.py`; só o valor da linha 4 é dele; `with open` já vem escrito |
| Dados | "Rei, o Breve" (Portugal), ZecaPudim (Brasil) e "Bolo, Café e Cia" (Japão) |

Erros explicados: linha vazia, corte na vírgula, nome do arquivo entre aspas, `reader` sem o `csv`, erro de escrita, letras em vez de colunas e outras linhas.

## Desafio 2.6 B · JSON (`who_came_back`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | `json.loads(texto)` monta listas e dicionários |
| Já sabe / sai sabendo | ficha com etiqueta (1.7), `if` com `append` (1.6) / abre o registro e separa quem voltou |
| Arquivo | `came_back.py`; são dele o valor da linha 3 e a pergunta da linha 6 |
| Dados | 3 registros: um voltou, nenhum voltou, todos voltaram |

Erros explicados: linha vazia, texto fechado, `"text"` entre aspas, etiqueta errada, erro de escrita, todo mundo, só quem veio um dia, ninguém e outros ids.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | A linha do arquivo aparece num comentário | Sem ver as aspas, o jogador não teria como descobrir o defeito |
| E2 | O relatório do evento diz 6.189 jogadores novos | É 4.812 + 1.377: mostra o erro que o 2.7 conserta |
| E3 | O gancho é às 18h e o oitavo item da Íris fecha o episódio, às 21h30 | O oitavo item acontece à noite, depois da conversa no escritório |
| E4 | Os itens 2 a 6 da defesa da Íris foram escritos pelo agente | O roteiro trazia só o primeiro e o sétimo |
| E5 | A pausa do café fica no lugar do tempo livre | É o que o roteiro pede |

## Fora desta mudança
- EN e JA das cenas, a revisão-relâmpago da Lia (D5, sistema ainda não feito) e o episódio 2.7.
