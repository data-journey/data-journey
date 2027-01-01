# Proposta: episódio 2.4 completo, "Todo mundo mora na ilha"

**Situação:** montado em 2027-01-01 com o texto da versão 1; falta o criador jogar e aprovar. Segue o molde de `add-ch02-ep3`.

## O que muda
- **Episódio na história principal,** em `game/chapters/ch02_ep4.rpy`. Começa quando o 2.3 termina. O texto é o de `openspec/specs/story-script/dialogue/ch02-ep4.md`.
- **ZecaPudim no NekoSlack:** ganhou nome e cor no chat, sem avatar (aparece a inicial).
- **Guia Mangá:** notas "Contar por grupo" e "Cruzar por id", 4 quadros cada.

## Pontos de afinidade
Nenhuma escolha paga.

## Desafio 2.4 A · contar por grupo (`count_countries`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Um dicionário com um contador por nome: abre em zero, soma 1 a cada vez |
| Já sabe / sai sabendo | dicionário (1.7), total no `for` (1.6) / conta sem saber os nomes antes |
| Arquivo | `flags.py`; as linhas 5 e 6 são dele, e o `if ... not in` já vem escrito |
| Dados | 3 listas com 2 países cada |

Erros explicados: linha vazia, soma com o que não é número, erro de escrita, tudo 1, tudo 0, um a mais em cada país e outros totais.

## Desafio 2.4 B · cruzar por id (`match_ids`)
| Item | Decisão |
| :-- | :--- |
| Conceito novo | `valor in lista` pergunta à outra lista |
| Já sabe / sai sabendo | `if` com `append` (1.6), ids (2.3) / separa quem está nos dois lados |
| Arquivo | `who_played.py`; só a pergunta da linha 5 é dele |
| Dados | Brasil (2 de 3), Japão (2 de 2) e Tuvalu (0 de 4) |

Erros explicados: sem pergunta, erro de escrita, todo mundo entrou, ninguém entrou, o contrário e outros ids.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | A Íris mandou dois arquivos: o do ranking e um com todas as contas do jogo | No 2.3 ele pede só quem está no ranking. Com esse arquivo, a ilha não teria 4.100 contas sem nenhum ponto |
| E2 | Cada grão vale 100 contas: 182 no Brasil e 41 na ilha | O roteiro não dizia a escala; 41 grãos não cabem na ilha e dão para recolher um por um |
| E3 | São 50.000 fichas: Brasil 18.200, Japão 9.700, México 5.300 e Tuvalu 4.100 | A ilha precisa ficar em quarto lugar |
| E4 | A folha "Contar por grupo" ganhou uma conta rosa na terceira ilha, por edição local | O contador estava vazio, e um contador só nasce com o primeiro grão |
| E5 | Cada lista do desafio A tem só 2 países | Com 3, as colunas "Esperado" e "Saiu" ficavam uma em cima da outra |
| E6 | As cenas do tempo livre e as ligações entre os blocos do roteiro foram escritas pelo agente | O roteiro trazia só o resumo |

## Fora desta mudança
- EN e JA das cenas, a revisão-relâmpago da Lia (D5, sistema ainda não feito) e o episódio 2.5.
