"""Roteiro do Capítulo 0: todas as falas dos 3 desafios do Notebook, na ordem em que aparecem na tela.

Cada desafio: título, enunciado, fala antes do 1º teste, dicas 1-3, passo a passo da Lia e reações por erro.
Ajuste texto aqui; regras, dados e quem reage a cada erro continuam em `challenges/<desafio>/`.
"""

from engines.challenges.backpack_filter.rules import (
    ERR_ELSE_BEFORE_IF,
    ERR_EMPTY_RULES,
    ERR_INVALID_RULE,
    ERR_KEPT_ITEM_SOLD,
    ERR_SSR_NOT_LOCKED,
    ERR_SSR_SOLD,
    ERR_UNMATCHED_ITEM,
    ERR_WRONG_ACTION,
)
from engines.challenges.fix_functions.rules import (
    ERR_COUNT_ADDS_GOLD,
    ERR_COUNTS_NON_SSR,
    ERR_INVALID_CHOICES,
    ERR_WRONG_RARITY_SR,
    LINE_COUNT_CONDITION,
    LINE_SELL_RETURN,
)
from engines.challenges.loop_sum.rules import (
    ERR_ACCUMULATOR_RESET,
    ERR_COUNTS_INSTEAD_OF_SUM,
    ERR_INVALID_DRAFT,
    ERR_TOTAL_OVERWRITTEN,
    SLOT_CONDITION,
    SLOT_OPERATION,
    SLOT_RETURN,
    SLOT_TOTAL_INIT,
)
from engines.challenges.shared.item_code import ERR_RETURN_INSIDE_LOOP, ERR_SUMS_KEPT_ITEMS, ERR_SUMS_SSR
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR, NOTE_TESTING
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Exemplo do Cartão de Missão dos filtros, no mesmo formato que o editor mostra.
IF_ELSE_EXAMPLE = (
    'if hp == 0:\n    return "GAME_OVER"\nelif hp < 20:\n    return "WARNING"\nelse:\n    return "OK"'
)

# Desafio 1 — Filtro de Mochila (IF/ELIF/ELSE). Mentora: Yara.
BACKPACK_FILTER = ChallengeLines(
    title=line(
        pt_br="Filtro de Mochila",
        en="Backpack Filter",
        ja="バックパックフィルター",
    ),
    prompt=line(
        pt_br=(
            "A mochila tem 4 raridades, mas você só tem 3 regras, e o SSR nunca pode ser vendido.\nResultado certo: "
            "SSR → LOCK_SSR · R e SR → KEEP · C → SELL.\nClique nas linhas com ► para trocar o código, ajuste a "
            "ordem (▲ ▼) e teste."
        ),
        en=(
            "The backpack has 4 rarities but you only get 3 rules, and the SSR must never be sold.\nRight result: "
            "SSR → LOCK_SSR · R and SR → KEEP · C → SELL.\nClick the ► lines to swap their code, set the rules' "
            "order (▲ ▼) and test."
        ),
        ja=(
            "レアリティは4種類、ルールは3つだけ。そしてSSRは絶対に売っちゃダメ。\n正解：SSR → LOCK_SSR ・ R と SR → "
            "KEEP ・ C → SELL。\n► の行をクリックしてコードを変えて、順番を整えて（▲ ▼）、テストしよう。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "Um filtro errado e a Astral Dragon Blade vira 5000 de ouro e um post furioso no fórum. Monta as "
                "regras."
            ),
            en=(
                "One wrong filter and the Astral Dragon Blade turns into 5000 gold and a furious forum post. Build "
                "the rules."
            ),
            ja=("フィルターを間違えたら、Astral Dragon Blade は5000ゴールドと炎上スレに化けるわ。ルールを組みなさい。"),
        ),
        concept=line(
            pt_br=(
                "O `if` / `elif` / `else` testa as regras de cima para baixo, e a primeira verdadeira decide. O "
                "`return` embaixo dela é a resposta. O `else` pega tudo que sobrou, por isso fica no fim.\n"
                "`def` dá nome à função · `==` pergunta se é igual · `in (...)` pergunta se está na lista."
            ),
            en=(
                "`if` / `elif` / `else` checks the rules top to bottom, and the first true one decides. The `return` "
                "under it is the answer. `else` catches everything left over, so it goes last.\n"
                "`def` names the function · `==` asks if it is equal · `in (...)` asks if it is on the list."
            ),
            ja=(
                "`if` / `elif` / `else` は上から順にルールを調べて、最初に当てはまったものが決まり。その下の `return` "
                "が答え。`else` は残り全部を受け取るから、一番下に置く。\n"
                "`def` は関数に名前をつける ・ `==` は「等しい？」 ・ `in (...)` は「この中にある？」"
            ),
        ),
        example=IF_ELSE_EXAMPLE,
        controls=line(
            pt_br=(
                "Clique numa linha ► para trocar o código · ▲ ▼ move a regra · ▶ TESTAR REGRAS roda a mochila "
                "inteira · Dica, se travar."
            ),
            en=(
                "Click a ► line to swap its code · ▲ ▼ moves the rule · ▶ TEST RULES runs the whole backpack "
                "· Hint, if you get stuck."
            ),
            ja=(
                "► の行をクリックしてコードを変更 ・ ▲ ▼ でルールを移動 ・ ▶ ルールをテスト でバッグ全体を実行 ・ "
                "困ったらヒント。"
            ),
        ),
        note_id=NOTE_ALGO_IF_ELSE,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br=(
            "Já deixei um rascunho rodando aí! Clica em ▶ TESTAR REGRAS primeiro pra ver o que quebra — depois clica "
            "nas linhas com ► pra consertar!"
        ),
        en=(
            "I loaded the starter draft! Click ▶ TEST RULES first to see what breaks — then click the ► lines to fix "
            "it!"
        ),
        ja=(
            "初期ルールを入れておいたよ！まずは ▶ ルールをテスト を押して何が壊れるか見てみて。それから ► の行を"
            "クリックして直そう！"
        ),
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "Olha o truque: você só tem 3 regras pra 4 raridades! Protege o item mais raro no topo, junta as duas "
                "raridades do meio numa condição só e deixa o resto pro `else` no fundo."
            ),
            en=(
                "Here is the trick: you only have 3 rules for 4 rarities! Guard the rarest one at the top, group the "
                "two middle rarities into 1 condition, and let `else` catch the rest at the bottom."
            ),
            ja=(
                "コツはね、4つのレアリティを3つのルールでさばくこと！一番レアなのを一番上で守って、"
                "真ん中2つは1つの条件にまとめて、残りを一番下の `else` に任せよう！"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                'Linhas 2 e 3: `if rarity == "SSR":` e `return "LOCK_SSR"`. Nas linhas 4 e 5, decide o destino de "R" '
                'e "SR". O `else` fecha.'
            ),
            en=(
                'Lines 2 and 3: `if rarity == "SSR":` and `return "LOCK_SSR"`. On lines 4 and 5, decide what happens '
                'to "R" and "SR". `else` closes it.'
            ),
            ja=(
                '2行目と3行目は `if rarity == "SSR":` と `return "LOCK_SSR"`。4行目と5行目で "R" と "SR" '
                "の行き先を決めなさい。最後は `else` で締める。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! Deixa as linhas assim e testa:\n"
                '`if rarity == "SSR":`\n'
                '`    return "LOCK_SSR"`\n'
                '`elif rarity in ("R", "SR"):`\n'
                '`    return "KEEP"`\n'
                '`else:`\n'
                '`    return "SELL"`'
            ),
            en=(
                "Cheat sheet! Set the lines like this and test:\n"
                '`if rarity == "SSR":`\n'
                '`    return "LOCK_SSR"`\n'
                '`elif rarity in ("R", "SR"):`\n'
                '`    return "KEEP"`\n'
                '`else:`\n'
                '`    return "SELL"`'
            ),
            ja=(
                "カンペ！この形にしてテストして：\n"
                '`if rarity == "SSR":`\n'
                '`    return "LOCK_SSR"`\n'
                '`elif rarity in ("R", "SR"):`\n'
                '`    return "KEEP"`\n'
                '`else:`\n'
                '`    return "SELL"`'
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="Pergunta o que NUNCA pode acontecer. Vender o SSR! Então ele vem primeiro.",
            en="Ask what must NEVER happen. Selling the SSR! So it comes first.",
            ja="絶対ダメなことは？SSRを売ること！だから一番最初に書く。",
        ),
        step(
            pt_br="O código lê de cima pra baixo e para na primeira regra que bate. Proteção no topo!",
            en="Code reads top to bottom and stops at the first rule that matches. Guard goes on top!",
            ja="コードは上から読んで最初に合うルールで止まる。守りは一番上！",
        ),
        step(
            pt_br='R e SR têm o mesmo destino, KEEP. Cabem numa condição só: `rarity in ("R", "SR")`.',
            en='R and SR share one fate, KEEP. One condition fits both: `rarity in ("R", "SR")`.',
            ja='RとSRは同じKEEP。条件ひとつでOK：`rarity in ("R", "SR")`',
        ),
        step(
            pt_br="Quem não bateu em nada é o C: cai no `else` e vira SELL. Ajusta e testa!",
            en="Whatever matched nothing is C: it falls to `else` and becomes SELL. Fix it and test!",
            ja="どれにも合わないのはC。`else` でSELLにする。直してテスト！",
        ),
    ),
    feedback={
        ERR_EMPTY_RULES: line(
            pt_br="Monta pelo menos uma regra completa antes de clicar em testar — o computador não lê mentes!",
            en="Configure at least one valid rule before testing — computers still cannot read minds!",
            ja="テストする前に少なくとも1つは有効なルールを設定して！コンピュータは心を読めないよ！",
        ),
        ERR_INVALID_RULE: line(
            pt_br="Ei, tem uma regra incompleta ou com bloco inválido aí. Escolhe uma condição e uma ação válidas.",
            en="Hold on, one of your rule slots has an invalid condition or action. Pick valid blocks first.",
            ja="ちょっと待って、条件かアクションが未設定・無効なルールがあるよ。有効なブロックを選んでね。",
        ),
        ERR_ELSE_BEFORE_IF: line(
            pt_br="Tem regra embaixo do `else`. Ele engole tudo que chega nele, e o que vem depois nem roda.",
            en="There's a rule below your `else`. It swallows whatever reaches it, and what comes after never runs.",
            ja="`else` の下にルールがあるわね。来たものは全部そこで吸い込まれて、その下は動きもしないわよ。",
        ),
        ERR_SSR_SOLD: line(
            pt_br="VOCÊ VENDEU A ASTRAL DRAGON BLADE?! O suporte vai receber 40 mil tickets em 3 segundos!",
            en="DID YOU JUST SELL THE ASTRAL DRAGON BLADE?! Support is going to get 40,000 tickets in 3 seconds!",
            ja="アストラルドラゴンブレードを売ったの！？3秒でサポートに4万件の問い合わせが来るわよ！！",
        ),
        ERR_SSR_NOT_LOCKED: line(
            pt_br='Não vendeu. Também não trancou. Falta o "LOCK_SSR".',
            en='Not sold. Not locked either. It still needs "LOCK_SSR".',
            ja='売ってはいない。でもロックもされてない。"LOCK_SSR" が足りないわ。',
        ),
        ERR_UNMATCHED_ITEM: line(
            pt_br=(
                "Alguns itens ficaram sem nenhuma ação! Confere se você cobriu todas as raridades ou fechou com um "
                "`else` no final."
            ),
            en=(
                "Some items did not match any rule! Make sure all rarities are covered or finish with an `else` at the "
                "bottom."
            ),
            ja="どのルールにも当てはまらないアイテムがあるよ！全レアリティをカバーするか、最後に `else` を入れてみて。",
        ),
        ERR_KEPT_ITEM_SOLD: line(
            pt_br="Ei, esse era de guardar! Quem tem KEEP no Esperado precisa de uma regra própria antes do `else`.",
            en="Hey, that one was a keeper! Items with KEEP under Expected need their own rule before the `else`.",
            ja="それ、残すやつだよ！「期待」が KEEP のアイテムには、`else` の前に専用のルールが必要！",
        ),
        ERR_WRONG_ACTION: line(
            pt_br="Quase lá! Checa a linha marcada com ✗ FAIL no terminal — algum item caiu na ação errada.",
            en=(
                "Almost there! Check the row marked ✗ FAIL in the terminal — at least one item got the wrong "
                "action."
            ),
            ja="あと少し！ターミナルで ✗ FAIL になっている行を確認して。違うアクションになったアイテムがあるよ。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br=(
                "...Nada mal para quem chegou sem saber o que era um algoritmo. Os 5 itens passaram sem "
                "arranhar nenhum SSR."
            ),
            en=(
                "...Not bad for someone who walked in without knowing what an algorithm was. All 5 items passed "
                "with zero SSR casualties."
            ),
            ja="…アルゴリズムも知らずに来た割には悪くないじゃない。5件すべて通過、SSRも無傷ね。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Passou. O SSR tá trancado. A cola eu finjo que não vi.",
            en="Passed. The SSR is locked. I'll pretend I didn't see the cheat sheet.",
            ja="合格。SSRはロックされたわ。カンペは見なかったことにしてあげる。",
        ),
    },
)


# Desafio 2 — Quanto Rende a Venda? (laço `for` + acumulador). Mentora: Lia.
LOOP_SUM = ChallengeLines(
    title=line(
        pt_br="Quanto Rende a Venda?",
        en="How Much Does It Sell For?",
        ja="売ればいくら？",
    ),
    prompt=line(
        pt_br=(
            "O financeiro quer saber quanto ouro o jogador ganha vendendo só os itens C da mochila.\nResultado certo: "
            "`sell_total(items)` devolve 35 (10 + 25).\nA função já vem pronta, mas soma errado: clique nas "
            "linhas com ►, troque só as erradas e teste."
        ),
        en=(
            "Finance wants to know how much gold a player gets from selling only the backpack's C items.\nRight "
            "result: "
            "`sell_total(items)` returns 35 (10 + 25).\nThe function is already written but adds up wrong: click "
            "the ► lines, change only the wrong ones and test."
        ),
        ja=(
            "経理が知りたいのは、バッグのCアイテムだけを売ったとき、プレイヤーがもらうゴールド。"
            "\n正解：`sell_total(items)` が 35（10 "
            "+ 25）を返す。\n関数はもうあるけど計算がおかしい。► の行をクリックして、"
            "間違っている行だけ直してテストしよう。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="O financeiro quer o ouro dos itens C, e a função já tá pronta! Só que a minha... repete errado.",
            en="Finance wants the gold from the C items, and the function is ready! Mine just... repeats it wrong.",
            ja="経理が知りたいのはCアイテムのゴールド。関数はもうあるよ！ただ私のは…繰り返し方がおかしいの。",
        ),
        concept=line(
            pt_br=(
                "O `for item in items:` roda o bloco de dentro uma vez para cada item. Um acumulador guarda a soma: "
                "`score += coin` junta mais um valor ao que já tinha. O `return` encerra a função e devolve o valor.\n"
                '`item["rarity"]` lê a etiqueta `rarity` daquele item.'
            ),
            en=(
                "`for item in items:` runs the block inside it once for every item. An accumulator keeps the sum: "
                "`score += coin` adds one more value to what was there. `return` ends the function and hands back the "
                "value.\n"
                '`item["rarity"]` reads the `rarity` tag of that item.'
            ),
            ja=(
                "`for item in items:` は中のブロックをアイテムごとに1回ずつ実行する。累積変数は合計を覚えておく："
                "`score += coin` で今までの値に1つ足す。`return` は関数を終わらせて値を返す。\n"
                '`item["rarity"]` はそのアイテムの `rarity` タグを読む。'
            ),
        ),
        example="score = 0\nfor coin in [3, 4]:\n    score += coin\n# score: 0 → 3 → 7",
        controls=line(
            pt_br=(
                "Clique numa linha ► para trocar o código · ▶ TESTAR LAÇO mostra o total item por item · Dica, se "
                "travar."
            ),
            en=(
                "Click a ► line to swap its code · ▶ TEST LOOP shows the total item by item · Hint, if you get stuck."
            ),
            ja=(
                "► の行をクリックしてコードを変更 ・ ▶ ループをテスト で total をアイテムごとに表示 ・ "
                "困ったらヒント。"
            ),
        ),
        note_id=NOTE_LOOP_ACCUMULATOR,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br=(
            "Já deixei a função montada, do jeito que eu faria às três da manhã. Roda ▶ TESTAR LAÇO e acompanha o "
            "total item por item!"
        ),
        en=(
            "I already put the function together, the way I'd write it at 3 a.m. Hit ▶ TEST LOOP and follow the total "
            "item by item!"
        ),
        ja=(
            "関数はもう組んでおいたよ、深夜3時の私が書くとこんな感じ。▶ ループをテスト を押して、total "
            "をアイテムごとに追ってみて！"
        ),
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "Pensa no auto-battle: tudo que tá dentro do `for` roda de novo pra cada item. O placar começa uma vez "
                "só, e você só olha o resultado quando a luta acaba."
            ),
            en=(
                "Think auto-battle: everything inside the `for` runs again for every item. The score starts once, and "
                "you only check the result when the fight is over."
            ),
            ja=(
                "オートバトルで考えて！`for` の中のものはアイテムごとに毎回動くの。スコアを0にするのは最初の1回だけ、"
                "結果を見るのはバトルが終わってから！"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "`total = 0` vai antes do `for`. `return total` vai depois. Sobra escolher a condição, só o que o "
                "filtro manda vender, e uma operação que some ouro."
            ),
            en=(
                "`total = 0` goes before the `for`. `return total` goes after it. What's left: a condition that only "
                "lets through what the filter sells, and an operation that adds gold."
            ),
            ja=(
                "`total = 0` は `for` の前、`return total` は後。残りは、フィルターが売るものだけを通す条件と、"
                "ゴールドを足す処理を選ぶこと。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola! `total = 0` antes do `for` · `if item["rarity"] == "C":` · `total += item["sell_gold"]` · '
                "`return total` depois do `for`. Testa!"
            ),
            en=(
                'Cheat sheet! `total = 0` before the `for` · `if item["rarity"] == "C":` · `total += '
                'item["sell_gold"]` · `return total` after the `for`. Test it!'
            ),
            ja=(
                'カンニングペーパー！`for` の前に `total = 0` ・ `if item["rarity"] == "C":` ・ `total += '
                'item["sell_gold"]` ・ `for` の後に `return total`。テストして！'
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            SLOT_TOTAL_INIT,
            pt_br="A função devolve UMA soma. Ela nasce com `total = 0` ANTES do laço, senão zera a cada volta.",
            en="The function returns ONE sum. It starts as `total = 0` BEFORE the loop, or it resets every lap.",
            ja="返すのは合計ひとつ。`total = 0` はループの前！中だと毎回リセット。",
        ),
        step(
            SLOT_CONDITION,
            pt_br='Em cada volta pergunta: esse item vai ser vendido? Só o C: `item["rarity"] == "C"`.',
            en='Each lap, ask: is this item sold? Only C is: `item["rarity"] == "C"`.',
            ja='毎回「これは売る？」と聞く。売るのはCだけ：`item["rarity"] == "C"`',
        ),
        step(
            SLOT_OPERATION,
            pt_br='Vendeu? O ouro ENTRA na soma: `total += item["sell_gold"]`. Com `=` só sobra o último.',
            en='Sold? Its gold JOINS the sum: `total += item["sell_gold"]`. With `=` only the last one stays.',
            ja='売るなら金貨を足す：`total += item["sell_gold"]`。`=` だと最後だけ残る。',
        ),
        step(
            SLOT_RETURN,
            pt_br="`return` só DEPOIS do laço, quando todos os itens passaram. Dentro, a função sai na 1ª volta.",
            en="`return` only AFTER the loop, once every item went by. Inside, the function quits on lap 1.",
            ja="`return` はループのあと。中に置くと1周目で終わっちゃう。",
        ),
    ),
    feedback={
        ERR_INVALID_DRAFT: line(
            pt_br="Tem um bloco vazio ou inválido aí. Escolhe uma opção em cada slot antes de testar.",
            en="One of the slots is empty or invalid. Pick an option in every slot before testing.",
            ja="空のブロックか無効なブロックがあるよ。テストの前に全部のスロットを選んでね。",
        ),
        ERR_RETURN_INSIDE_LOOP: line(
            pt_br=(
                "O `return` tá dentro do `for`. A função entrega o total no primeiro item e vai embora. Os outros "
                "quatro nem foram olhados."
            ),
            en=(
                "Your `return` is inside the `for`. The function hands back the total after the first item and leaves. "
                "The other four never got checked."
            ),
            ja="`return` が `for` の中にあるわ。1個目で total を返して終わり。残りの4個は見てもいないわよ。",
        ),
        ERR_SUMS_SSR: line(
            pt_br=(
                "Você tá somando a Astral Dragon Blade?! A espada trancada vale 5000 de ouro e NÃO vai pra venda. A "
                "condição pegou justo ela."
            ),
            en=(
                "You're adding the Astral Dragon Blade?! That locked sword is worth 5,000 gold and is NOT for sale. "
                "Your condition grabbed exactly that one."
            ),
            ja=(
                "アストラルドラゴンブレードを足してるの！？ロック中の5000ゴールドの剣は売らないのよ。その条件、"
                "よりによってそれを拾ってる。"
            ),
        ),
        ERR_SUMS_KEPT_ITEMS: line(
            pt_br=(
                "O escudo e o arco entraram no `if`. Eles são KEEP, ficam na mochila. Na soma só entra o que o filtro "
                "mandou vender."
            ),
            en=(
                "The shield and the bow got into the `if`. They're KEEP, they stay in the backpack. Only what the "
                "filter marked for sale goes into the sum."
            ),
            ja=(
                "盾と弓が `if` に入ってる。あれは KEEP、バッグに残すもの。合計に入れるのは、"
                "フィルターが売ると決めたものだけ。"
            ),
        ),
        ERR_ACCUMULATOR_RESET: line(
            pt_br=(
                "Olha a coluna Obtido: nunca acumula, cada item começa do zero! O `total = 0` tá dentro do "
                "`for`, então o placar reseta toda rodada. Tipo perder o combo a cada golpe!"
            ),
            en=(
                "Look at the Got column: it never adds up, every item starts from zero! `total = 0` is inside the "
                "`for`, so the score resets every round. Like losing your combo on every hit!"
            ),
            ja=(
                "「結果」の列を見て！全然たまってない、毎回ゼロからだよ！`total = 0` が `for` の中にあるから、"
                "毎ラウンドスコアがリセットされてるの。一撃ごとにコンボが切れてるみたい！"
            ),
        ),
        ERR_TOTAL_OVERWRITTEN: line(
            pt_br=(
                "Quase! O total pulou de 10 pra 25 em vez de ir pra 35. O `=` troca o valor velho pelo novo. Pra "
                "juntar com o que já tinha, a conta é outra."
            ),
            en=(
                "So close! The total jumped from 10 to 25 instead of going to 35. `=` swaps the old value for the new "
                "one. To pile onto what you already had, you need a different operation."
            ),
            ja=(
                "惜しい！total が 35 じゃなくて 10 から 25 に飛んじゃった。`=` は古い値を新しい値に入れ替えるだけ。"
                "今までの分に足すなら、別の書き方だよ。"
            ),
        ),
        ERR_COUNTS_INSTEAD_OF_SUM: line(
            pt_br=(
                "Deu 2! Dois itens vendidos, certinho. Só que o financeiro pediu ouro, não quantidade. Cada item "
                "tem que somar o próprio `sell_gold`."
            ),
            en=(
                "You got 2! Two items sold, spot on. Except finance asked for gold, not a head count. Each item has to "
                "add its own `sell_gold`."
            ),
            ja=(
                "2になった！売るのは2個、そこは正解。でも経理が聞いてるのは個数じゃなくてゴールドだよ。"
                "アイテムごとに自分の `sell_gold` を足さなきゃ。"
            ),
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br=(
                "35 de ouro, e o rastro bate linha por linha. Isso aí roda em duzentas mil mochilas sem "
                "ninguém fazer conta na mão."
            ),
            en=(
                "35 gold, and the trace matches row by row. That'll run on two hundred thousand backpacks "
                "without anyone doing math by hand."
            ),
            ja="35ゴールド、トレースも全行一致。これなら20万個のバッグでも、誰も手で計算しなくて済むわね。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Deu 35. Com cola, mas deu. Da próxima eu quero ver esse rastro fechar sem ela.",
            en="35. With the cheat sheet, but you got there. Next time I want to see that trace close without it.",
            ja="35。カンペ付きだけど、届いたわね。次はカンペなしでこのトレースを揃えてみせて。",
        ),
    },
)


# Desafio 3 — O Código das 3 da Manhã (consertar o bug). Mentora: Yara.
FIX_FUNCTIONS = ChallengeLines(
    title=line(
        pt_br="O Código das 3 da Manhã",
        en="The 3 A.M. Code",
        ja="深夜3時のコード",
    ),
    prompt=line(
        pt_br=(
            "As duas funções do relatório da Lia têm bugs, e os testes mostram onde.\nResultado certo: `count_ssr` "
            "conta os SSR e `sell_total` soma o `sell_gold` dos C. Os 6 testes ficam verdes.\nClique numa linha ► "
            "para trocar o código. Só as linhas culpadas precisam mudar."
        ),
        en=(
            "Both functions in Lia's report have bugs, and the tests show where.\nRight result: `count_ssr` counts "
            "the SSR items and `sell_total` adds up the `sell_gold` of the C items. All 6 tests go green.\nClick a ► "
            "line to swap its code. Only the guilty lines need to change."
        ),
        ja=(
            "リアのレポートの関数2つにバグがある。どこかはテストが教えてくれる。\n正解：`count_ssr` はSSRを数え、"
            "`sell_total` はCの `sell_gold` を合計する。6つのテストが全部緑に。\n► "
            "の行をクリックしてコードを差し替えよう。直すのは犯人の行だけ。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Relatório da Lia, escrito às 3 da manhã. Ela jura que funciona. Os testes vão dizer.",
            en="Lia's report, written at 3 a.m. She swears it works. The tests will tell.",
            ja="深夜3時に書かれたリアのレポート。本人は動くって言い張ってる。テストに聞きましょう。",
        ),
        concept=line(
            pt_br=(
                "Um teste é uma entrada conhecida mais o resultado esperado. Um teste verde sozinho não prova nada: "
                "o bug aparece em casos diferentes (mochila toda, sem SSR, vazia). Compare o Esperado com o Obtido "
                "para achar a linha culpada."
            ),
            en=(
                "A test is a known input plus the expected result. One green test proves nothing on its own: bugs "
                "show up in different cases (full backpack, no SSR, empty). Compare Expected with Got to find the "
                "guilty line."
            ),
            ja=(
                "テストとは、決まった入力と期待する結果のセット。緑が1つあっても何も証明できない。"
                "バグは別のケース（バッグ全部・SSRなし・空）で出てくる。期待値と実際の値を比べて、犯人の行を探そう。"
            ),
        ),
        example=(
            "double(2)   # expected 4, got 4   -> PASS\n"
            "double(0)   # expected 0, got 0   -> PASS\n"
            "double(-1)  # expected -2, got 2  -> FAIL"
        ),
        controls=line(
            pt_br=(
                "Clique numa linha ► para escolher outra versão · ▶ RODAR TESTES roda os 6 testes · Dica, se travar."
            ),
            en=("Click a ► line to pick another version · ▶ RUN TESTS runs all 6 tests · Hint, if you get stuck."),
            ja=("► の行をクリックして別のバージョンを選ぶ ・ ▶ テストを実行 で6つのテストを実行 ・ 困ったらヒント。"),
        ),
        note_id=NOTE_TESTING,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br=(
            "Esse é o relatório da Lia, do jeito que ela mandou. Clica em ▶ RODAR TESTES antes de mexer em qualquer "
            "linha."
        ),
        en="This is Lia's report, exactly as she sent it. Hit ▶ RUN TESTS before you touch a single line.",
        ja="これがリアの送ってきたレポート、そのままよ。どの行を触る前にも、まず ▶ テストを実行。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "Teste verde não prova que a função tá certa! Olha os ✗: em qual mochila cada função quebrou, e o que "
                "ela devolveu no lugar do esperado."
            ),
            en=(
                "A green test doesn't prove a function is right! Look at the ✗ rows: which backpack broke each "
                "function, and what it returned instead."
            ),
            ja=(
                "テストが緑でも、関数が正しいとは限らないよ！✗ を見て。どのバッグでどの関数が壊れて、"
                "代わりに何を返したか。"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "Só duas linhas vieram erradas: a 4 na `count_ssr` e a 13 na `sell_total`. As outras com ► ficam na "
                "versão original. Mexeu? Volta."
            ),
            en=(
                "Only two lines were wrong from the start: line 4 in `count_ssr` and line 13 in `sell_total`. The "
                "other ► lines stay on the original version. Changed one? Put it back."
            ),
            ja=(
                "最初から間違ってるのは2行だけ。`count_ssr` の4行目と `sell_total` の13行目。ほかの ► "
                "の行は元のままで正しい。変えたなら戻しなさい。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola! Na `count_ssr`, linha 4 vira `if item["rarity"] == "SSR":`. Na `sell_total`, o `return total` '
                'da linha 13 vai pra "depois do `for`". As outras com ► ficam na original. Testa!'
            ),
            en=(
                'Cheat sheet! In `count_ssr`, line 4 becomes `if item["rarity"] == "SSR":`. In `sell_total`, the '
                '`return total` on line 13 moves "after the `for`". The other ► lines stay original. Test it!'
            ),
            ja=(
                'カンペ！`count_ssr` の4行目は `if item["rarity"] == "SSR":`。`sell_total` の13行目の `return total` '
                "は「`for` のあと」へ。ほかの ► の行は元のまま。テストして！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="O nome é uma promessa: `count_ssr` conta SSR, `sell_total` soma o ouro do que vende.",
            en="A name is a promise: `count_ssr` counts SSR, `sell_total` sums the gold of what is sold.",
            ja="名前は約束。`count_ssr` はSSRを数え、`sell_total` は売る金貨を足す。",
        ),
        step(
            LINE_COUNT_CONDITION,
            pt_br='Em `count_ssr`, o `if` compara com qual raridade? Tem que ser `"SSR"`.',
            en='In `count_ssr`, which rarity does the `if` check? It has to be `"SSR"`.',
            ja='`count_ssr` の `if` はどのレア？`"SSR"` じゃないとダメ。',
        ),
        step(
            LINE_SELL_RETURN,
            pt_br="Em `sell_total`, o `return` está dentro do `for`: para no 1º item. Joga ele pra depois.",
            en="In `sell_total`, `return` sits inside the `for`: it stops at item 1. Move it after.",
            ja="`sell_total` の `return` が `for` の中。1個目で止まるから外へ。",
        ),
        step(
            pt_br="As outras vieram certas: se mexeu, volta pra original. Testa: cada verde é uma promessa mantida!",
            en="The others were already right: if you changed one, put it back. Every green is a promise kept!",
            ja="残りは元のままで正解。変えたなら戻してね。テスト！緑は守られた約束だよ！",
        ),
    ),
    feedback={
        ERR_INVALID_CHOICES: line(
            pt_br="Tem uma linha com opção inválida. Restaura o código original e tenta de novo.",
            en="One line has an invalid option. Restore the original code and try again.",
            ja="無効な選択肢の行があるよ。元のコードに戻してやり直してね。",
        ),
        ERR_WRONG_RARITY_SR: line(
            pt_br=(
                "Na mochila sem SSR, a `count_ssr` ainda achou o que contar. Ela tá contando alguma coisa, só não é "
                "SSR. E cuidado com teste verde: às vezes é sorte."
            ),
            en=(
                "On the backpack with no SSR, `count_ssr` still found something to count. It's counting something, "
                "just not SSRs. And careful with green tests: sometimes it's luck."
            ),
            ja=(
                "SSRなしのバッグでも、`count_ssr` は何かを数えてる。数えてるのはSSRじゃないわね。それと、"
                "緑のテストを信じすぎないこと。たまたまってこともあるから。"
            ),
        ),
        ERR_COUNTS_NON_SSR: line(
            pt_br=(
                "Na mochila sem SSR, a `count_ssr` devia dar 0 e passou longe. A condição conta todo mundo, menos quem "
                "devia."
            ),
            en=(
                "On the backpack with no SSR, `count_ssr` should give 0 and it's way off. The condition counts "
                "everyone except the one it should."
            ),
            ja="SSRなしのバッグなら0のはずなのに、`count_ssr` は大外れ。その条件、数えるべきもの以外を全部数えてるわ。",
        ),
        ERR_COUNT_ADDS_GOLD: line(
            pt_br=(
                "5000 SSRs?! Eu queria essa conta! A `count_ssr` tá somando o ouro do item em vez de contar um por um."
            ),
            en=(
                "5,000 SSRs?! I want that account! `count_ssr` is adding the item's gold instead of counting them one "
                "by one."
            ),
            ja=(
                "SSRが5000個！？そのアカウント欲しい！`count_ssr` が1個ずつ数えないで、"
                "アイテムのゴールドを足しちゃってる！"
            ),
        ),
        ERR_SUMS_SSR: line(
            pt_br=(
                "A `sell_total` tá somando a Astral Dragon Blade. Espada trancada não vai pra venda. Confere quem a "
                "condição deixa passar."
            ),
            en=(
                "`sell_total` is adding the Astral Dragon Blade. A locked sword doesn't go up for sale. Check who your "
                "condition lets through."
            ),
            ja=(
                "`sell_total` がアストラルドラゴンブレードを足してる。ロックした剣は売らないの。"
                "条件が何を通してるか確認しなさい。"
            ),
        ),
        ERR_SUMS_KEPT_ITEMS: line(
            pt_br=(
                "A `sell_total` deixou passar o escudo e o arco. Eles são KEEP. Na venda só entra o que o filtro "
                "mandou vender."
            ),
            en=(
                "`sell_total` let the shield and the bow through. They're KEEP. Only what the filter marked for sale "
                "goes in."
            ),
            ja="`sell_total` が盾と弓を通してる。あれは KEEP よ。売上に入れるのは、フィルターが売ると決めたものだけ。",
        ),
        ERR_RETURN_INSIDE_LOOP: line(
            pt_br=(
                "A mochila vazia deu `None`, que é o Python dizendo 'não devolvi nada'. O `return` da `sell_total` sai "
                "da função no primeiro item, e sem item nenhum nunca chega nele!"
            ),
            en=(
                "The empty backpack gave `None`, which is Python saying 'I returned nothing'. The `return` in "
                "`sell_total` leaves the function on the first item, and with no items it never gets there!"
            ),
            ja=(
                "空のバッグで `None`。これは Python の「何も返してないよ」って意味。`sell_total` の `return` "
                "が1個目で関数を抜けちゃうし、アイテムがないとそこまで届かないの！"
            ),
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br=(
                "SEIS DE SEIS!! Meu relatório funciona de verdade agora! Você achou em minutos o que eu nem vi que "
                "tava quebrado, sabia?"
            ),
            en=(
                "SIX OUT OF SIX!! My report actually works now! You found in minutes what I never even "
                "noticed was broken, you know?"
            ),
            ja=(
                "6つ全部クリア！！私のレポート、ちゃんと動いてる！私は壊れてることにも気づいてなかったのに、"
                "数分で見つけちゃうなんて…！"
            ),
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Passou tudo! Com cola, e daí? Eu colo mensagem de erro no buscador todo santo dia!",
            en="All green! With the cheat sheet, so what? I paste error messages into a search bar every single day!",
            ja="全部通った！カンペ使った？いいじゃん！私なんて毎日エラーメッセージを検索窓に貼ってるよ！",
        ),
    },
)
