"""Chapter 0 content: definition, walkthrough, feedback texts and the default variant."""

from engines.challenges.loop_sum.rules import (
    CODE_DEF,
    CORRECT_DRAFT,
    ERR_ACCUMULATOR_RESET,
    ERR_COUNTS_INSTEAD_OF_SUM,
    ERR_INVALID_DRAFT,
    ERR_TOTAL_OVERWRITTEN,
    ERROR_MENTOR_DISPATCH,
    ERROR_PRIORITY,
    SLOT_CONDITION,
    SLOT_OPERATION,
    SLOT_OPTIONS,
    SLOT_RETURN,
    SLOT_TOTAL_INIT,
    STARTER_DRAFT,
    WRONG_VALUE_ERRORS,
)
from engines.challenges.loop_sum.variant import LoopVariant
from engines.challenges.shared.item_code import ERR_RETURN_INSIDE_LOOP, ERR_SUMS_KEPT_ITEMS, ERR_SUMS_SSR
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, MODE_LOOP_BLOCKS, ChallengeDefinition
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA
from engines.data.datasets import CH00_BACKPACK_ITEMS, TABLE_ITEMS

CHALLENGE_ID_LOOP_SUM = "ch00_loop_sum"
ARC_INDEX_CH00 = 0
SEQUENCE_INDEX_LOOP_SUM = 2
CH00_SEQUENCE_TOTAL = 3
CH00_MAX_FAILED_TESTS_FOR_S = 5
FILE_LABEL_LOOP_SUM = "sell_total.py"


# Lia's step-by-step reasoning (unlocked after hint 3 + a failed test). Step: (focus slot or None, text).
WALKTHROUGH_STEPS: tuple[tuple[str | None, dict[str, str]], ...] = (
    (
        SLOT_TOTAL_INIT,
        {
            LANG_PT_BR: (
                "Lia: Passo 1 — a função devolve UMA soma. Ela nasce "
                "com `total = 0` ANTES do laço, senão zera a cada volta."
            ),
            LANG_EN: (
                "Lia: Step 1 — the function returns ONE sum. It starts "
                "as `total = 0` BEFORE the loop, or it resets every lap."
            ),
            LANG_JA: "リア：ステップ1、返すのは合計ひとつ。`total = 0` はループの前！中だと毎回リセット。",
        },
    ),
    (
        SLOT_CONDITION,
        {
            LANG_PT_BR: (
                'Lia: Passo 2 — em cada volta pergunta: esse item vai ser vendido? Só o C: `item["rarity"] == "C"`.'
            ),
            LANG_EN: 'Lia: Step 2 — each lap, ask: is this item sold? Only C is: `item["rarity"] == "C"`.',
            LANG_JA: 'リア：ステップ2、毎回「これは売る？」と聞く。売るのはCだけ：`item["rarity"] == "C"`',
        },
    ),
    (
        SLOT_OPERATION,
        {
            LANG_PT_BR: (
                'Lia: Passo 3 — vendeu? O ouro ENTRA na soma: `total += item["sell_gold"]`. Com `=` só sobra o último.'
            ),
            LANG_EN: (
                "Lia: Step 3 — sold? Its gold JOINS the sum: `total += "
                'item["sell_gold"]`. With `=` only the last one stays.'
            ),
            LANG_JA: 'リア：ステップ3、売るなら金貨を足す：`total += item["sell_gold"]`。`=` だと最後だけ残る。',
        },
    ),
    (
        SLOT_RETURN,
        {
            LANG_PT_BR: (
                "Lia: Passo 4 — `return` só DEPOIS do laço, quando todos "
                "os itens passaram. Dentro, a função sai na 1ª volta."
            ),
            LANG_EN: (
                "Lia: Step 4 — `return` only AFTER the loop, once every "
                "item went by. Inside, the function quits on lap 1."
            ),
            LANG_JA: "リア：ステップ4、`return` はループのあと。中に置くと1周目で終わっちゃう。",
        },
    ),
)

LOOP_SUM_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_LOOP_SUM,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_LIA,
    mode=MODE_LOOP_BLOCKS,
    title={
        LANG_PT_BR: "Quanto Rende a Venda?",
        LANG_EN: "How Much Does It Sell For?",
        LANG_JA: "売ればいくら？",
    },
    prompt={
        LANG_PT_BR: (
            'Monte `sell_total(items)` para somar o `sell_gold` só dos itens que vão ser vendidos ("SELL"). '
            "Resultado esperado: 35."
        ),
        LANG_EN: (
            'Build `sell_total(items)` so it adds up the `sell_gold` of only the items being sold ("SELL"). '
            "Expected result: 35."
        ),
        LANG_JA: (
            '`sell_total(items)` を組み立てて、売るアイテム（"SELL"）の `sell_gold` だけを合計してください。正解は 35。'
        ),
    },
    hints={
        1: {
            LANG_PT_BR: (
                "Lia: Pensa no auto-battle: tudo que tá dentro do `for` roda de novo pra cada item. "
                "O placar começa uma vez só, e você só olha o resultado quando a luta acaba."
            ),
            LANG_EN: (
                "Lia: Think auto-battle: everything inside the `for` runs again for every item. "
                "The score starts once, and you only check the result when the fight is over."
            ),
            LANG_JA: (
                "リア：オートバトルで考えて！`for` の中のものはアイテムごとに毎回動くの。"
                "スコアを0にするのは最初の1回だけ、結果を見るのはバトルが終わってから！"
            ),
        },
        2: {
            LANG_PT_BR: (
                "Yara: `total = 0` vai antes do `for`. `return total` vai depois. "
                "Sobra escolher a condição, só o que o filtro manda vender, e uma operação que some ouro."
            ),
            LANG_EN: (
                "Yara: `total = 0` goes before the `for`. `return total` goes after it. "
                "What's left: a condition that only lets through what the filter sells, "
                "and an operation that adds gold."
            ),
            LANG_JA: (
                "ヤラ：`total = 0` は `for` の前、`return total` は後。"
                "残りは、フィルターが売るものだけを通す条件と、ゴールドを足す処理を選ぶこと。"
            ),
        },
        3: {
            LANG_PT_BR: (
                'Lia: Cola! `total = 0` antes do `for` · `if item["rarity"] == "C":` · '
                '`total += item["sell_gold"]` · `return total` depois do `for`. Testa!'
            ),
            LANG_EN: (
                'Lia: Cheat sheet! `total = 0` before the `for` · `if item["rarity"] == "C":` · '
                '`total += item["sell_gold"]` · `return total` after the `for`. Test it!'
            ),
            LANG_JA: (
                'リア：カンニングペーパー！`for` の前に `total = 0` ・ `if item["rarity"] == "C":` ・ '
                '`total += item["sell_gold"]` ・ `for` の後に `return total`。テストして！'
            ),
        },
    },
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    sequence_index=SEQUENCE_INDEX_LOOP_SUM,
    sequence_total=CH00_SEQUENCE_TOTAL,
    max_failed_tests_for_s=CH00_MAX_FAILED_TESTS_FOR_S,
    walkthrough=WALKTHROUGH_STEPS,
)

PRETEST_MESSAGE: dict[str, str] = {
    LANG_PT_BR: (
        "Lia: Já deixei a função montada, do jeito que eu faria às três da manhã. "
        "Roda ▶ TESTAR e acompanha o total item por item!"
    ),
    LANG_EN: "Lia: I already put the function together, the way I'd write it at 3 a.m. "
    "Hit ▶ TEST and follow the total item by item!",
    LANG_JA: (
        "リア：関数はもう組んでおいたよ、深夜3時の私が書くとこんな感じ。"
        "▶ テスト を押して、total をアイテムごとに追ってみて！"
    ),
}

FEEDBACK_MESSAGES: dict[str, dict[str, str]] = {
    ERR_INVALID_DRAFT: {
        LANG_PT_BR: "Tem um bloco vazio ou inválido aí. Escolhe uma opção em cada slot antes de testar.",
        LANG_EN: "One of the slots is empty or invalid. Pick an option in every slot before testing.",
        LANG_JA: "空のブロックか無効なブロックがあるよ。テストの前に全部のスロットを選んでね。",
    },
    ERR_RETURN_INSIDE_LOOP: {
        LANG_PT_BR: (
            "O `return` tá dentro do `for`. A função entrega o total no primeiro item e vai embora. "
            "Os outros quatro nem foram olhados."
        ),
        LANG_EN: (
            "Your `return` is inside the `for`. The function hands back the total after the first item and leaves. "
            "The other four never got checked."
        ),
        LANG_JA: "`return` が `for` の中にあるわ。1個目で total を返して終わり。残りの4個は見てもいないわよ。",
    },
    ERR_SUMS_SSR: {
        LANG_PT_BR: (
            "Você tá somando a Astral Dragon Blade?! A espada trancada vale 5000 de ouro e NÃO vai pra venda. "
            "A condição pegou justo ela."
        ),
        LANG_EN: (
            "You're adding the Astral Dragon Blade?! That locked sword is worth 5,000 gold and is NOT for sale. "
            "Your condition grabbed exactly that one."
        ),
        LANG_JA: (
            "アストラルドラゴンブレードを足してるの！？ロック中の5000ゴールドの剣は売らないのよ。"
            "その条件、よりによってそれを拾ってる。"
        ),
    },
    ERR_SUMS_KEPT_ITEMS: {
        LANG_PT_BR: (
            "O escudo e o arco entraram no `if`. Eles são KEEP, ficam na mochila. "
            "Na soma só entra o que o filtro mandou vender."
        ),
        LANG_EN: (
            "The shield and the bow got into the `if`. They're KEEP, they stay in the backpack. "
            "Only what the filter marked for sale goes into the sum."
        ),
        LANG_JA: (
            "盾と弓が `if` に入ってる。あれは KEEP、バッグに残すもの。"
            "合計に入れるのは、フィルターが売ると決めたものだけ。"
        ),
    },
    ERR_ACCUMULATOR_RESET: {
        LANG_PT_BR: (
            "Olha a coluna do total: ela nunca acumula, cada item começa do zero! O `total = 0` tá dentro do `for`, "
            "então o placar reseta toda rodada. Tipo perder o combo a cada golpe!"
        ),
        LANG_EN: (
            "Look at the total column: it never adds up, every item starts from zero! `total = 0` is inside the "
            "`for`, so the score resets every round. Like losing your combo on every hit!"
        ),
        LANG_JA: (
            "total の列を見て！全然たまってない、毎回ゼロからだよ！`total = 0` が `for` の中にあるから、"
            "毎ラウンドスコアがリセットされてるの。一撃ごとにコンボが切れてるみたい！"
        ),
    },
    ERR_TOTAL_OVERWRITTEN: {
        LANG_PT_BR: (
            "Quase! O total pulou de 10 pra 25 em vez de ir pra 35. O `=` troca o valor velho pelo novo. "
            "Pra juntar com o que já tinha, a conta é outra."
        ),
        LANG_EN: (
            "So close! The total jumped from 10 to 25 instead of going to 35. `=` swaps the old value for the new "
            "one. To pile onto what you already had, you need a different operation."
        ),
        LANG_JA: (
            "惜しい！total が 35 じゃなくて 10 から 25 に飛んじゃった。`=` は古い値を新しい値に入れ替えるだけ。"
            "今までの分に足すなら、別の書き方だよ。"
        ),
    },
    ERR_COUNTS_INSTEAD_OF_SUM: {
        LANG_PT_BR: (
            "Deu 2! Dois itens vendidos, certinho. Só que a Yara pediu ouro, não quantidade. "
            "Cada item tem que somar o próprio `sell_gold`."
        ),
        LANG_EN: (
            "You got 2! Two items sold, spot on. Except Yara asked for gold, not a head count. "
            "Each item has to add its own `sell_gold`."
        ),
        LANG_JA: (
            "2になった！売るのは2個、そこは正解。でもヤラが聞いてるのは個数じゃなくてゴールドだよ。"
            "アイテムごとに自分の `sell_gold` を足さなきゃ。"
        ),
    },
    FEEDBACK_PASS_HIGH: {
        LANG_PT_BR: (
            "35 de ouro, e o rastro bate linha por linha. ...Hmph. "
            "Isso aí roda em duzentas mil mochilas sem ninguém fazer conta na mão."
        ),
        LANG_EN: (
            "35 gold, and the trace matches row by row. ...Hmph. "
            "That'll run on two hundred thousand backpacks without anyone doing math by hand."
        ),
        LANG_JA: "35ゴールド、トレースも全行一致。…ふぅん。これなら20万個のバッグでも、誰も手で計算しなくて済むわね。",
    },
    FEEDBACK_PASS_B: {
        LANG_PT_BR: "Deu 35. Com cola, mas deu. Da próxima eu quero ver esse rastro fechar sem ela.",
        LANG_EN: "35. With the cheat sheet, but you got there. Next time I want to see that trace close without it.",
        LANG_JA: "35。カンペ付きだけど、届いたわね。次はカンペなしでこのトレースを揃えてみせて。",
    },
}



LOOP_SUM_VARIANT = LoopVariant(
    definition=LOOP_SUM_DEFINITION,
    items=tuple(CH00_BACKPACK_ITEMS),
    slot_options=SLOT_OPTIONS,
    correct_draft=CORRECT_DRAFT,
    starter_draft=STARTER_DRAFT,
    wrong_value_errors=WRONG_VALUE_ERRORS,
    error_priority=ERROR_PRIORITY,
    error_mentors=ERROR_MENTOR_DISPATCH,
    feedback_messages=FEEDBACK_MESSAGES,
    pretest_message=PRETEST_MESSAGE,
    file_label=FILE_LABEL_LOOP_SUM,
    code_def=CODE_DEF,
)
