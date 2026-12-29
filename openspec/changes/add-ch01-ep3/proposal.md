# Proposta: episódio 1.3 completo, "Trinta mil e cinquenta aplausos"

**Situação:** feita com a autorização do criador para seguir depois do 1.2 (2026-12-28); falta ele jogar e aprovar. Segue o molde de `add-ch01-ep2`.

## O que muda
- **Episódio jogável da manhã no mapa ao gancho,** em `game/chapters/ch01_ep3.rpy`: 4 cenas, 4 rodas de perguntas, 2 desafios, chat, tempo livre e gancho. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep3.md`.
- **Escolha lembrada:** `ch01_bad_news` guarda `direct`, `joke` ou `private`, para o 1.9 e o 4.5.
- **Dois desafios** e 2 notas novas do Guia Mangá: "Tipos e int()" e "Comparação: True ou False".
- **Peça compartilhada:** `FixedCasesEngine` (`game/engines/core/fixed_cases.py`) roda o mesmo arquivo uma vez por caso. Os desafios 1.1 B, 1.2 A e 1.2 B passaram a usá-la.

## Desafio 1.3 A · tipos e `int()`
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Texto e número são tipos diferentes; `int()` converte |
| Já sabe / sai sabendo | Limpa um texto antes de usar (1.2 A) / converte antes de somar |
| Arquivo | `total.py`, 4 linhas; só a 3 é editável |
| Dados | Três dias de vendas: 300 e 50 (os da cena), 120 e 80, 75 e 1 |

```python
store_a = "300"
store_b = "50"
total = [store_a + store_b]
print(f"total = {total}")
```
**Resposta:** `int(store_a) + int(store_b)`.

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| Sem `int()` | Os dois lados ainda são texto |
| `int(store_a + store_b)` | O `int()` chegou depois da cola |
| Só um lado convertido | Número de um lado, papel do outro |
| Aspas nos nomes | O `int()` recebeu uma palavra |
| `350` escrito direto | Todo dia vendeu igual |

## Desafio 1.3 B · comparação e booleano
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Uma comparação responde `True` ou `False`, e a resposta se guarda |
| Já sabe / sai sabendo | Tem o total certo (1.3 A) / pergunta ao Python se a meta foi batida |
| Arquivo | `goal.py`, 4 linhas; só a 3 é editável |
| Dados | Meta 500, com totais de 350, 500 e 620 |

```python
total = 350
goal = 500
goal_reached = ["depends"]
print(f"goal_reached = {goal_reached}")
```
**Resposta:** `total >= goal`. Formas equivalentes, como `goal <= total`, também passam.

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| `>` | A meta exata também conta |
| `==` | 620 passou da meta e saiu "não" |
| `<=` ou `<` | O símbolo está virado |
| `=` | Um igual guarda, dois perguntam |
| `=>` | A ordem do símbolo está trocada |
| `False` escrito direto | A mesma resposta para três dias |

Os dois desafios: Rank S com até 3 testes reprovados, e nenhum paga afinidade.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | Limite do Rank S em 3, não em 5 | Há uma linha só, com 4 blocos errados: com 5, testar todos ainda daria S |
| E2 | A Lia dá todas as dicas do desafio A | Os dois estão embaixo da mesa; a Yara está em cima |
| E3 | O arquivo do desafio B começa com `"depends"` | Vem da fala da Lia: "A gente já tentou 'depende'" |
| E4 | Sem crases nas perguntas das rodas | A roda mostra o texto puro |
| E5 | Falas dos desafios escritas pelo agente, com as regras do `light-novel-writer` | O subagente só roda quando o criador pede |

## Fora desta mudança
- EN e JA das cenas, arte definitiva (sala de reunião, corredor e 8 painéis) e episódio 1.4.
