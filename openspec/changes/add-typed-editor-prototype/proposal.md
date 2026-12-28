# Proposta: protótipo do editor digitado (desafio 1.1 A)

## Por quê
Digitar código é a maior dúvida técnica do Cap. 1: pode travar o jogo, rodar algo perigoso ou assustar o iniciante. O protótipo responde isso antes de produzir os outros 17 desafios. Decisões S1 a S4 em `openspec/changes/plan-python-chapters/gdd-bloco4.md`.

## O que precisa provar
1. Laço infinito para sozinho, e só o permitido roda, sem disco nem rede.
2. O erro do Python vira frase curta no idioma do jogador, com a linha marcada.
3. Digitar em um campo por linha funciona com acentos, `Tab`, `Enter`, copiar e colar.
4. "Montar com blocos" resolve o mesmo desafio, e trocar de modo guarda os dois rascunhos.
5. Salvar e carregar mantém o que foi digitado.
6. 2 iniciantes concluem o 1.1 A sem ajuda.

## Executor (feito)
O código roda no Python embutido do Ren'Py, em `game/engines/python_runner/`. Antes, passa por uma lista do que é permitido e ganha freios nos laços e nos valores.
- **Por que não um interpretador próprio:** seria maior e poderia ensinar um detalhe errado do Python.
- **Custo assumido:** cada comando de capítulo novo entra na lista com teste. `except`, classes e `import` ficam para o Cap. 2, com revisão de segurança própria.
- **Limite conhecido:** com 1 passo muito lento, a tela pode esperar até cerca de 1 s antes de o freio agir.

## Desafio 1.1 A · contrato (aprovado pelo criador em 2026-12-28)
| Item | Proposta |
| :-- | :--- |
| Conceito novo | Variável e texto. A f-string é do 1.1 B e não aparece aqui |
| Já sabe / sai sabendo | Sabe ler código do Cap. 0 / guarda um texto com nome e usa o nome no lugar do texto |
| Arquivo | `greeting.py`, 2 linhas, 1 pedaço editável em cada uma |
| Dados | Só o nome do jogador. É exceção à regra das 5 tabelas, porque a cena é sobre o nome dele |
| Rank | Regra comum, S com até 5 testes reprovados; não paga afinidade |

**Código inicial**, com o pedaço editável entre `[ ]`:
```python
player_name = ["VISITOR"]
print("Good morning,", ["VISITOR"])
```
Ele roda e mostra o problema da história: `Good morning, VISITOR`. A resposta é o nome entre aspas em cima e `player_name` embaixo.

**Testes, com "Esperado" e "Saiu":** o nome do jogador e, depois, o mesmo código com outro nome guardado. O segundo teste pega quem escreveu o próprio nome direto no `print`.

| Erro provável | O que o jogo mostra |
| :-- | :--- |
| Nome sem aspas | O Python procurou uma etiqueta com esse nome |
| Mudou só a linha 1 | O nome foi guardado, mas o `print` não olhou para ele |
| Nome escrito direto no `print` | Funciona para ele, não para a próxima pessoa |
| `"player_name"` entre aspas | Saiu o nome da etiqueta, não o que ela guarda |
| Linha 2 vazia ou com outro texto (acrescentado nos testes) | O `print` nem olhou para o que foi guardado |
| Outro nome na linha 1, como o da dica 3 (acrescentado nos testes) | O nome guardado não é o do crachá |
| Espaço ou maiúscula diferente | "Saiu" mostra os espaços como `·` |

**Dicas:** 1. etiqueta e conteúdo são coisas diferentes; 2. aspas no que é texto, sem aspas no que é etiqueta; 3. a linha 1 pronta e o começo da linha 2.
**Blocos:** `"<nome>"`, `<nome>` sem aspas, `player_name`, `"player_name"`, `"VISITOR"`.

**Teclado:** `Tab` muda de linha; `Enter` vai para a próxima e, na última, testa.

As falas passam pelo `light-novel-writer`, com a aprovação do criador.

## Fora de escopo
Cenas do 1.1, desafio B, Guia Mangá novo, arte final e versão para download. O protótipo abre só no modo de desenvolvimento.
