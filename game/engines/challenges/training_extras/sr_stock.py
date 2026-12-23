"""Training extra (Lia, `for`-loop accumulator review): "What's the SR Stock Worth?".

Only in the main-menu "Desafios" mode. Same engine and screen as Chapter 0's loop challenge:
sum `sell_gold` of the SR items only (the event material) over the event backpack (2 SR).
The starter keeps challenge 2's habits (`== "C"`) plus a `return` inside the loop, so the
first test stops after one item. Teaches (review + twist): the same loop answers a new
question once the filter changes.
"""

from engines.challenges.loop_sum.content import ARC_INDEX_CH00, LOOP_SUM_VARIANT
from engines.challenges.loop_sum.engine import LoopSumEngine
from engines.challenges.loop_sum.rules import (
    ERR_ACCUMULATOR_RESET,
    ERR_COUNTS_INSTEAD_OF_SUM,
    ERR_INVALID_DRAFT,
    ERR_TOTAL_OVERWRITTEN,
    OP_ADD_GOLD,
    OP_ADD_ONE,
    OP_ASSIGN_GOLD,
    SLOT_CONDITION,
    SLOT_OPERATION,
    SLOT_RETURN,
    SLOT_TOTAL_INIT,
)
from engines.challenges.loop_sum.variant import LoopVariant
from engines.challenges.shared.item_code import (
    COND_NOT_SSR,
    COND_RARITY_C,
    COND_RARITY_SR,
    ERR_RETURN_INSIDE_LOOP,
    POSITION_AFTER_LOOP,
    POSITION_BEFORE_LOOP,
    POSITION_INSIDE_LOOP,
)
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, MODE_LOOP_BLOCKS, ChallengeDefinition
from engines.core.mentors import (
    EXPR_EXCITED,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_PANIC,
    EXPR_SMUG,
    FEEDBACK_PASS_B,
    FEEDBACK_PASS_HIGH,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.datasets import CH00_EVENT_BACKPACK_ITEMS, TABLE_ITEMS

CHALLENGE_ID_EXTRA_SR_STOCK = "extra_sr_stock"
EXTRA_MAX_FAILED_TESTS_FOR_S = 5
FILE_LABEL_SR_STOCK = "sr_stock.py"
CODE_DEF_SR_STOCK = "def sr_stock_value(items):"

ERR_SUMS_SOLD_ITEMS = "SUMS_SOLD_ITEMS"
ERR_SUMS_NON_SR_ITEMS = "SUMS_NON_SR_ITEMS"

SR_STOCK_SLOT_OPTIONS: dict[str, tuple[str, ...]] = {
    SLOT_TOTAL_INIT: (POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP),
    SLOT_CONDITION: (COND_RARITY_C, COND_RARITY_SR, COND_NOT_SSR),
    SLOT_OPERATION: (OP_ADD_GOLD, OP_ADD_ONE, OP_ASSIGN_GOLD),
    SLOT_RETURN: (POSITION_AFTER_LOOP, POSITION_INSIDE_LOOP),
}
SR_STOCK_CORRECT_DRAFT: dict[str, str] = {
    SLOT_TOTAL_INIT: POSITION_BEFORE_LOOP,
    SLOT_CONDITION: COND_RARITY_SR,
    SLOT_OPERATION: OP_ADD_GOLD,
    SLOT_RETURN: POSITION_AFTER_LOOP,
}
SR_STOCK_STARTER_DRAFT: dict[str, str] = {
    SLOT_TOTAL_INIT: POSITION_BEFORE_LOOP,
    SLOT_CONDITION: COND_RARITY_C,
    SLOT_OPERATION: OP_ADD_GOLD,
    SLOT_RETURN: POSITION_INSIDE_LOOP,
}
SR_STOCK_WRONG_VALUE_ERRORS: dict[tuple[str, str], str] = {
    (SLOT_RETURN, POSITION_INSIDE_LOOP): ERR_RETURN_INSIDE_LOOP,
    (SLOT_CONDITION, COND_RARITY_C): ERR_SUMS_SOLD_ITEMS,
    (SLOT_CONDITION, COND_NOT_SSR): ERR_SUMS_NON_SR_ITEMS,
    (SLOT_TOTAL_INIT, POSITION_INSIDE_LOOP): ERR_ACCUMULATOR_RESET,
    (SLOT_OPERATION, OP_ASSIGN_GOLD): ERR_TOTAL_OVERWRITTEN,
    (SLOT_OPERATION, OP_ADD_ONE): ERR_COUNTS_INSTEAD_OF_SUM,
}
SR_STOCK_ERROR_PRIORITY: tuple[str, ...] = (
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_SOLD_ITEMS,
    ERR_SUMS_NON_SR_ITEMS,
    ERR_ACCUMULATOR_RESET,
    ERR_TOTAL_OVERWRITTEN,
    ERR_COUNTS_INSTEAD_OF_SUM,
)
SR_STOCK_ERROR_MENTORS: dict[str, tuple[str, str]] = {
    ERR_INVALID_DRAFT: (MENTOR_LIA, EXPR_PANIC),
    ERR_RETURN_INSIDE_LOOP: (MENTOR_YARA, EXPR_SMUG),
    ERR_SUMS_SOLD_ITEMS: (MENTOR_LIA, EXPR_GRIN),
    ERR_SUMS_NON_SR_ITEMS: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_ACCUMULATOR_RESET: (MENTOR_LIA, EXPR_PANIC),
    ERR_TOTAL_OVERWRITTEN: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_COUNTS_INSTEAD_OF_SUM: (MENTOR_LIA, EXPR_GRIN),
}

WALKTHROUGH_STEPS: tuple[tuple[str | None, dict[str, str]], ...] = (
    (
        SLOT_RETURN,
        {
            LANG_PT_BR: "Lia: Passo 1 — a pergunta é sobre a mochila inteira, então o `return` só vem DEPOIS do laço.",
            LANG_EN: "Lia: Step 1 — the question is about the whole backpack, so `return` only comes AFTER the loop.",
            LANG_JA: "リア：ステップ1、聞かれてるのはバッグ全体。だから `return` はループのあと。",
        },
    ),
    (
        SLOT_CONDITION,
        {
            LANG_PT_BR: 'Lia: Passo 2 — que item entra na conta? Só o material do evento: `item["rarity"] == "SR"`.',
            LANG_EN: 'Lia: Step 2 — which item counts? Only the event material: `item["rarity"] == "SR"`.',
            LANG_JA: 'リア：ステップ2、どのアイテムを数える？イベント素材だけ：`item["rarity"] == "SR"`',
        },
    ),
    (
        SLOT_OPERATION,
        {
            LANG_PT_BR: 'Lia: Passo 3 — cada SR soma o próprio ouro: `total += item["sell_gold"]`. São dois SR!',
            LANG_EN: 'Lia: Step 3 — each SR adds its own gold: `total += item["sell_gold"]`. There are two SR!',
            LANG_JA: 'リア：ステップ3、SRごとに金貨を足す：`total += item["sell_gold"]`。SRは2つあるよ！',
        },
    ),
    (
        SLOT_TOTAL_INIT,
        {
            LANG_PT_BR: "Lia: Passo 4 — e o `total = 0` fica antes do `for`, pra soma não zerar a cada volta. Testa!",
            LANG_EN: (
                "Lia: Step 4 — and `total = 0` stays before the "
                "`for`, so the sum doesn't reset each lap. Test it!"
            ),
            LANG_JA: "リア：ステップ4、`total = 0` は `for` の前。毎回リセットしないようにね。テストして！",
        },
    ),
)

EXTRA_SR_STOCK_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_EXTRA_SR_STOCK,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_LIA,
    mode=MODE_LOOP_BLOCKS,
    title={
        LANG_PT_BR: "Treino: Quanto Vale o Estoque SR?",
        LANG_EN: "Training: What's the SR Stock Worth?",
        LANG_JA: "トレーニング：SR在庫はいくら？",
    },
    prompt={
        LANG_PT_BR: 'Monte `sr_stock_value` para somar o `sell_gold` só dos itens "SR" (o material do evento).',
        LANG_EN: 'Build `sr_stock_value` to add up the `sell_gold` of the "SR" items only (the event material).',
        LANG_JA: '`sr_stock_value` を組んで、"SR" のアイテム（イベント素材）の `sell_gold` だけを合計しよう。',
    },
    hints={
        1: {
            LANG_PT_BR: "Lia: É o mesmo laço do desafio 2. Só a pergunta mudou: qual item entra na soma agora?",
            LANG_EN: "Lia: It's the same loop as challenge 2. Only the question changed: which item joins the sum now?",
            LANG_JA: "リア：チャレンジ2と同じループだよ。変わったのは質問だけ。今度はどれを足す？",
        },
        2: {
            LANG_PT_BR: 'Yara: Condição `item["rarity"] == "SR"`, e o `return` fora do laço. O resto você já sabe.',
            LANG_EN: 'Yara: Condition `item["rarity"] == "SR"`, and `return` outside the loop. You know the rest.',
            LANG_JA: 'ヤラ：条件は `item["rarity"] == "SR"`、`return` はループの外。残りはもう知ってるでしょ。',
        },
        3: {
            LANG_PT_BR: (
                'Lia: Cola! `total = 0` antes do `for` · `if item["rarity"] == "SR":` · '
                '`total += item["sell_gold"]` · `return total` depois do `for`.'
            ),
            LANG_EN: (
                'Lia: Cheat sheet! `total = 0` before the `for` · `if item["rarity"] == "SR":` · '
                '`total += item["sell_gold"]` · `return total` after the `for`.'
            ),
            LANG_JA: (
                'リア：カンペ！`for` の前に `total = 0` ・ `if item["rarity"] == "SR":` ・ '
                '`total += item["sell_gold"]` ・ `for` の後に `return total`'
            ),
        },
    },
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    max_failed_tests_for_s=EXTRA_MAX_FAILED_TESTS_FOR_S,
    walkthrough=WALKTHROUGH_STEPS,
)

FEEDBACK_MESSAGES: dict[str, dict[str, str]] = {
    ERR_INVALID_DRAFT: LOOP_SUM_VARIANT.feedback_messages[ERR_INVALID_DRAFT],
    ERR_RETURN_INSIDE_LOOP: {
        LANG_PT_BR: "Deu 10 e acabou. O `return` dentro do `for` entrega no primeiro item. A mochila tem seis.",
        LANG_EN: "It returned 10 and quit. `return` inside the `for` hands back after the first item. There are six.",
        LANG_JA: "10を返して終わり。`for` の中の `return` は1個目で返すのよ。バッグには6個あるわ。",
    },
    ERR_SUMS_SOLD_ITEMS: {
        LANG_PT_BR: 'Ei, isso é o ouro do lixo! O `== "C"` veio do desafio 2. Agora a gente quer o valor dos SR.',
        LANG_EN: "Hey, that's the junk's gold! `== \"C\"` came from challenge 2. Now we want what the SR are worth.",
        LANG_JA: 'それ、ガラクタの金額だよ！`== "C"` はチャレンジ2の名残。今回はSRの価値が知りたいの。',
    },
    ERR_SUMS_NON_SR_ITEMS: {
        LANG_PT_BR: 'O `!= "SSR"` deixou C e R entrarem também. A soma tem que pegar só os SR.',
        LANG_EN: '`!= "SSR"` let C and R in as well. The sum has to take only the SR.',
        LANG_JA: '`!= "SSR"` だとCとRも入っちゃう。合計するのはSRだけ。',
    },
    ERR_ACCUMULATOR_RESET: {
        LANG_PT_BR: "Deu 700, só o último SR! O `total = 0` dentro do `for` apaga o Moonlight Bow na volta seguinte.",
        LANG_EN: "It's 700, only the last SR! `total = 0` inside the `for` wipes the Moonlight Bow on the next lap.",
        LANG_JA: "700、最後のSRだけ！`for` の中の `total = 0` が次の周でムーンライトボウを消してる。",
    },
    ERR_TOTAL_OVERWRITTEN: {
        LANG_PT_BR: "Deu 700 em vez de 1600. O `=` trocou o 900 do arco pelo 700 do grampo. Tem que juntar!",
        LANG_EN: "700 instead of 1600. `=` swapped the bow's 900 for the hairpin's 700. You have to add them up!",
        LANG_JA: "1600じゃなくて700。`=` で弓の900がヘアピンの700に入れ替わった。足さなきゃ！",
    },
    ERR_COUNTS_INSTEAD_OF_SUM: {
        LANG_PT_BR: "Deu 2: dois SR, certinho! Mas a pergunta é quanto eles valem, não quantos são.",
        LANG_EN: "You got 2: two SR, spot on! But the question is what they're worth, not how many.",
        LANG_JA: "2になった、SRは2個で正解！でも聞いてるのは個数じゃなくて価値だよ。",
    },
    FEEDBACK_PASS_HIGH: {
        LANG_PT_BR: "1600 de ouro em material de evento! Mesmo laço, pergunta nova, e você nem precisou de cola!",
        LANG_EN: "1,600 gold in event material! Same loop, new question, and you didn't even need the cheat sheet!",
        LANG_JA: "イベント素材で1600ゴールド！同じループで新しい質問、しかもカンペなし！",
    },
    FEEDBACK_PASS_B: {
        LANG_PT_BR: "1600! Com cola, mas fechou. Na próxima eu aposto que sai de cabeça.",
        LANG_EN: "1,600! With the cheat sheet, but it closed. Next time I bet you'll do it from memory.",
        LANG_JA: "1600！カンペ付きだけど完成。次はきっと自力でできるよ。",
    },
}

PRETEST_MESSAGE: dict[str, str] = {
    LANG_PT_BR: "Lia: Reaproveitei o laço do desafio 2... com uns vícios de madrugada. Testa e acompanha o total!",
    LANG_EN: "Lia: I reused the loop from challenge 2... with a few late-night habits. Test it and follow the total!",
    LANG_JA: "リア：チャレンジ2のループを使い回したよ…深夜のクセ付きで。テストして total を追ってみて！",
}

EXTRA_SR_STOCK_VARIANT = LoopVariant(
    definition=EXTRA_SR_STOCK_DEFINITION,
    items=tuple(CH00_EVENT_BACKPACK_ITEMS),
    slot_options=SR_STOCK_SLOT_OPTIONS,
    correct_draft=SR_STOCK_CORRECT_DRAFT,
    starter_draft=SR_STOCK_STARTER_DRAFT,
    wrong_value_errors=SR_STOCK_WRONG_VALUE_ERRORS,
    error_priority=SR_STOCK_ERROR_PRIORITY,
    error_mentors=SR_STOCK_ERROR_MENTORS,
    feedback_messages=FEEDBACK_MESSAGES,
    pretest_message=PRETEST_MESSAGE,
    file_label=FILE_LABEL_SR_STOCK,
    code_def=CODE_DEF_SR_STOCK,
    pass_mentor_high=(MENTOR_LIA, EXPR_EXCITED),
    pass_mentor_b=(MENTOR_LIA, EXPR_GRIN),
)


def build_extra_sr_stock_engine() -> LoopSumEngine:
    return LoopSumEngine(variant=EXTRA_SR_STOCK_VARIANT)
