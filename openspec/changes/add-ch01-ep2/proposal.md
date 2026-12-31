# Proposta: episódio 1.2 completo, "Bem-vindo, espaço espaço LUNA"

**Situação:** feita com a autorização do criador para seguir depois do 1.1 (2026-12-28); falta ele jogar e aprovar. Segue o molde de `add-ch01-ep1`.

## O que muda
- **Episódio jogável da abertura ao gancho,** em `game/chapters/ch01_ep2.rpy`: 4 cenas, 5 escolhas, 4 rodas de perguntas, 2 desafios, chat, tempo livre e gancho. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep2.md`.
- **Dois desafios** e 2 notas novas do Guia Mangá: "Métodos de texto" e "Ler o erro".
- **Editor:** linhas prontas também depois do trecho editável, e o erro real do Python no terminal (só no desafio B).

## Desafio 1.2 A · métodos de texto
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Método de texto: `strip()` e `lower()`, com o resultado guardado de volta |
| Já sabe / sai sabendo | Põe um valor na frase (1.1 B) / limpa o valor antes de usar |
| Arquivo | `welcome.py`, 4 linhas: 1 e 4 só de leitura; 2 e 3 com 1 pedaço editável cada |
| Dados | Os 3 nomes do fórum, iguais aos da cena |

```python
player_name = "   LuNaStArR   "
player_name = [player_name]
player_name = [player_name]
print(f"Welcome, {player_name}!")
```
**Resposta:** um método em cada linha, em qualquer ordem. Os dois na mesma linha também passam.

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| Nada mudou | Entrou e saiu igual |
| Sobrou espaço, ou letra maiúscula | Qual dos dois métodos falta |
| `player_name.strip` sem parênteses | Você só apontou para a tesoura |
| `strip(player_name)` | O método vem depois do ponto |
| Aspas em `player_name` | A palavra foi limpa, não o nome |
| Nome escrito direto | As três contas ficaram iguais |

## Desafio 1.2 B · ler o erro
| Item | Decisão |
| :-- | :--- |
| Conceito novo | Ler o erro de baixo para cima: o nome desconhecido e o número da linha |
| Já sabe / sai sabendo | Escreve as 3 linhas do episódio / acha e conserta um `NameError` sozinho |
| Arquivo | `resend.py`, 5 linhas: a 1 é só de leitura; as outras 4 são editáveis |
| Erros plantados | Linha 4: `player_nome`. Linha 5: `Message` com maiúscula, que só aparece depois do primeiro conserto |

```python
player_name = "   LuNaStArR   "
player_name = [player_name.strip()]
player_name = [player_name.lower()]
message = [f"Welcome, {player_nome}!"]
print([Message])
```
**Terminal:** as 4 linhas que o Python mostra de verdade, em inglês. O editor não marca a linha com erro: achar pelo número é a lição.

Os dois desafios: Rank S com até 5 testes reprovados, e nenhum paga afinidade.

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | Segundo erro no desafio B, fora do roteiro | O nome do primeiro já aparece na cena. Só o segundo prova que ele aprendeu a ler |
| E2 | O jogo corta o "Did you mean" do Python | A sugestão entregaria a resposta |
| E3 | "(Para o notebook)" nas opções "Desculpa" e "Fala mais baixo" | Sem o título do menu, parecia que ele falava com a Lia |
| E4 | Sem crases na pergunta sobre strip e lower | A roda de perguntas mostra o texto puro |
| E5 | Falas dos desafios escritas pelo agente, com as regras do `light-novel-writer` | O subagente só roda quando o criador pede |
| E6 | Mesa da Yara e bancada da Lia no cenário da sala de dados | O roteiro põe as duas na mesma sala |

## Fora desta mudança
- Revisão da Lia, opcional na cena 1: depende do sistema de sorteio (D5 de `plan-python-chapters`).
- EN e JA das cenas, arte definitiva e episódio 1.3.
