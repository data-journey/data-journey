# GDD · Bloco 3: currículo

**Situação:** ABERTO. C1 e C2 aprovadas em 2026-12-28; C3 a C5 esperam o criador.

## 1. Decisões
| # | Decisão | Recomendação | Situação |
| :-- | :--- | :--- | :--- |
| C1 | Desafios que cobravam 2 conceitos (2.1 B, 3.1 A, 3.2 A, 3.3 B, 3.8 A, 5.5 A) | Cobrar 1; o resto já vem escrito e explicado | **Aprovada** em 2026-12-28 |
| C2 | Conceitos que faltavam: `COUNT(DISTINCT)`, `UPDATE`/`DELETE`, transação, `with open` | Conceitos de apoio em 3.4, 3.7, 3.8 e 2.6, sem capítulo novo | **Aprovada** em 2026-12-28 |
| C3 | Motor de SQL dos Caps. 3 e 4 | Interpretador próprio em Python puro (seção 2) | Pendente |
| C4 | Python em Cap. 1 (9 episódios, até funções) e Cap. 2 (9 episódios) — P1 | Confirmar: o roteiro inteiro já segue essa divisão | Pendente |
| C5 | Liberação da área de Estudos — P3 | Cada assunto abre quando o episódio dele termina; links oficiais ficam sempre abertos | Pendente |

## 2. Prova técnica de SQL (2026-12-28)
**Pergunta:** o jogo consegue rodar o SQL dos Caps. 3 e 4 sem `sqlite3`, que o Python do Ren'Py não traz?

| | Interpretador próprio | SQLite do sistema, por `ctypes` |
| :-- | :--- | :--- |
| Roda no Python do SDK 8.6.2 (Windows) | Sim | Sim (`winsqlite3.dll`) |
| Linux, Mac, Web e Android | Não testado; usa só biblioteca padrão | Não testado; depende da biblioteca de cada sistema |
| `QUALIFY` (4.4) | Sim | **Não:** erro de sintaxe |
| Ler arquivo como tabela (4.1) | Sim, simulado | Precisaria de uma camada nossa |
| Mensagem de erro | Nossa, em português | Em inglês, do SQLite |
| Consulta que trava o jogo | Limite de passos: parou em cerca de 2,5 s | Exigiria um limite à parte |
| Custo | Cerca de 390 linhas no protótipo; manter e testar é por nossa conta | Pouco código, mais 1 binário por plataforma |

**Como foi medido**
- 25 consultas cobrindo os Caps. 3 e 4 sobre 3 tabelas sorteadas (300, 1.500 e 1.500 linhas), comparadas com o `sqlite3` do Python comum: **25 iguais**.
- `QUALIFY`, datas, arquivo como tabela, chave repetida, `NOT NULL`, `ROLLBACK`, `UPDATE` e `DELETE` foram conferidos à parte, porque são poucos casos e o SQLite não tem todos.
- A consulta mais lenta levou perto de 0,9 s no Python do SDK (subconsulta que depende da linha de fora). Com as tabelas pequenas dos desafios deve ser bem menos.

**Limites do protótipo**
- Só entende o SQL que o jogo ensina. Não tem `RIGHT JOIN`, `UNION` nem moldura de janela (`ROWS BETWEEN`).
- Algumas mensagens de erro ainda são ruins (ex.: consulta que termina em `WHERE`).
- O código segue como rascunho, fora do jogo. A versão final precisa ser dividida em módulos pequenos e ter testes, com limite de passos menor para a tela não congelar.

**Recomendação:** interpretador próprio. Se C3 for aprovada, trocar `sqlite3` por ele em `AGENTS.md`, `openspec/config.yaml`, `in-game-tech-engines`, `game-concept` e na skill `renpy-dev`.
