# Proposta: episódio 1.7 completo, "O vento mistura as pessoas"

**Situação:** desenho dos desafios e do recuo aprovado pelo criador em 2026-12-29; falta ele jogar e aprovar. Segue o molde de `add-ch01-ep6`.

## O que muda
- **Episódio jogável da abertura ao gancho,** em `game/chapters/ch01_ep7.rpy`. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep7.md`.
- **Duas notas novas** do Guia Mangá: "dicionário" e "lista de dicionários".
- **O jogador cuida do recuo (decisão S1):** uma linha com `PieceSlot.max_indent` maior que 0 começa sem recuo e é recuada por ele. Tab recua a linha ativa, Shift+Tab desfaz, e os botões `→` e `←` ao lado da linha fazem o mesmo sem teclado, também em "Montar com blocos". Save feito antes desta mudança abre com o rascunho e sem recuo. Cada nível tem 4 espaços e aparece como guia visível. Linha sem `max_indent` continua com o recuo pronto, como até o 1.6. Numa linha que não recua, Tab segue indo para o próximo campo.
- **Correção no roteiro:** nas fichas das gêmeas, `"matches": 0` sem aspas, como o nível.

## Pontos de afinidade
Nenhuma escolha do 1.7 paga pontos (o diálogo diz "Nada aqui paga pontos").

## Desafio 1.7 A · dicionário
| Item | Decisão |
| :-- | :--- |
| Conceito novo | O campo é lido pelo nome da gaveta (a chave), não pela posição |
| Já sabe / sai sabendo | Lê uma lista por índice (1.5) / lê um dicionário pela chave |
| Arquivo | `card.py`, 3 linhas; só a 2 é dele, com o erro da fila |
| Dados | 3 fichas: Kiko (14, 3), e duas outras; escrever o número direto só passa numa |

```python
player = {"name": "Kiko", "level": 14, "matches": 3}
[matches = player[2]          ]   # certo: matches = player["matches"]
print(f"{player['name']}: level {player['level']}, {matches} matches")
```

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| `player[2]` | Gaveta não tem número, tem etiqueta (`KeyError: 2`) |
| `player[matches]` | Etiqueta sem aspas vira variável que não existe |
| `player["match"]` | A gaveta com esse nome não existe |
| `player["level"]` | Abriu a gaveta errada |
| `3` | Certo só para o Kiko |

## Desafio 1.7 B · lista de dicionários
| Item | Decisão |
| :-- | :--- |
| Conceito novo | O `for` passa de ficha em ficha e abre sempre a mesma gaveta |
| Já sabe / sai sabendo | Soma com `for` (1.6) / soma um campo de cada ficha da pilha |
| Arquivo | `stack.py`; a pilha, `total = 0` e o `for` vêm prontos; a linha de dentro é dele, em branco e sem recuo |
| Dados | 3 pilhas de 3 fichas: terraço (soma 44), gêmeas (soma 0) e ranking (soma 26). O mesmo tamanho deixa o número da linha do erro igual nas 3 |

```python
players = [{"name": "Kiko", "matches": 3}, ...]
total = 0
for player in players:
[                                   ]   # certo: (recuo) total = total + player["matches"]
print(f"{len(players)} players | matches: {total}")
```

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| Linha sem recuo | O `for` ficou sem corpo (`IndentationError`) |
| `players["matches"]` | Abriu a gaveta da pilha inteira, não da ficha |
| `total = player["matches"]` | Sobra só a última ficha (lembra o 1.6) |
| `player[matches]` | Etiqueta sem aspas |

Os dois desafios: Rank S com até 2 testes reprovados (regra dos desafios de 1 linha, `CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S`), e nenhum paga afinidade. O bloco certo é o 6º no A e o 5º no B: descer a lista, mesmo pulando o rascunho inicial, reprova 3 testes ou mais e tira o S.

## Ajuste em outro desafio
- **1.6 A:** a ordem dos blocos da linha de dentro mudou (em branco, zero, somar de novo). Antes, a mesma posição nas 2 linhas resolvia o desafio às cegas.


- **1.1 B, 1.3 A e 1.5 B:** ganharam 1 bloco errado cada, para descer a lista não dar Rank S e nenhuma posição servir para mais de um terço dos desafios.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | No CG do varal não entra sprite, e a roda no chão volta ao terraço | A Lia já aparece na ilustração |
| E2 | A Revisão da Lia fica de fora da cena 1 | Depende do sorteio (D5) |

## Fora desta mudança
- EN e JA das cenas, arte definitiva (terraço, CG do varal, 8 painéis) e episódio 1.8.
