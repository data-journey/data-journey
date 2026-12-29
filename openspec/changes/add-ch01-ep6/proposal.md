# Proposta: episódio 1.6 completo, "Mil e duzentos, menos alguém"

**Situação:** feita com a autorização do criador para seguir depois do 1.5 (2026-12-28); falta ele jogar e aprovar. Segue o molde de `add-ch01-ep5`.

## O que muda
- **Episódio jogável da abertura ao gancho,** em `game/chapters/ch01_ep6.rpy`: 4 cenas no lobby à noite, 5 rodas de perguntas (a segunda muda conforme quem ele chama), 2 desafios, chat, tempo livre e gancho. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep6.md`.
- **Uma nota nova** do Guia Mangá, "append com filtro"; a do Capítulo 0 sobre o acumulador reabre antes do desafio A.
- **Linhas prontas entre as linhas do jogador:** `PieceSlot.lines_above`, só de leitura. O `for` fica entre a linha 2 e a linha 4.
- **A luz que apaga:** a imagem `lights_out` cobre cenário e personagens, nunca a caixa de texto.
- **O relógio do NekoCode segue a cena:** cada desafio diz a sua hora (`clock`); antes era sempre 14:20.
- **Lobby à noite provisório:** o cenário de dia escurecido, com a noite pintada nos vidros (`pixelneko_lobby_night_window.svg`).

## Pontos de afinidade
Só "Quem ele chama primeiro" paga: +1 para a Yara ou +1 para a Lia. Chamar o gato não paga, e a escolha volta sem ele.

## Desafio 1.6 A · `for` com soma
| Item | Decisão |
| :-- | :--- |
| Conceito novo | O total nasce antes do laço, uma vez só |
| Já sabe / sai sabendo | Reconhece um acumulador em blocos (Cap. 0) / escreve o começo do acumulador |
| Arquivo | `total.py`, 6 linhas; a 2 e a 4 são dele, com o erro da cena na 4 |
| Dados | Listas de 3, 2 e 3 horas; a primeira termina em 45 |

```python
new_players = [30, 20, 45]
[                    ]           # certo: total = 0
for players in new_players:
    [total = 0       ]           # certo: em branco
    total = total + players
print(f"total = {total}")
```

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| O zero continua dentro | Sobra só a última hora |
| Tirou o zero e não pôs em lugar nenhum | A linha 5 soma num `total` que não existe |
| Somou também na linha 4 | Deu o dobro |
| `total = 1` | Começou com gente que não existe |
| `total == 0` | `==` pergunta, `=` guarda |

## Desafio 1.6 B · `append` com filtro
| Item | Decisão |
| :-- | :--- |
| Conceito novo | `append` põe um item no fim da lista |
| Já sabe / sai sabendo | Lê uma lista pronta (1.5) / monta uma lista só com quem passa no `if` |
| Arquivo | `party.py`, 6 linhas; a 2 e a 5 são dele, em branco |
| Dados | Partidas de 5, 2 e 2 contas; na última, ninguém jogou |

```python
matches_today = [3, 0, 12, 0, 1]
[                    ]           # certo: played = []
for matches in matches_today:
    if matches > 0:
        [                    ]   # certo: played.append(matches)
print(f"{len(played)} played: {played}")
```

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| Sem a lista vazia | Todo mundo na porta e cadê a festa |
| `played = played.append(matches)` | O `append` não devolve nada |
| `played = [matches]` | Cada um que entra expulsa a festa inteira |
| `played + matches` | Aqui não se soma, se abre a porta |
| `append(matches)` | Porta solta no meio da rua |

Os dois desafios: Rank S com até 5 testes reprovados, e nenhum paga afinidade. O enunciado diz o resultado e quais linhas mudam; onde pôr o zero é a dica 2.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | Os desafios usam listas pequenas; 968 e 1.200 só aparecem na cena | Dá para conferir a conta de cabeça, e o desafio não estraga a virada |
| E2 | O arquivo avisa que a lista real "roda depois" | Explica por que o resultado do teste não é 968 |
| E3 | Mentora do A é a Yara, e ela só fala do código | Ele está sozinho no lobby, e ela ainda não sabe de que conta se trata |
| E4 | O `if` do desafio B já vem pronto | O filtro é revisão do 1.3 e do 1.4; o novo é só o `append` |
| E5 | O recuo da linha já vem pronto | Decisão S1: o jogador só cuida do recuo a partir do 1.7 |

## Fora desta mudança
- EN e JA das cenas, arte definitiva (lobby à noite com o telão, escada de emergência e 4 painéis) e episódio 1.7.
