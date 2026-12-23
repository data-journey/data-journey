"""Roteiro do Capítulo 0: todas as falas dos 3 desafios do Notebook, na ordem em que aparecem na tela.

Cada desafio: título, enunciado, fala antes do 1º teste, dicas 1-3, passo a passo da Lia e reações por erro.
Ajuste texto aqui; regras, dados e quem reage a cada erro continuam em `challenges/<desafio>/`.
"""

from engines.challenges.backpack_filter.rules import (
    ERR_ELSE_BEFORE_IF,
    ERR_EMPTY_RULES,
    ERR_INVALID_RULE,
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
from engines.data.glossary import NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR, NOTE_TESTING
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 1 — Filtro de Mochila (IF/ELIF/ELSE). Mentora: Yara.
BACKPACK_FILTER = ChallengeLines(
    title=line(
        pt_br="Cap. 0: Filtro de Mochila (Nunca Venda Seu SSR!)",
        en="Ch. 0: Backpack Filter (Never Sell Your SSR!)",
        ja="第0章：バックパックフィルター（SSRは絶対売るな！）",
    ),
    prompt=line(
        pt_br=(
            "A mochila tem 4 raridades, mas você só tem 3 regras, e o SSR nunca pode ser vendido.\nResultado "
            "certo: SSR → LOCK_SSR · R e SR → KEEP · C → SELL.\nEscolha a condição e a ação de cada regra (◀ "
            "▶), ajuste a ordem (▲ ▼) e teste."
        ),
        en=(
            "The backpack has 4 rarities but you only get 3 rules, and the SSR must never be sold.\nRight "
            "result: SSR → LOCK_SSR · R and SR → KEEP · C → SELL.\nPick each rule's condition and action (◀ "
            "▶), set their order (▲ ▼) and test."
        ),
        ja=(
            "レアリティは4種類、ルールは3つだけ。そしてSSRは絶対に売っちゃダメ。\n正解：SSR → L"
            "OCK_SSR ・ R と SR → KEEP ・ C → SELL。\n各ルールの条件とアクシ"
            "ョンを選んで（◀ ▶）、順番を整えて（▲ ▼）、テストしよう。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "Um filtro errado e a Astral Dragon Blade vira 5000 de ouro e um post furioso no fórum. Monta as "
                "regras."
            ),
            en=(
                "One wrong filter and the Astral Dragon Blade turns into 5000 gold and a furious forum post. "
                "Build the rules."
            ),
            ja=(
                "フィルターを間違えたら、Astral Dragon Blade は5000ゴールドと炎上スレに化"
                "けるわ。ルールを組みなさい。"
            ),
        ),
        concept=line(
            pt_br=(
                "O IF / ELIF / ELSE testa as regras de cima para baixo, e a primeira verdadeira decide. O ELSE "
                "pega tudo que sobrou, por isso fica no fim."
            ),
            en=(
                "IF / ELIF / ELSE checks the rules top to bottom, and the first true one decides. ELSE catches "
                "everything left over, so it goes last."
            ),
            ja=(
                "IF / ELIF / ELSE は上から順にルールを調べて、最初に当てはまったものが決まり。E"
                "LSE は残り全部を受け取るから、一番下に置く。"
            ),
        ),
        example="IF hp == 0     -> \"GAME_OVER\"\nELIF hp < 20   -> \"WARNING\"\nELSE           -> \"OK\"",
        controls=line(
            pt_br=(
                "◀ ▶ troca a condição ou a ação · ▲ ▼ move a regra · ▶ TESTAR REGRAS roda a mochila inteira · "
                "Dica, se travar."
            ),
            en=(
                "◀ ▶ changes the condition or the action · ▲ ▼ moves the rule · ▶ TEST RULES runs the whole "
                "backpack · Hint, if you get stuck."
            ),
            ja=(
                "◀ ▶ で条件やアクションを変更 ・ ▲ ▼ でルールを移動 ・ ▶ ルールをテスト でバッグ全"
                "体を実行 ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_ALGO_IF_ELSE,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br=(
            "Já deixei um rascunho rodando aí! Clica em ▶ TESTAR REGRAS primeiro pra ver o que quebra — depois usa ◀ ▶ "
            "e ▲ ▼ pra consertar!"
        ),
        en="I loaded the starter draft! Click ▶ TEST RULES first to see what breaks — then use ◀ ▶ and ▲ ▼ to fix it!",
        ja=(
            "初期ルールを入れておいたよ！まずは ▶ ルールをテスト を押して何が壊れるか見てみて。それから ◀ ▶ と ▲ ▼ "
            "で直そう！"
        ),
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "Olha o truque — você só tem 3 slots para 4 raridades! Protege o item mais raro no topo, junta as duas "
                "raridades intermediárias em 1 única condição e deixa o resto pro ELSE no fundo."
            ),
            en=(
                "Here is the trick — you only have 3 slots for 4 rarities! Guard the rarest tier at the top, group the "
                "two mid-tier rarities into 1 condition, and let ELSE catch the rest at the bottom."
            ),
            ja=(
                "コツはね、4つのレアリティを3つの枠でさばくこと！一番レアなのを一番上で守って、"
                "真ん中2つは1つの条件にまとめて、残りを一番下の ELSE に任せよう！"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                'Regra 1: IF rarity == "SSR" -> "LOCK_SSR". Agora decide na Regra 2 o que fazer com "R" e "SR", e '
                "fecha a Regra 3 com ELSE."
            ),
            en=(
                'Rule 1: IF rarity == "SSR" -> "LOCK_SSR". Now decide Rule 2 for "R" and "SR", and finish Rule 3 with '
                "ELSE."
            ),
            ja=(
                'ルール1は IF rarity == "SSR" -> "LOCK_SSR"。ルール2で "R" と "SR" を処理して、ルール3を ELSE '
                "で締めなさい。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola estratégica! Regra 1: IF rarity == "SSR" -> "LOCK_SSR" | Regra 2: ELIF rarity in ("R", "SR") -> '
                '"KEEP" | Regra 3: ELSE -> "SELL". Agora testa!'
            ),
            en=(
                'Almost-ready blueprint! Rule 1: IF rarity == "SSR" -> "LOCK_SSR" | Rule 2: ELIF rarity in ("R", "SR") '
                '-> "KEEP" | Rule 3: ELSE -> "SELL". Hit Test Rules!'
            ),
            ja=(
                'ほぼ完成ヒント！ルール1: IF rarity == "SSR" -> "LOCK_SSR" | ルール2: ELIF rarity in ("R", "SR") -> '
                '"KEEP" | ルール3: ELSE -> "SELL"。あとはテストを押すだけ！'
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="pergunta o que NUNCA pode acontecer. Vender o SSR! Então ele é a Regra 1.",
            en="ask what must NEVER happen. Selling the SSR! So it becomes Rule 1.",
            ja="絶対ダメなことは？SSRを売ること！だからルール1にする。",
        ),
        step(
            pt_br="o código lê de cima pra baixo e para na primeira regra que bate. Proteção no topo!",
            en="code reads top to bottom and stops at the first rule that matches. Guard goes on top!",
            ja="コードは上から読んで最初に合うルールで止まる。守りは一番上！",
        ),
        step(
            pt_br='R e SR têm o mesmo destino, KEEP. Cabem numa condição só: `rarity in ("R", "SR")`.',
            en='R and SR share one fate, KEEP. One condition fits both: `rarity in ("R", "SR")`.',
            ja='RとSRは同じKEEP。条件ひとつでOK：`rarity in ("R", "SR")`',
        ),
        step(
            pt_br="quem não bateu em nada é o C: cai no `ELSE` e vira SELL. Monta e testa!",
            en="whatever matched nothing is C: it falls to `ELSE` and becomes SELL. Build it and test!",
            ja="どれにも合わないのはC。`ELSE` でSELLにする。組んでテスト！",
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
            pt_br=(
                "Se você colocar o ELSE no topo (ou antes de outras regras), ele engole tudo antes mesmo de checar o "
                "resto. Pensa de cima pra baixo."
            ),
            en=(
                "If you place ELSE above other rules, it swallows every item before the lower rules ever run. Think "
                "top-to-bottom."
            ),
            ja=(
                "ELSE を他のルールより上に置くと、下の条件を見る前に全部吸い込んじゃうよ。"
                "上から下に評価されるのを意識して。"
            ),
        ),
        ERR_SSR_SOLD: line(
            pt_br="VOCÊ VENDEU A ASTRAL DRAGON BLADE?! O suporte vai receber 40 mil tickets em 3 segundos!",
            en="DID YOU JUST SELL THE ASTRAL DRAGON BLADE?! Support is going to get 40,000 tickets in 3 seconds!",
            ja="アストラルドラゴンブレードを売ったの！？3秒でサポートに4万件の問い合わせが来るわよ！！",
        ),
        ERR_SSR_NOT_LOCKED: line(
            pt_br='Quase — o SSR não foi vendido, mas precisa receber "LOCK_SSR" para ficar trancado na mochila.',
            en='Close — the SSR survived, but it must receive "LOCK_SSR" so players can never sell it by mistake.',
            ja='惜しい！SSRは売られなかったけど、誤売却を防ぐために "LOCK_SSR" でロックする必要があるよ。',
        ),
        ERR_UNMATCHED_ITEM: line(
            pt_br=(
                "Alguns itens ficaram sem nenhuma ação! Confere se você cobriu todas as raridades ou fechou com um "
                "ELSE no final."
            ),
            en=(
                "Some items did not match any rule! Make sure all rarities are covered or finish with an ELSE at the "
                "bottom."
            ),
            ja="どのルールにも当てはまらないアイテムがあるよ！全レアリティをカバーするか、最後に ELSE を入れてみて。",
        ),
        ERR_WRONG_ACTION: line(
            pt_br="Quase lá! Checa a linha marcada com ✗ FAIL na tabela à direita — algum item caiu na ação errada.",
            en=(
                "Almost there! Check the row marked ✗ FAIL in the table on the right — at least one item got the wrong "
                "action."
            ),
            ja="あと少し！右の表で ✗ FAIL になっている行を確認して。違うアクションになったアイテムがあるよ。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br=(
                "Hmph... Nada mal para quem chegou sem saber o que era um algoritmo. Todas as 5 linhas passaram sem "
                "arranhar nenhum SSR."
            ),
            en=(
                "Hmph... Not bad for someone who walked in without knowing what an algorithm was. All 5 rows passed "
                "with zero SSR casualties."
            ),
            ja="ふぅん…アルゴリズムも知らずに来た割には悪くないじゃない。5件すべて通過、SSRも無傷ね。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br=(
                "Passou! Você não desistiu quando quebrou — e em Engenharia de Dados, sobreviver ao primeiro bug já te "
                "coloca na frente de muita gente."
            ),
            en=(
                "Passed! You didn't quit when it broke — and in Data Engineering, surviving your first bug already "
                "puts you ahead of the pack."
            ),
            ja="クリア！壊れても諦めなかったわね。データエンジニアリングでは最初のバグを乗り越えることが何より大事よ。",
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
            "O financeiro quer saber quanto ouro entra vendendo só os itens C da mochila.\nResultado certo: "
            "`sell_total(items)` devolve 35 (10 + 25).\nA função já vem pronta, mas soma errado: troque os 4 "
            "ajustes (◀ ▶) e teste."
        ),
        en=(
            "Finance wants to know how much gold comes in from selling only the backpack's C items.\nRight "
            "result: `sell_total(items)` returns 35 (10 + 25).\nThe function is already written but adds up "
            "wrong: change the 4 settings (◀ ▶) and test."
        ),
        ja=(
            "経理が知りたいのは、バッグのCアイテムだけを売ったときのゴールド。\n正解：`sell_tota"
            "l(items)` が 35（10 + 25）を返す。\n関数はもうあるけど計算がおかしい。4つ"
            "の設定（◀ ▶）を直してテストしよう。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "Ninguém soma 200 mil mochilas na mão! A função faz a conta uma vez e o `for` repete. Só que a "
                "minha... repete errado."
            ),
            en=(
                "Nobody adds up 200,000 backpacks by hand! The function does the math once and the `for` repeats "
                "it. Mine just... repeats it wrong."
            ),
            ja=(
                "20万個のバッグを手で足す人なんていない！一回書けば `for` が繰り返してくれる。ただ私のは"
                "…繰り返し方がおかしいの。"
            ),
        ),
        concept=line(
            pt_br=(
                "O `for item in items:` roda o bloco de dentro uma vez para cada item. O total começa antes do "
                "laço (`total = 0`), cresce dentro dele (`total += ...`) e é devolvido depois dele (`return "
                "total`)."
            ),
            en=(
                "`for item in items:` runs the block inside it once for every item. The total starts before the "
                "loop (`total = 0`), grows inside it (`total += ...`) and is returned after it (`return total`)."
            ),
            ja=(
                "`for item in items:` は中のブロックをアイテムごとに1回ずつ実行する。tot"
                "al はループの前で始まり（`total = 0`）、中で増えて（`total += ...`）"
                "、ループの後で返す（`return total`）。"
            ),
        ),
        example="total = 0\nfor coin in [3, 4]:\n    total += coin\n# total: 0 → 3 → 7\nreturn total",
        controls=line(
            pt_br=(
                "◀ ▶ troca a opção de cada ajuste (S1–S4) · ▶ TESTAR LAÇO mostra o total item por item · Dica, "
                "se travar."
            ),
            en=(
                "◀ ▶ changes each setting (S1–S4) · ▶ TEST LOOP shows the total item by item · Hint, if you get "
                "stuck."
            ),
            ja=(
                "◀ ▶ で各設定（S1〜S4）を変更 ・ ▶ ループをテスト で total をアイテムごとに表"
                "示 ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_LOOP_ACCUMULATOR,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br=(
            "Já deixei a função montada, do jeito que eu faria às três da manhã. Roda ▶ TESTAR e acompanha o total "
            "item por item!"
        ),
        en=(
            "I already put the function together, the way I'd write it at 3 a.m. Hit ▶ TEST and follow the total item "
            "by item!"
        ),
        ja=(
            "関数はもう組んでおいたよ、深夜3時の私が書くとこんな感じ。▶ テスト を押して、total "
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
            pt_br="a função devolve UMA soma. Ela nasce com `total = 0` ANTES do laço, senão zera a cada volta.",
            en="the function returns ONE sum. It starts as `total = 0` BEFORE the loop, or it resets every lap.",
            ja="返すのは合計ひとつ。`total = 0` はループの前！中だと毎回リセット。",
        ),
        step(
            SLOT_CONDITION,
            pt_br='em cada volta pergunta: esse item vai ser vendido? Só o C: `item["rarity"] == "C"`.',
            en='each lap, ask: is this item sold? Only C is: `item["rarity"] == "C"`.',
            ja='毎回「これは売る？」と聞く。売るのはCだけ：`item["rarity"] == "C"`',
        ),
        step(
            SLOT_OPERATION,
            pt_br='vendeu? O ouro ENTRA na soma: `total += item["sell_gold"]`. Com `=` só sobra o último.',
            en='sold? Its gold JOINS the sum: `total += item["sell_gold"]`. With `=` only the last one stays.',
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
                "Olha a coluna do total: ela nunca acumula, cada item começa do zero! O `total = 0` tá dentro do "
                "`for`, então o placar reseta toda rodada. Tipo perder o combo a cada golpe!"
            ),
            en=(
                "Look at the total column: it never adds up, every item starts from zero! `total = 0` is inside the "
                "`for`, so the score resets every round. Like losing your combo on every hit!"
            ),
            ja=(
                "total の列を見て！全然たまってない、毎回ゼロからだよ！`total = 0` が `for` の中にあるから、"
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
                "Deu 2! Dois itens vendidos, certinho. Só que a Yara pediu ouro, não quantidade. Cada item tem que "
                "somar o próprio `sell_gold`."
            ),
            en=(
                "You got 2! Two items sold, spot on. Except Yara asked for gold, not a head count. Each item has to "
                "add its own `sell_gold`."
            ),
            ja=(
                "2になった！売るのは2個、そこは正解。でもヤラが聞いてるのは個数じゃなくてゴールドだよ。"
                "アイテムごとに自分の `sell_gold` を足さなきゃ。"
            ),
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br=(
                "35 de ouro, e o rastro bate linha por linha. ...Hmph. Isso aí roda em duzentas mil mochilas sem "
                "ninguém fazer conta na mão."
            ),
            en=(
                "35 gold, and the trace matches row by row. ...Hmph. That'll run on two hundred thousand backpacks "
                "without anyone doing math by hand."
            ),
            ja="35ゴールド、トレースも全行一致。…ふぅん。これなら20万個のバッグでも、誰も手で計算しなくて済むわね。",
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
            "As duas funções do relatório da Lia têm bugs, e os testes mostram onde.\nResultado certo: "
            "`count_ssr` conta os SSR e `sell_total` soma o `sell_gold` dos C. Os 6 testes ficam "
            "verdes.\nClique numa linha ✎ para trocar o código. Só as linhas culpadas precisam mudar."
        ),
        en=(
            "Both functions in Lia's report have bugs, and the tests show where.\nRight result: `count_ssr` "
            "counts the SSR items and `sell_total` adds up the `sell_gold` of the C items. All 6 tests go "
            "green.\nClick a ✎ line to swap its code. Only the guilty lines need to change."
        ),
        ja=(
            "リアのレポートの関数2つにバグがある。どこかはテストが教えてくれる。\n正解：`count_ss"
            "r` はSSRを数え、`sell_total` はCの `sell_gold` を合計する。6つ"
            "のテストが全部緑に。\n✎ の行をクリックしてコードを差し替えよう。直すのは犯人の行だけ。"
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
                "Um teste é uma entrada conhecida mais o resultado esperado. Um teste verde sozinho não prova "
                "nada: o bug aparece em casos diferentes (mochila toda, sem SSR, vazia). Compare o Esperado com "
                "o Obtido para achar a linha culpada."
            ),
            en=(
                "A test is a known input plus the expected result. One green test proves nothing on its own: "
                "bugs show up in different cases (full backpack, no SSR, empty). Compare Expected with Got to "
                "find the guilty line."
            ),
            ja=(
                "テストとは、決まった入力と期待する結果のセット。緑が1つあっても何も証明できない。バグは別のケー"
                "ス（バッグ全部・SSRなし・空）で出てくる。期待値と実際の値を比べて、犯人の行を探そう。"
            ),
        ),
        example="assert double(2) == 4\nassert double(0) == 0\nassert double(-1) == -2",
        controls=line(
            pt_br=(
                "Clique numa linha ✎ para escolher outra versão · ▶ RODAR TESTES roda os 6 testes · Dica, se "
                "travar."
            ),
            en="Click a ✎ line to pick another version · ▶ RUN TESTS runs all 6 tests · Hint, if you get stuck.",
            ja=(
                "✎ の行をクリックして別のバージョンを選ぶ ・ ▶ テストを実行 で6つのテストを実行 ・ 困っ"
                "たらヒント。"
            ),
        ),
        note_id=NOTE_TESTING,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Esse é o relatório da Lia, do jeito que ela mandou. Roda ▶ TESTAR antes de mexer em qualquer linha.",
        en="This is Lia's report, exactly as she sent it. Hit ▶ TEST before you touch a single line.",
        ja="これがリアの送ってきたレポート、そのままよ。どの行を触る前にも、まず ▶ テスト。",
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
                "Só duas linhas estão erradas: a 4 da `count_ssr` e a 6 da `sell_total`. As outras com ✎ já estão "
                "certas. Não mexe nelas."
            ),
            en=(
                "Only two lines are wrong: line 4 of `count_ssr` and line 6 of `sell_total`. The other ✎ lines are "
                "already right. Leave them alone."
            ),
            ja=(
                "間違ってるのは2行だけ。`count_ssr` の4行目と `sell_total` の6行目。ほかの ✎ "
                "の行は正しいから触らないで。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola! Na `count_ssr`, linha 4 vira `if item["rarity"] == "SSR":`. Na `sell_total`, o `return total` '
                'da linha 6 vai pra "depois do `for`". Testa!'
            ),
            en=(
                'Cheat sheet! In `count_ssr`, line 4 becomes `if item["rarity"] == "SSR":`. In `sell_total`, the '
                '`return total` on line 6 moves "after the `for`". Test it!'
            ),
            ja=(
                'カンペ！`count_ssr` の4行目は `if item["rarity"] == "SSR":`。`sell_total` の6行目の `return total` '
                "は「`for` のあと」へ。テストして！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="o nome é uma promessa: `count_ssr` conta SSR, `sell_total` soma o ouro do que vende.",
            en="a name is a promise: `count_ssr` counts SSR, `sell_total` sums the gold of what is sold.",
            ja="名前は約束。`count_ssr` はSSRを数え、`sell_total` は売る金貨を足す。",
        ),
        step(
            LINE_COUNT_CONDITION,
            pt_br='em `count_ssr`, o `if` compara com qual raridade? Tem que ser `"SSR"`.',
            en='in `count_ssr`, which rarity does the `if` check? It has to be `"SSR"`.',
            ja='`count_ssr` の `if` はどのレア？`"SSR"` じゃないとダメ。',
        ),
        step(
            LINE_SELL_RETURN,
            pt_br="em `sell_total`, o `return` está dentro do `for`: para no 1º item. Joga ele pra depois.",
            en="in `sell_total`, `return` sits inside the `for`: it stops at item 1. Move it after.",
            ja="`sell_total` の `return` が `for` の中。1個目で止まるから外へ。",
        ),
        step(
            pt_br="o resto já cumpre a promessa. Roda os testes: cada caso verde é uma promessa mantida!",
            en="the other lines already keep their promise. Run the tests: every green case is a promise kept!",
            ja="残りはもう大丈夫。テストして！緑は守られた約束だよ！",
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
                "A mochila toda deu 10 e a vazia deu `None`, que é o Python dizendo 'não devolvi nada'. O `return` sai "
                "da função no primeiro item, e sem item nenhum nunca chega nele!"
            ),
            en=(
                "The full backpack gave 10 and the empty one gave `None`, which is Python saying 'I returned nothing'. "
                "The `return` leaves the function on the first item, and with no items it never gets there!"
            ),
            ja=(
                "バッグ全部で10、空のバッグで `None`。`None` は Python の「何も返してないよ」って意味。`return` "
                "が1個目で関数を抜けちゃうし、アイテムがないとそこまで届かないの！"
            ),
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br=(
                "SEIS DE SEIS!! Meu relatório funciona de verdade agora! Você achou em minutos o que eu não achei em "
                "três dias, sabia?"
            ),
            en=(
                "SIX OUT OF SIX!! My report actually works now! You found in minutes what I couldn't find in three "
                "days, you know?"
            ),
            ja=(
                "6つ全部クリア！！私のレポート、ちゃんと動いてる！3日かけても見つけられなかったのに、"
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
