# Proposta: episódio 1.4 completo, "Sentimos sua falta", e o Bond Event Lia 1

**Situação:** feita com a autorização do criador para seguir depois do 1.3 (2026-12-28); falta ele jogar e aprovar. Segue o molde de `add-ch01-ep3`.

## O que muda
- **Episódio jogável da abertura ao gancho,** em `game/chapters/ch01_ep4.rpy`: 3 cenas, 4 rodas de perguntas, 2 desafios, chat, tempo livre e gancho. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep4.md`.
- **Bond Event Lia 1,** em `game/chapters/bond_lia_1.rpy`, com convite. O 1.4 é o primeiro episódio que pode convidar, e até aqui só havia uma cena provisória. O protótipo do tempo livre saiu.
- **Primeiras linhas inteiras:** o jogador escreve a linha toda; o recuo já vem pronto (S1). Cada linha aceita até 40 letras.
- **Blocos:** uma linha que começa vazia aparece como "(em branco)".
- **Uma nota nova** do Guia Mangá: "and, or e not". O desafio A reabre a nota de `if` / `elif` do Cap. 0.

## Desafio 1.4 A · `if` / `elif`
| Item | Decisão |
| :-- | :--- |
| Conceito novo | `elif`: uma pergunta a mais, feita só quando a de cima falhou |
| Já sabe / sai sabendo | Compara e guarda a resposta (1.3 B) / escreve um ramo inteiro |
| Arquivo | `status.py`, 8 linhas; a 4 e a 5 são dele, em branco |
| Dados | 2, 0, 7 e 8 dias fora |

```python
days_away = 2
if days_away <= 1:
    status = "ACTIVE"
[elif days_away <= 7:]
    [status = "RESTING"]
else:
    status = "LOST"
print(f"status = {status}")
```

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| Outro `if` | A conversa recomeça e apaga a primeira resposta |
| Sem `:` | Faltam os dois-pontos |
| `else if` ou `else:` | O `else` não pergunta nada |
| `< 7` | Sete dias ainda é uma semana |
| `status == ` | Dois iguais perguntam, um guarda |
| `RESTING` sem aspas | O Python procura uma variável |

## Desafio 1.4 B · `and` / `or` / `not`
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Juntar duas respostas: `and` exige as duas |
| Já sabe / sai sabendo | Escreve uma linha inteira (1.4 A) / escreve uma regra com duas condições |
| Arquivo | `active.py`, 6 linhas; a 4 (em branco) e a 5 são dele |
| Dados | Só a foto (0 partidas), 1 partida, jogou ontem, veterano há 30 dias fora |

```python
days_away = 0
matches = 0
recent_login = days_away <= 1
[has_played = matches > 0]
active = [recent_login and has_played]
print(f"active = {active}")
```

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| Só `recent_login` | O cara da foto continua atleta |
| `or` | Basta uma coisa e ele abre |
| Só `has_played` | O veterano sumiu faz um mês |
| `>= 0` | Nenhuma partida contou como partida |
| `&&` ou `&` | Em Python se escreve a palavra |

Os dois desafios: Rank S com até 5 testes reprovados, e nenhum paga afinidade.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | No desafio A a última resposta é `LOST`; o resumo dizia `AWAY` | Na cena, a Yara só troca a palavra no fim. Usar `AWAY` antes estragaria o gesto dela |
| E2 | Mentora do desafio B é a Lia | "Esse caso é meu!" |
| E3 | Bond Event Lia 1 escrito pelo agente, a partir do resumo e das falas-chave de `ch01.md` | Sem ele, o convite do 1.4 tocaria uma cena provisória |
| E4 | No Bond Event ela não fala em código colado | Isso só sai em 2.7 (ponta solta 2 de `review.md`) |
| E5 | Sem crases nas perguntas das rodas | A roda mostra o texto puro |

## Fora desta mudança
- Revisão da Lia no tempo livre: depende do sorteio (D5 de `plan-python-chapters`).
- EN e JA das cenas, arte definitiva (sala de servidores, copa e 4 painéis) e episódio 1.5.
