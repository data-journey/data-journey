# Proposta: episódio 1.1 completo, "Bom dia, VISITOR"

**Situação:** feita com a autorização do criador para montar o episódio inteiro (2026-12-28); falta ele jogar e aprovar. É o modelo dos outros 8 episódios do Capítulo 1.

## O que muda
- **Episódio jogável do mapa ao gancho,** em `game/chapters/ch01_ep1.rpy`: 4 cenas, 7 menus, 5 rodas de perguntas, 2 desafios, chat, tempo livre e gancho. O texto é o de `openspec/specs/story-script/dialogue/ch01-ep1.md`.
- **Desafio B (f-string)** e 2 notas novas do Guia Mangá: "Variável e texto" e "f-string".
- **O Capítulo 0 continua no 1.1 de verdade.** No fim do 1.1, se o 1.2 não existir nesta versão, aparece um aviso em vez de travar.
- **Código dentro de fala** (entre crases) sai em fonte mono, também no café.

## Desafio 1.1 B · contrato
| Item | Decisão |
| :-- | :--- |
| Conceito novo | f-string: um valor dentro de um texto |
| Já sabe / sai sabendo | Guarda e lê uma variável (1.1 A) / escreve uma frase que serve para qualquer valor |
| Arquivo | `welcome.py`, 2 linhas: a 1 é do serviço, só de leitura; a 2 tem 1 pedaço editável |
| Dados | As 3 contas de teste da cena: `Test_01`, `Test_02`, `Capivara`. Exceção à regra das 5 tabelas, como no 1.1 A |
| Rank | S com até 2 testes reprovados (o capítulo usa 5; eram 3 até a auditoria de 2026-12-28); não paga afinidade |

```python
player_name = "Test_01"
print(["Welcome, player!"])
```
**Testes:** a mesma linha 2 roda uma vez para cada conta. A resposta é `f"Welcome, {player_name}!"`.

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| Texto fixo, ou campo vazio | Três contas, a mesma mensagem |
| Nome de uma conta escrito direto | As outras contas viraram Test_01 |
| Chaves sem o `f` | As chaves saíram impressas |
| `f` sem as chaves | Saiu a palavra, não o nome |
| Pedaços colados com `+` ou vírgula | As três vieram certas, mas o pedido é uma frase só |
| Vírgula, espaço ou ponto diferente | Comparar Esperado e Saiu |

**Dicas:** 1. cartão com buraco (Lia); 2. as duas marcas (Yara); 3. a f-string de outra mensagem (Lia).

## Escolhas feitas pelo agente
| # | Escolha | Motivo |
| :-- | :--- | :--- |
| E1 | S com até 2 reprovados no B | São 4 blocos errados: com 3, descer a lista um por um ainda daria S |
| E2 | Colar com `+` não passa, mesmo com a saída certa | Sem isso ele termina o desafio sem ver a f-string. A fala diz que o resultado está certo e por que refazer |
| E3 | A pergunta "Você viu tudo pela câmera?" virou fala antes das opções | No roteiro ela era o título do menu; sem ela, "Desde quando?" ficava solto |
| E4 | Corredor com cenário provisório próprio | A arte entra sozinha em `images/backgrounds/pixelneko_corridor.png` |
| E5 | Falas do desafio B escritas pelo agente, com as regras do `light-novel-writer` | O subagente só roda quando o criador pede |

## Fora desta mudança
EN e JA das cenas (depois do fechamento do texto), arte definitiva e episódio 1.2.
