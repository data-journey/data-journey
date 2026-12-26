# Delta Spec: Trio de Desafios do Notebook (Cap. 0)

> Desenho aprovado pelo criador em 2026-12-23. Conteúdo exato (itens, bugs, falas) é proposta inicial, a validar no playtest.

## ADDED Requirements

### Requirement: Sequência de 3 desafios no Notebook
O Notebook do Cap. 0 DEVE apresentar 3 desafios em sequência, um conceito novo por desafio, sempre sobre a tabela canônica `items`:

| # | Conceito | Formato | Entrada → Saída de habilidade |
| :--- | :--- | :--- | :--- |
| 1 | Condição (`IF/ELSE`) e ordem das regras | Regras clicáveis (existente, `BackpackFilterEngine`) | — → decidir `LOCK_SSR`/`KEEP`/`SELL` por raridade |
| 2 | Repetição (`for`) com acumulador | Blocos clicáveis | condição → repetir uma regra para cada item e somar |
| 3 | Ler e consertar código real | Código Python de 1–2 funções, correção por clique | condição + laço → achar e corrigir o erro |

#### Scenario: Avançar entre desafios
- **GIVEN** que o jogador concluiu um desafio (qualquer Maestria)
- **WHEN** a tela de resultado fecha
- **THEN** uma ponte curta de diálogo (≤ 6 falas) DEVE levar ao próximo desafio
- **AND** o progresso DEVE ser salvo entre os desafios (Save/Load e rollback seguros)

### Requirement: Testar antes de entregar nos 3 desafios
Os 3 desafios DEVEM seguir o mesmo fluxo do desafio 1: **Testar** roda a solução e mostra o resultado por caso (`✓`/`✗`, esperado x obtido) sem contar como entrega; **Entregar** só fica disponível depois de um teste sem edição pendente.

#### Scenario: Entregar sem testar
- **GIVEN** qualquer um dos 3 desafios
- **WHEN** o jogador ainda não testou, ou editou algo depois do último teste
- **THEN** a entrega DEVE ficar bloqueada até ele rodar **Testar** de novo
- **AND** a Maestria vem da maior dica usada (`compute_mastery_rank`); nos desafios 2 e 3, com 0 dicas e **mais de 5** testes reprovados (`max_failed_tests_for_s = 5`) o Rank cai de S para A (anti força bruta). Até 5 testes reprovados não muda nada.

### Requirement: Desafio 2 — Laço `for` com acumulador (contrato de nível)
Conteúdo fechado pelo `level-design` em 2026-12-23 (proposta a validar no playtest). Motor `LoopSumEngine(BaseChallengeEngine)` + `LoopSumSession(ChallengeSessionBase)`, `challenge_id = "ch00_loop_sum"`, `mode = "loop_blocks"`, `mentor_id = "lia"`, `dataset_refs = ["items"]`, dados = `CH00_BACKPACK_ITEMS` na ordem do dataset (101, 102, 201, 301, 401).

#### Level Contract
| Campo | Conteúdo |
| :--- | :--- |
| **Objetivo e fantasia** | O filtro do desafio 1 decidiu o que vender; agora o financeiro quer saber **quanto ouro a venda rende**. O jogador monta `sell_total(items)` para somar o `sell_gold` dos itens `SELL` (raridade `C`). Resultado esperado: **`35`** (10 + 25). |
| **Entrada → saída de habilidade** | Entra sabendo escrever uma condição (`IF`) sobre `rarity`. Sai sabendo que **o que está dentro do `for` repete uma vez por item**, e que por isso o acumulador nasce antes do laço e o `return` vem depois dele. |
| **Estado inicial (atrito de 1º clique)** | Rascunho com 2 erros: condição `!= "SSR"` (soma escudo e arco) e `total = 0` dentro do laço. O 1º **Testar** mostra `SUMS_KEPT_ITEMS` (erro já familiar do desafio 1); corrigida a condição, o 2º **Testar** mostra o *Ten*: o total nunca acumula (`10, 25, 0, 0, 0`) → `ACCUMULATOR_RESET`. |
| **Modos de falha** | 6 códigos, tabela abaixo, um por slot errado, com prioridade fixa. |
| **Escada de dicas** | 3 níveis, tabela abaixo (conceito → andaime → cola). |
| **Maestria e replay** | `compute_mastery_rank(max_hint_tier, failed_attempts, 5)`: 0 dicas = S (A se > 5 testes reprovados), dica 1–2 = A, dica 3 = B. Replay usa `is_replay` + `apply_challenge_mastery` (só sobe Rank, sem pagar de novo). |

#### Esqueleto fixo e slots
> **Atualização 2026-12-25 (vale sobre a interação descrita abaixo; chaves, opções e respostas não mudaram):** as 3 telas e o treino usam a mesma IDE (`dj_ide_window` + `dj_code_editor` + `dj_line_picker` + `dj_terminal_*`). Todo desafio se edita igual: clicar numa linha ► abre as versões dela ali mesmo. Saíram os ajustes S1–S4, as setas ◄ ►, as linhas-fantasma e as tags; o arquivo do desafio 3 é numerado de 1 a 13. Contrato: `CodeEditorSession` (`game/engines/core/code_editor.py`). Detalhes: `openspec/changes/add-notebook-os-frame/proposal.md`.

O código aparece em fonte mono, só leitura, com 4 slots clicáveis. Slots de **posição** (S1, S4) mostram o bloco numa das duas posições; a posição vazia vira uma linha-fantasma tracejada (`· · ·`, sem texto de código) para o código não pular de lugar. Clicar no bloco ou na fantasma alterna a posição. Slots de **opção** (S2, S3) ciclam com `◄ ►`.

```text
def sell_total(items):
    [S1 · BEFORE_LOOP]
    for item in items:
        [S1 · INSIDE_LOOP]
        if [S2]:
            [S3]
        [S4 · INSIDE_LOOP]
    [S4 · AFTER_LOOP]
```

| Slot | Chave do rascunho | Opções (texto exibido = token, nesta ordem de ciclo) | Correta |
| :--- | :--- | :--- | :--- |
| S1 | `init_position` | `BEFORE_LOOP` / `INSIDE_LOOP` (o bloco exibe `total = 0`) | `BEFORE_LOOP` |
| S2 | `condition` | `item["rarity"] == "C"` / `item["rarity"] == "SSR"` / `item["rarity"] != "SSR"` | `item["rarity"] == "C"` |
| S3 | `operation` | `total += item["sell_gold"]` / `total += 1` / `total = item["sell_gold"]` | `total += item["sell_gold"]` |
| S4 | `return_position` | `AFTER_LOOP` / `INSIDE_LOOP` (o bloco exibe `return total`) | `AFTER_LOOP` |

- `default_submission()` = `{"init_position": "INSIDE_LOOP", "condition": 'item["rarity"] != "SSR"', "operation": 'total += item["sell_gold"]', "return_position": "AFTER_LOOP"}` (rascunho em `dict` de `str`, save-safe).
- Combinação correta única (verificada nas 36 combinações: nenhuma outra dá total final `35` nem o mesmo rastro).

Código exibido no rascunho inicial e na solução:

```python
# rascunho inicial                     # solução
def sell_total(items):                 def sell_total(items):
    · · ·                                  total = 0
    for item in items:                     for item in items:
        total = 0                              · · ·
        if item["rarity"] != "SSR":            if item["rarity"] == "C":
            total += item["sell_gold"]             total += item["sell_gold"]
        · · ·                                  · · ·
    return total                           return total
```

#### Avaliação e rastro por item
- O motor **simula** o rascunho em Python puro por tabelas de despacho (predicado por condição, operação por token), sem `exec`/`eval`. Com `init_position = INSIDE_LOOP`, `total = 0` roda no início de cada iteração, antes do `if`. Com `return_position = INSIDE_LOOP`, a função devolve `total` no fim da 1ª iteração.
- `rows_preview` = 1 linha por item: `item_name`, `rarity`, `entered_if` (`ENTERED_YES` / `ENTERED_NO` / `SKIPPED` quando a iteração não rodou), `total_after`, `expected_entered`, `expected_total_after`, `status` (`PASS` se entrou-no-if e total batem com o esperado; `SKIPPED` conta como `FAIL`). Mais um resumo: `final_total` x `expected_final_total = 35`.
- Rótulos da coluna "entrou no if?": pt_br `sim` / `não` / `não rodou`; en `yes` / `no` / `skipped`; ja `はい` / `いいえ` / `未実行`. Status sempre com ícone (`✓ PASS` / `✗ FAIL`), nunca só cor.

Rastro esperado (solução) e rastros dos erros mais prováveis:

| Item | rarity | Esperado: entrou / total | Rascunho inicial | Só `ACCUMULATOR_RESET` | `TOTAL_OVERWRITTEN` | `COUNTS_INSTEAD_OF_SUM` | `RETURN_INSIDE_LOOP` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Broken Wooden Stick | C | sim / 10 | sim / 10 | sim / 10 | sim / 10 | sim / 1 | sim / 10 |
| Slime Jelly | C | sim / 35 | sim / 25 | sim / 25 | sim / 25 | sim / 2 | não rodou |
| Silver Knight Shield | R | não / 35 | sim / 250 | não / 0 | não / 25 | não / 2 | não rodou |
| Moonlight Bow | SR | não / 35 | sim / 900 | não / 0 | não / 25 | não / 2 | não rodou |
| Astral Dragon Blade | SSR | não / 35 | não / 0 | não / 0 | não / 25 | não / 2 | não rodou |
| **return** | | **35** | **0** | **0** | **25** | **2** | **10** |

Outros finais: `SUMS_SSR` (só S2 errado) = `5000`; `SUMS_KEPT_ITEMS` com S1 certo = `1185`.

#### Códigos de erro (diagnóstico por slot, em ordem de prioridade)
O motor detecta todos os slots errados e devolve **o primeiro da tupla de prioridade**. A ordem põe primeiro o que torna o rastro ilegível, depois o erro de condição já conhecido do desafio 1, depois o *Ten*.

| Prioridade | Código | Dispara quando | Mentora + expressão |
| :--- | :--- | :--- | :--- |
| 1 | `RETURN_INSIDE_LOOP` | `return_position == INSIDE_LOOP` | `yara` + `smug` |
| 2 | `SUMS_SSR` | `condition == 'item["rarity"] == "SSR"'` | `yara` + `shock` |
| 3 | `SUMS_KEPT_ITEMS` | `condition == 'item["rarity"] != "SSR"'` | `yara` + `explaining` |
| 4 | `ACCUMULATOR_RESET` | `init_position == INSIDE_LOOP` | `lia` + `panic` |
| 5 | `TOTAL_OVERWRITTEN` | `operation == 'total = item["sell_gold"]'` | `lia` + `explaining` |
| 6 | `COUNTS_INSTEAD_OF_SUM` | `operation == 'total += 1'` | `lia` + `grin` |

Falas (nenhum texto dos desafios leva o nome de quem fala; o painel mostra a mentora):

- **`RETURN_INSIDE_LOOP`**
  - pt_br: "O `return` tá dentro do `for`. A função entrega o total no primeiro item e vai embora. Os outros quatro nem foram olhados."
  - en: "Your `return` is inside the `for`. The function hands back the total after the first item and leaves. The other four never got checked."
  - ja: "`return` が `for` の中にあるわ。1個目で total を返して終わり。残りの4個は見てもいないわよ。"
- **`SUMS_SSR`**
  - pt_br: "Você tá somando a Astral Dragon Blade?! A espada trancada vale 5000 de ouro e NÃO vai pra venda. A condição pegou justo ela."
  - en: "You're adding the Astral Dragon Blade?! That locked sword is worth 5,000 gold and is NOT for sale. Your condition grabbed exactly that one."
  - ja: "アストラルドラゴンブレードを足してるの！？ロック中の5000ゴールドの剣は売らないのよ。その条件、よりによってそれを拾ってる。"
- **`SUMS_KEPT_ITEMS`**
  - pt_br: "O escudo e o arco entraram no `if`. Eles são KEEP, ficam na mochila. Na soma só entra o que o filtro mandou vender."
  - en: "The shield and the bow got into the `if`. They're KEEP, they stay in the backpack. Only what the filter marked for sale goes into the sum."
  - ja: "盾と弓が `if` に入ってる。あれは KEEP、バッグに残すもの。合計に入れるのは、フィルターが売ると決めたものだけ。"
- **`ACCUMULATOR_RESET`**
  - pt_br: "Olha a coluna do total: ela nunca acumula, cada item começa do zero! O `total = 0` tá dentro do `for`, então o placar reseta toda rodada. Tipo perder o combo a cada golpe!"
  - en: "Look at the total column: it never adds up, every item starts from zero! `total = 0` is inside the `for`, so the score resets every round. Like losing your combo on every hit!"
  - ja: "total の列を見て！全然たまってない、毎回ゼロからだよ！`total = 0` が `for` の中にあるから、毎ラウンドスコアがリセットされてるの。一撃ごとにコンボが切れてるみたい！"
- **`TOTAL_OVERWRITTEN`**
  - pt_br: "Quase! O total pulou de 10 pra 25 em vez de ir pra 35. O `=` troca o valor velho pelo novo. Pra juntar com o que já tinha, a conta é outra."
  - en: "So close! The total jumped from 10 to 25 instead of going to 35. `=` swaps the old value for the new one. To pile onto what you already had, you need a different operation."
  - ja: "惜しい！total が 35 じゃなくて 10 から 25 に飛んじゃった。`=` は古い値を新しい値に入れ替えるだけ。今までの分に足すなら、別の書き方だよ。"
- **`COUNTS_INSTEAD_OF_SUM`**
  - pt_br: "Deu 2! Dois itens vendidos, certinho. Só que o financeiro pediu ouro, não quantidade. Cada item tem que somar o próprio `sell_gold`."
  - en: "You got 2! Two items sold, spot on. Except finance asked for gold, not a head count. Each item has to add its own `sell_gold`."
  - ja: "2になった！売るのは2個、そこは正解。でも経理が聞いてるのは個数じゃなくてゴールドだよ。アイテムごとに自分の `sell_gold` を足さなきゃ。"

#### Título, enunciado e pré-teste
- **Título** (≤ 28 caracteres, o chip "DESAFIO 2 DE 3" já diz o capítulo) — pt_br: "Quanto Rende a Venda?" · en: "How Much Does It Sell For?" · ja: "売ればいくら？"
- **Enunciado** (igual a `game/engines/screenplay/chapter_00.py`; `/` = quebra de linha) — pt_br: 'O financeiro quer saber quanto ouro entra vendendo só os itens C da mochila. / Resultado certo: `sell_total(items)` devolve 35 (10 + 25). / A função já vem pronta, mas soma errado: clique nas linhas com ►, troque só as erradas e teste.' · en: 'Finance wants to know how much gold comes in from selling only the backpack's C items. / Right result: `sell_total(items)` returns 35 (10 + 25). / The function is already written but adds up wrong: click the ► lines, change only the wrong ones and test.' · ja: '経理が知りたいのは、バッグのCアイテムだけを売ったときのゴールド。 / 正解：`sell_total(items)` が 35（10 + 25）を返す。 / 関数はもうあるけど計算がおかしい。► の行をクリックして、間違っている行だけ直してテストしよう。'
- **Pré-teste** (`lia` + `grin`) — pt_br: "Já deixei a função montada, do jeito que eu faria às três da manhã. Roda ▶ TESTAR LAÇO e acompanha o total item por item!" · en: "I already put the function together, the way I'd write it at 3 a.m. Hit ▶ TEST LOOP and follow the total item by item!" · ja: "リア：関数はもう組んでおいたよ、深夜3時の私が書くとこんな感じ。▶ テスト を押して、total をアイテムごとに追ってみて！"

#### Escada de dicas
| Nível | Mentora + expressão | pt_br | en | ja |
| :--- | :--- | :--- | :--- | :--- |
| 1 (conceito) | `lia` + `explaining` | "Pensa no auto-battle: tudo que tá dentro do `for` roda de novo pra cada item. O placar começa uma vez só, e você só olha o resultado quando a luta acaba." | "Think auto-battle: everything inside the `for` runs again for every item. The score starts once, and you only check the result when the fight is over." | "リア：オートバトルで考えて！`for` の中のものはアイテムごとに毎回動くの。スコアを0にするのは最初の1回だけ、結果を見るのはバトルが終わってから！" |
| 2 (andaime) | `yara` + `explaining` | "`total = 0` vai antes do `for`. `return total` vai depois. Sobra escolher a condição, só o que o filtro manda vender, e uma operação que some ouro." | "`total = 0` goes before the `for`. `return total` goes after it. What's left: a condition that only lets through what the filter sells, and an operation that adds gold." | "ヤラ：`total = 0` は `for` の前、`return total` は後。残りは、フィルターが売るものだけを通す条件と、ゴールドを足す処理を選ぶこと。" |
| 3 (cola) | `lia` + `grin` | 'Cola! `total = 0` antes do `for` · `if item["rarity"] == "C":` · `total += item["sell_gold"]` · `return total` depois do `for`. Testa!' | 'Cheat sheet! `total = 0` before the `for` · `if item["rarity"] == "C":` · `total += item["sell_gold"]` · `return total` after the `for`. Test it!' | 'リア：カンニングペーパー！`for` の前に `total = 0` ・ `if item["rarity"] == "C":` ・ `total += item["sell_gold"]` ・ `for` の後に `return total`。テストして！' |

#### Feedback de sucesso
- **`PASS_HIGH`** (Rank S/A, `yara` + `blush`) — pt_br: "35 de ouro, e o rastro bate linha por linha. ...Hmph. Isso aí roda em duzentas mil mochilas sem ninguém fazer conta na mão." · en: "35 gold, and the trace matches row by row. ...Hmph. That'll run on two hundred thousand backpacks without anyone doing math by hand." · ja: "35ゴールド、トレースも全行一致。…ふぅん。これなら20万個のバッグでも、誰も手で計算しなくて済むわね。"
- **`PASS_B`** (Rank B, `yara` + `happy`) — pt_br: "Deu 35. Com cola, mas deu. Da próxima eu quero ver esse rastro fechar sem ela." · en: "35. With the cheat sheet, but you got there. Next time I want to see that trace close without it." · ja: "35。カンペ付きだけど、届いたわね。次はカンペなしでこのトレースを揃えてみせて。"

#### Scenario: Rascunho inicial revela o erro de condição e depois o acumulador
- **GIVEN** o rascunho inicial do desafio 2
- **WHEN** o jogador clica **Testar** sem editar
- **THEN** o resultado DEVE ter `error_code = SUMS_KEPT_ITEMS`, total final `0` e o rastro `10, 25, 250, 900, 0`
- **AND** depois de trocar só a condição para `item["rarity"] == "C"` e testar, DEVE vir `ACCUMULATOR_RESET` com o rastro `10, 25, 0, 0, 0`

#### Scenario: Return dentro do laço
- **GIVEN** `return_position = INSIDE_LOOP`
- **WHEN** o jogador testa
- **THEN** só a 1ª linha do rastro roda; as outras 4 mostram `não rodou` e `✗ FAIL`
- **AND** o erro DEVE ser `RETURN_INSIDE_LOOP`, qualquer que seja o resto do rascunho

### Requirement: Desafio 3 — Consertar funções (contrato de nível)
Conteúdo fechado pelo `level-design` em 2026-12-23 (proposta a validar no playtest). Motor `FixFunctionsEngine(BaseChallengeEngine)` + `FixFunctionsSession(ChallengeSessionBase)`, `challenge_id = "ch00_fix_functions"`, `mode = "code_fix"`, `mentor_id = "yara"`, `dataset_refs = ["items"]`, dados = `CH00_BACKPACK_ITEMS`.

#### Level Contract
| Campo | Conteúdo |
| :--- | :--- |
| **Objetivo e fantasia** | O relatório do evento que a Lia escreveu de madrugada tem 2 funções, e o relatório sai hoje. `count_ssr(items)` deve contar quantos itens são `SSR`; `sell_total(items)` deve somar o `sell_gold` dos itens `C`. O jogador faz os **6 testes** passarem sem reescrever nada. |
| **Entrada → saída de habilidade** | Entra sabendo montar condição (desafio 1) e laço com acumulador (desafio 2). Sai sabendo **ler código real, usar os testes que falham para achar a linha culpada** e que **um teste verde sozinho não prova que a função está certa**. |
| **Estado inicial (atrito de 1º clique)** | Código original da Lia com 2 bugs: condição `== "SR"` em `count_ssr` e `return` dentro do `for` em `sell_total`. O 1º **Testar** dá 3 de 6 verdes: `count_ssr` **passa na mochila toda por sorte** (há 1 SR e 1 SSR) e falha na mochila sem SSR; `sell_total` devolve `10` na mochila toda e `None` na vazia. |
| **Modos de falha** | 6 códigos, um por opção errada, tabela abaixo. |
| **Escada de dicas** | 3 níveis, tabela abaixo. |
| **Maestria e replay** | Igual ao desafio 2: Rank pela maior dica, S limitado a ≤ 5 testes reprovados; "Restaurar código original" sempre ativo e não zera `max_hint_tier`; replay só sobe Rank. |

#### Código exato (linha a linha)
Fonte mono, só leitura, número de linha por função. As 4 linhas clicáveis têm a **mesma** marca visual (`►` à direita; `▼` com a lista aberta), estejam certas ou erradas. Clicar abre a lista de opções da linha logo abaixo dela; a opção original vem marcada "(original)"; escolher troca o texto da linha e marca edição pendente (`_mark_dirty`). Uma linha editada mostra um ponto de "editada" na calha.

`count_ssr` (versão original, com bug):

| Nº | Código | Clicável |
| :--- | :--- | :--- |
| 1 | `def count_ssr(items):` | não |
| 2 | `    count = 0` | não |
| 3 | `    for item in items:` | não |
| 4 | `        if item["rarity"] == "SR":` | **sim — `LINE_COUNT_CONDITION`** (bug) |
| 5 | `            count += 1` | **sim — `LINE_COUNT_STEP`** (já correta) |
| 6 | `    return count` | não |

`sell_total` (versão original, com bug):

| Nº | Código | Clicável |
| :--- | :--- | :--- |
| 1 | `def sell_total(items):` | não |
| 2 | `    total = 0` | não |
| 3 | `    for item in items:` | não |
| 4 | `        if item["rarity"] == "C":` | **sim — `LINE_SELL_CONDITION`** (já correta) |
| 5 | `            total += item["sell_gold"]` | não |
| 6 | `        return total` | **sim — `LINE_SELL_RETURN`** (bug) |

Opções por linha clicável (ordem de exibição; a 1ª é sempre a original):

| Linha | Opções (texto exibido, com recuo) | Correta | Código de erro de cada errada |
| :--- | :--- | :--- | :--- |
| `LINE_COUNT_CONDITION` | `        if item["rarity"] == "SR":` · `        if item["rarity"] == "SSR":` · `        if item["rarity"] != "SSR":` | `== "SSR"` | `== "SR"` → `WRONG_RARITY_SR`; `!= "SSR"` → `COUNTS_NON_SSR` |
| `LINE_COUNT_STEP` | `            count += 1` · `            count += item["sell_gold"]` | `count += 1` | `+= item["sell_gold"]` → `COUNT_ADDS_GOLD` |
| `LINE_SELL_CONDITION` | `        if item["rarity"] == "C":` · `        if item["rarity"] == "SSR":` · `        if item["rarity"] != "SSR":` | `== "C"` | `== "SSR"` → `SUMS_SSR`; `!= "SSR"` → `SUMS_KEPT_ITEMS` |
| `LINE_SELL_RETURN` | `        return total` (rótulo "dentro do `for`") · `    return total` (rótulo "depois do `for`") | depois do `for` | dentro do `for` → `RETURN_INSIDE_LOOP` |

- Rótulos de posição: pt_br "dentro do `for`" / "depois do `for`"; en "inside the `for`" / "after the `for`"; ja "`for` の中" / "`for` のあと".
- `default_submission()` = `{"LINE_COUNT_CONDITION": 0, "LINE_COUNT_STEP": 0, "LINE_SELL_CONDITION": 0, "LINE_SELL_RETURN": 0}` (índice da opção; `dict` de `str → int`, save-safe). Correto = `{1, 0, 0, 1}`.
- Combinação correta única: das 36 combinações, só ela passa nos 6 casos (verificado por simulação).
- 2 bugs no total (1 de condição, 1 de laço); 2 linhas clicáveis já corretas (`LINE_COUNT_STEP`, `LINE_SELL_CONDITION`). Nenhum bug de sintaxe.

#### Casos de teste
O motor simula cada função em Python puro (despacho por opção, sem `exec`/`eval`). Com `return` dentro do `for` e lista vazia, a função não chega a nenhum `return` e devolve `None`, mostrado literalmente como `None`.

| Função | Caso (`case_id`) | Rótulo pt_br / en / ja | Entrada (`item_id`) | Esperado | Obtido no código original |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `count_ssr` | `CASE_FULL_BACKPACK` | mochila toda / full backpack / バッグ全部 | 101, 102, 201, 301, 401 | `1` | `1` ✓ (sorte: conta o SR) |
| `count_ssr` | `CASE_NO_SSR` | mochila sem SSR / backpack without SSR / SSRなしのバッグ | 101, 102, 201, 301 | `0` | `1` ✗ |
| `count_ssr` | `CASE_EMPTY` | mochila vazia / empty backpack / 空のバッグ | — | `0` | `0` ✓ |
| `sell_total` | `CASE_FULL_BACKPACK` | mochila toda / full backpack / バッグ全部 | 101, 102, 201, 301, 401 | `35` | `10` ✗ |
| `sell_total` | `CASE_RARE_ONLY` | só itens raros / rare items only / レアアイテムだけ | 201, 301, 401 | `0` | `0` ✓ (sorte: o 1º item não é C) |
| `sell_total` | `CASE_EMPTY` | mochila vazia / empty backpack / 空のバッグ | — | `0` | `None` ✗ |

Obtidos de referência para as opções erradas (testes, na ordem dos casos acima): `COUNTS_NON_SSR` → `4, 4, 0`; `COUNT_ADDS_GOLD` → `5000, 0, 0`; `SUMS_SSR` → `5000, 5000, 0`; `SUMS_KEPT_ITEMS` → `1185, 1150, 0`.

`rows_preview` = 1 linha por caso: `function_name`, `case_id`, `input_item_ids`, `expected`, `actual`, `status`. Cada função também mostra um selo `✓`/`✗` no cabeçalho. Antes da dica 2, **nenhuma linha de código é destacada**: achar a linha é a habilidade do desafio; o destaque fica nos casos que falharam.

#### Códigos de erro (prioridade = ordem de `WRONG_OPTION_ERRORS`)
O motor devolve o erro da **primeira linha errada nesta ordem**: `LINE_COUNT_CONDITION` → `LINE_COUNT_STEP` → `LINE_SELL_RETURN` → `LINE_SELL_CONDITION`. A `count_ssr` vem antes, de cima para baixo. Na `sell_total`, o `return` dentro do laço vem antes da condição (igual ao desafio 2): enquanto a função para no 1º item, o Obtido não mostra o que a condição deixa passar, e a mentora acusaria algo que a tela não mostra. Os códigos `SUMS_SSR`, `SUMS_KEPT_ITEMS` e `RETURN_INSIDE_LOOP` têm o mesmo sentido do desafio 2 (constante compartilhada), com fala própria deste desafio.

| Prioridade | Código | Dispara quando | Mentora + expressão |
| :--- | :--- | :--- | :--- |
| 1 | `WRONG_RARITY_SR` | `LINE_COUNT_CONDITION` = `== "SR"` | `yara` + `smug` |
| 2 | `COUNTS_NON_SSR` | `LINE_COUNT_CONDITION` = `!= "SSR"` | `yara` + `explaining` |
| 3 | `COUNT_ADDS_GOLD` | `LINE_COUNT_STEP` = `+= item["sell_gold"]` | `lia` + `panic` |
| 4 | `RETURN_INSIDE_LOOP` | `LINE_SELL_RETURN` = dentro do `for` | `lia` + `panic` |
| 5 | `SUMS_SSR` | `LINE_SELL_CONDITION` = `== "SSR"` | `yara` + `shock` |
| 6 | `SUMS_KEPT_ITEMS` | `LINE_SELL_CONDITION` = `!= "SSR"` | `yara` + `explaining` |

- **`WRONG_RARITY_SR`**
  - pt_br: "Na mochila sem SSR, a `count_ssr` ainda achou o que contar. Ela tá contando alguma coisa, só não é SSR. E cuidado com teste verde: às vezes é sorte."
  - en: "On the backpack with no SSR, `count_ssr` still found something to count. It's counting something, just not SSRs. And careful with green tests: sometimes it's luck."
  - ja: "SSRなしのバッグでも、`count_ssr` は何かを数えてる。数えてるのはSSRじゃないわね。それと、緑のテストを信じすぎないこと。たまたまってこともあるから。"
- **`COUNTS_NON_SSR`**
  - pt_br: "Na mochila sem SSR, a `count_ssr` devia dar 0 e passou longe. A condição conta todo mundo, menos quem devia."
  - en: "On the backpack with no SSR, `count_ssr` should give 0 and it's way off. The condition counts everyone except the one it should."
  - ja: "SSRなしのバッグなら0のはずなのに、`count_ssr` は大外れ。その条件、数えるべきもの以外を全部数えてるわ。"
- **`COUNT_ADDS_GOLD`**
  - pt_br: "5000 SSRs?! Eu queria essa conta! A `count_ssr` tá somando o ouro do item em vez de contar um por um."
  - en: "5,000 SSRs?! I want that account! `count_ssr` is adding the item's gold instead of counting them one by one."
  - ja: "SSRが5000個！？そのアカウント欲しい！`count_ssr` が1個ずつ数えないで、アイテムのゴールドを足しちゃってる！"
- **`SUMS_SSR`**
  - pt_br: "A `sell_total` tá somando a Astral Dragon Blade. Espada trancada não vai pra venda. Confere quem a condição deixa passar."
  - en: "`sell_total` is adding the Astral Dragon Blade. A locked sword doesn't go up for sale. Check who your condition lets through."
  - ja: "`sell_total` がアストラルドラゴンブレードを足してる。ロックした剣は売らないの。条件が何を通してるか確認しなさい。"
- **`SUMS_KEPT_ITEMS`**
  - pt_br: "A `sell_total` deixou passar o escudo e o arco. Eles são KEEP. Na venda só entra o que o filtro mandou vender."
  - en: "`sell_total` let the shield and the bow through. They're KEEP. Only what the filter marked for sale goes in."
  - ja: "`sell_total` が盾と弓を通してる。あれは KEEP よ。売上に入れるのは、フィルターが売ると決めたものだけ。"
- **`RETURN_INSIDE_LOOP`**
  - pt_br: "A mochila vazia deu `None`, que é o Python dizendo 'não devolvi nada'. O `return` da `sell_total` sai da função no primeiro item, e sem item nenhum nunca chega nele!"
  - en: "The empty backpack gave `None`, which is Python saying 'I returned nothing'. The `return` in `sell_total` leaves the function on the first item, and with no items it never gets there!"
  - ja: "空のバッグで `None`。これは Python の「何も返してないよ」って意味。`sell_total` の `return` が1個目で関数を抜けちゃうし、アイテムがないとそこまで届かないの！"

#### Título, enunciado e pré-teste
- **Título** (≤ 28 caracteres) — pt_br: "O Código das 3 da Manhã" · en: "The 3 A.M. Code" · ja: "深夜3時のコード"
- **Enunciado** (igual a `game/engines/screenplay/chapter_00.py`; `/` = quebra de linha) — pt_br: 'As duas funções do relatório da Lia têm bugs, e os testes mostram onde. / Resultado certo: `count_ssr` conta os SSR e `sell_total` soma o `sell_gold` dos C. Os 6 testes ficam verdes. / Clique numa linha ► para trocar o código. Só as linhas culpadas precisam mudar.' · en: 'Both functions in Lia's report have bugs, and the tests show where. / Right result: `count_ssr` counts the SSR items and `sell_total` adds up the `sell_gold` of the C items. All 6 tests go green. / Click a ► line to swap its code. Only the guilty lines need to change.' · ja: 'リアのレポートの関数2つにバグがある。どこかはテストが教えてくれる。 / 正解：`count_ssr` はSSRを数え、`sell_total` はCの `sell_gold` を合計する。6つのテストが全部緑に。 / ► の行をクリックしてコードを差し替えよう。直すのは犯人の行だけ。'
- **Pré-teste** (`yara` + `smug`) — pt_br: "Esse é o relatório da Lia, do jeito que ela mandou. Clica em ▶ RODAR TESTES antes de mexer em qualquer linha." · en: "This is Lia's report, exactly as she sent it. Hit ▶ RUN TESTS before you touch a single line." · ja: "ヤラ：これがリアの送ってきたレポート、そのままよ。どの行を触る前にも、まず ▶ テストを実行。"

#### Escada de dicas
| Nível | Mentora + expressão | pt_br | en | ja |
| :--- | :--- | :--- | :--- | :--- |
| 1 (conceito) | `lia` + `explaining` | "Teste verde não prova que a função tá certa! Olha os ✗: em qual mochila cada função quebrou, e o que ela devolveu no lugar do esperado." | "A green test doesn't prove a function is right! Look at the ✗ rows: which backpack broke each function, and what it returned instead." | "リア：テストが緑でも、関数が正しいとは限らないよ！✗ を見て。どのバッグでどの関数が壊れて、代わりに何を返したか。" |
| 2 (andaime; destaca as 2 linhas com bug na calha) | `yara` + `explaining` | "Só duas linhas vieram erradas: a 4 na `count_ssr` e a 13 na `sell_total`. As outras com ► ficam na versão original. Mexeu? Volta." | "Only two lines came wrong: line 4 in `count_ssr` and line 13 in `sell_total`. The other ► lines stay on the original version. Changed one? Put it back." | "ヤラ：最初から間違ってるのは2行だけ。`count_ssr` の4行目と `sell_total` の13行目。ほかの ► の行は元のままで正しい。変えたなら戻しなさい。" |
| 3 (cola) | `lia` + `grin` | 'Cola! Na `count_ssr`, linha 4 vira `if item["rarity"] == "SSR":`. Na `sell_total`, o `return total` da linha 13 vai pra "depois do `for`". As outras com ► ficam na original. Testa!' | 'Cheat sheet! In `count_ssr`, line 4 becomes `if item["rarity"] == "SSR":`. In `sell_total`, the `return total` on line 13 moves "after the `for`". The other ► lines stay original. Test it!' | 'リア：カンペ！`count_ssr` の4行目は `if item["rarity"] == "SSR":`。`sell_total` の13行目の `return total` は「`for` のあと」へ。ほかの ► の行は元のまま。テストして！' |

#### Feedback de sucesso
- **`PASS_HIGH`** (Rank S/A, `lia` + `happy`) — pt_br: "SEIS DE SEIS!! Meu relatório funciona de verdade agora! Você achou em minutos o que eu nem vi que tava quebrado, sabia?" · en: "SIX OUT OF SIX!! My report actually works now! You found in minutes what I never even noticed was broken, you know?" · ja: "6つ全部クリア！！私のレポート、ちゃんと動いてる！私は壊れてることにも気づいてなかったのに、数分で見つけちゃうなんて…！"
- **`PASS_B`** (Rank B, `lia` + `grin`) — pt_br: "Passou tudo! Com cola, e daí? Eu colo mensagem de erro no buscador todo santo dia!" · en: "All green! With the cheat sheet, so what? I paste error messages into a search bar every single day!" · ja: "全部通った！カンペ使った？いいじゃん！私なんて毎日エラーメッセージを検索窓に貼ってるよ！"

#### Scenario: Teste verde por sorte
- **GIVEN** o código original do desafio 3
- **WHEN** o jogador clica **Testar** sem editar
- **THEN** `count_ssr` DEVE passar em `CASE_FULL_BACKPACK` e `CASE_EMPTY` e falhar em `CASE_NO_SSR` (obtido `1`, esperado `0`)
- **AND** `sell_total` DEVE falhar em `CASE_FULL_BACKPACK` (`10`) e `CASE_EMPTY` (`None`) e passar em `CASE_RARE_ONLY`
- **AND** o erro DEVE ser `WRONG_RARITY_SR`

#### Scenario: Quebrar uma linha que estava certa
- **GIVEN** o jogador troca `LINE_SELL_CONDITION` para `!= "SSR"`
- **WHEN** ele testa com as linhas anteriores corretas
- **THEN** os casos de `sell_total` que passam a falhar DEVEM aparecer com `✗` e o erro DEVE ser `SUMS_KEPT_ITEMS`

#### Scenario: Restaurar código original
- **GIVEN** o jogador editou linhas e pediu a dica 2
- **WHEN** ele clica "Restaurar código original"
- **THEN** as 4 linhas voltam às opções originais, o último resultado some, a entrega fica bloqueada até novo teste
- **AND** `max_hint_tier` continua 2

### Requirement: Pontes de diálogo entre os desafios (rascunho PT-BR)
Rascunho do `level-design` para revisão do `narrative-designer` (tarefa 1.5). Cada ponte tem ≤ 6 falas, roda depois do `call dj_run_challenge` do desafio anterior e antes do seguinte. A reação final da Batida 4 (hoje "CINCO DE CINCO!!") passa para depois do desafio 3.

**Ponte 1 → 2** (do filtro para a soma; subtexto: Yara já está pensando em escala, e a última fala dela antecipa o *Ten* do acumulador)
```text
yara explaining  "Trancou a espada. Ótimo. Agora o financeiro vai perguntar quanto ouro esse botão despeja na economia."
mc               "Dez mais vinte e cinco, trinta e cinco. Pronto, próxima!"
yara smug        "...Isso numa mochila. A gente tem duzentas mil."            # voice tag: hmph
lia grin         "Ninguém soma duzentas mil mochilas na mão. Nem com café triplo!"
lia explaining   "Você escreve a conta uma vez e o for repete pra cada item. Tipo auto-battle!"   # voice tag: explain
yara smug        "Desde que o seu auto-battle não zere o placar a cada round."
```

**Ponte 2 → 3** (da soma para o conserto; subtexto: a Lia tem medo de ter o código julgado pela Yara, ponto de partida do arco de síndrome do impostor)
```text
lia panic        "Ai. Ai, ai. Essa função aí... eu tenho uma igualzinha no relatório do evento."   # voice tag: shock
yara smug        "Igualzinha, ou uma que funciona?"
lia grin         "Escrevi às três da manhã. Funcionava. Na minha máquina. Acho."
mc               "Não é isso que os devs falam logo antes do servidor cair?"
yara explaining  "O relatório sai hoje. Conserta o que tá quebrado. Não reescreve o resto."
lia blush        "E se o bug for muito vergonhoso... fica entre a gente, tá?"   # voice tag: blush
```

### Requirement: Anti-exploit e orçamento de tempo do trio
- **Testar à vontade:** nos desafios 2 e 3, até 5 testes reprovados não mudam a Maestria; a partir do 6º, o melhor Rank possível passa a ser A (nunca B, nunca Game Over). Varrer as combinações na força bruta é permitido (zero punição), só não vale o selo S; o rastro (desafio 2) e os casos (desafio 3) aparecem a cada teste.
- **Restaurar:** "Restaurar rascunho" (desafio 2) e "Restaurar código original" (desafio 3) usam `reset_draft()`: voltam ao estado inicial, apagam o último resultado, bloqueiam Entregar até novo teste e **não** zeram `max_hint_tier`.
- **Resultado velho:** qualquer edição depois de um teste aprovado bloqueia Entregar (`_mark_dirty` → `can_complete = False`).
- **Replay:** cada desafio grava a própria Maestria via `apply_challenge_mastery`; replay só sobe o Rank (B → A → S) e paga só a diferença, nunca o prêmio inteiro de novo. Rollback depois da tela modal não repete afinidade.
- **Modal:** abrir o Caderno ou a dica no meio do desafio não apaga o rascunho nem devolve `Return` para a tela.

Orçamento de tempo para iniciante (os 3 desafios ≤ ~12 min; pontes contam nos ~20 min do capítulo):

| Bloco | Mín. de ações | Alvo |
| :--- | :--- | :--- |
| Desafio 1 — filtro `IF/ELSE` | 2 testes, ~3 edições | ~3 min |
| Ponte 1 → 2 | 6 falas | ~0,5 min |
| Desafio 2 — laço `for` | 2 testes, 2 edições (condição, posição do `total = 0`) | ~3 min |
| Ponte 2 → 3 | 6 falas | ~0,5 min |
| Desafio 3 — consertar funções | 1–2 testes, 2 edições | ~3,5 min |
| **Total dos 3 desafios** | | **~9,5 min** |

Vigiar no playtest: tempo até o 1º Testar em cada desafio (meta < 30 s), quantos jogadores pedem a dica 3 no desafio 3 (se > 50%, rever a fala de `WRONG_RARITY_SR`), e se alguém trava na leitura de `None`.

### Requirement: Passo a passo da Lia para quem não conseguiu
- Nos 3 desafios, depois da **Dica 3** e de **1 teste reprovado** com ela já liberada, o card da mentora DEVE mostrar o botão "Lia, me explica o raciocínio". Antes disso o botão não aparece (não vira atalho para pular a escada de dicas).
- O passo a passo fica no próprio card (sem sair do Notebook): 4 passos curtos da Lia (`explaining`), rótulo "PASSO n/4", botões "◄ Voltar" e "Próximo ►" / "Entendi ✓". Ensina a **linha de pensamento** (o que a função promete → o que roda em cada volta/regra → onde está o erro), não só a resposta.
- Cada passo pode apontar um slot/linha (`ChallengeDefinition.walkthrough`: `(focus_id ou None, texto pt_br/en/ja)`), realçado pelo mesmo destaque da Dica 3 (`hint_target_slot_id` no desafio 2, `hint_line_ids` no desafio 3).
- Pedir dica, Testar ou Resetar fecha o passo a passo; ele pode ser reaberto. Não muda a Maestria (já é B pela Dica 3) nem o rascunho.

### Requirement: Maestria e afinidade do capítulo com 3 desafios
- O Rank do Cap. 0 (`ch00_rank`) é o **mais fraco** dos 3 (`combine_mastery_ranks`, desafio sem registro conta como B), calculado depois do desafio 3 por `combine_chapter_mastery`.
- Só o desafio 1 paga afinidade (`awards_affinity=True`, +1 Yara / +1 Lia, `GAP-D1`); os desafios 2 e 3 têm `awards_affinity=False` e só gravam Maestria.
- A afinidade ganha pelos desafios NÃO PODE aumentar no total por haver 3 desafios: mantém o equilíbrio aprovado em `GAP-D1` e o bloqueio de farm por rollback/replay.

### Requirement: Duração do prólogo
- O Cap. 0 DEVE durar **~20 min** no total, com os 3 desafios somando no máximo ~12 min para um iniciante.

## MODIFIED Requirements

### Requirement: Currículo do Arco 0 e Arco 1 (`learning-curriculum`)
- Arco 0 passa a cobrir condição, laço e leitura/correção de funções, todos sem digitação.
- **Orientação a objetos (classes simples)** entra no Arco 1, no editor Python real.
