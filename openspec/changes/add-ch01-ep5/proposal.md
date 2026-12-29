# Proposta: episódio 1.5 completo, "O terceiro lugar pega ônibus"

**Situação:** feita com a autorização do criador para seguir depois do 1.4 (2026-12-28); falta ele jogar e aprovar. Segue o molde de `add-ch01-ep4`.

## O que muda
- **Episódio jogável da abertura ao gancho,** em `game/chapters/ch01_ep5.rpy`: a manhã de quarta no mapa (café opcional), 4 cenas, 4 rodas de perguntas, 2 desafios, chat, tempo livre e gancho. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep5.md`.
- **Duas notas novas** do Guia Mangá: "Lista e índice" e "Fatia de lista".
- **O protótipo do NekoSlack saiu do menu:** as conversas dele já estão nos episódios 1.1, 1.4 e 1.5.

## Desafio 1.5 A · lista e índice
| Item | Decisão |
| :-- | :--- |
| Conceito novo | O índice conta a partir do zero |
| Já sabe / sai sabendo | Escreve uma linha inteira (1.4) / pega uma pessoa da lista pela posição |
| Arquivo | `champion.py`, 3 linhas; a 2 é dele, com o erro da cena |
| Dados | Listas de 2, 4 e 3 pessoas |

```python
top_players = ["CometaRuim", "Kaiten9"]
[champion = top_players[1]]      # certo: top_players[0]
print(f"1st place: {champion}")
```

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| `[1]` | A coroa pousou no segundo de novo |
| `[-1]` | Entrou pela porta dos fundos |
| `"CometaRuim"` escrito à mão | O mesmo nome ganhou nos três dias |
| `(0)` | Parênteses chamam uma função |
| `[2]` | `IndexError`: a porta não existe |

## Desafio 1.5 B · fatia
| Item | Decisão |
| :-- | :--- |
| Conceito novo | A fatia para antes do segundo número |
| Já sabe / sai sabendo | Conta a partir do zero (1.5 A) / corta um pedaço da lista |
| Arquivo | `podium.py`, 3 linhas; a 2 é dele, com o erro da cena |
| Dados | Listas de 5, 4 e 3 pessoas, de outros dias |

```python
top_players = ["Mochi", "Rex", "Nina", "Tofu", "Boss"]
[podium = top_players[0:2]]      # certo: top_players[0:3]
print(podium)
```

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| `[0:2]` | Vieram duas pessoas para três molduras |
| `[0:4]` | O quarto colocado veio junto |
| `[1:3]` | O campeão ficou de fora |
| `[2]` | Veio uma pessoa sozinha |
| `[0, 3]` ou `[0-3]` | Na fatia vai `:` |

Os dois desafios: Rank S com até 2 testes reprovados (são 5 blocos em uma linha; eram 3 até a auditoria de 2026-12-28), e nenhum paga afinidade.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | Os arquivos dos desafios não mostram o nome do terceiro lugar | O nome do Zeca só pode aparecer quando a moldura acende |
| E2 | Uma linha por desafio, já preenchida com o erro da cena | Depois do 1.4, que pede duas linhas em branco, este respira antes dos laços do 1.6 |
| E3 | Mentora dos dois é a Lia, com todas as dicas | A Yara só aparece na cena 3, de surpresa |
| E4 | Zeca e o fórum aparecem como texto de tela, não no NekoSlack | O NekoSlack é da empresa, e o Zeca não sabe onde ele trabalha |
| E5 | A pergunta "`[0]` e `[0:1]` dão a mesma coisa?" virou "O índice zero e uma fatia de um só dão a mesma coisa?" | O Histórico leria os colchetes como variável |

## Fora desta mudança
- Revisão da Lia na abertura: depende do sorteio (D5 de `plan-python-chapters`).
- EN e JA das cenas, arte definitiva (telão apagado, corredor, gato de papelão e 8 painéis) e episódio 1.6.
