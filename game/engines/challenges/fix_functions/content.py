"""Chapter 0 content: definition, walkthrough and feedback texts."""

from engines.challenges.fix_functions.rules import (
    ERR_COUNT_ADDS_GOLD,
    ERR_COUNTS_NON_SSR,
    ERR_INVALID_CHOICES,
    ERR_WRONG_RARITY_SR,
    LINE_COUNT_CONDITION,
    LINE_SELL_RETURN,
)
from engines.challenges.shared.item_code import ERR_RETURN_INSIDE_LOOP, ERR_SUMS_KEPT_ITEMS, ERR_SUMS_SSR
from engines.core.contracts import (
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
    MODE_CODE_FIX,
    ChallengeDefinition,
)
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_YARA
from engines.data.datasets import TABLE_ITEMS

CHALLENGE_ID_FIX_FUNCTIONS = "ch00_fix_functions"
ARC_INDEX_CH00 = 0
SEQUENCE_INDEX_FIX_FUNCTIONS = 3
CH00_SEQUENCE_TOTAL = 3
CH00_MAX_FAILED_TESTS_FOR_S = 5
FILE_LABEL_FIX_FUNCTIONS = "report.py"

# Lia's step-by-step reasoning (unlocked after hint 3 + a failed test). Step: (focus line or None, text).
WALKTHROUGH_STEPS: tuple[tuple[str | None, dict[str, str]], ...] = (
    (
        None,
        {
            LANG_PT_BR: (
                "Lia: Passo 1 — o nome é uma promessa: `count_ssr` conta SSR, `sell_total` soma o ouro do que vende."
            ),
            LANG_EN: (
                "Lia: Step 1 — a name is a promise: `count_ssr` counts SSR, `sell_total` sums the gold of what is sold."
            ),
            LANG_JA: "リア：ステップ1、名前は約束。`count_ssr` はSSRを数え、`sell_total` は売る金貨を足す。",
        },
    ),
    (
        LINE_COUNT_CONDITION,
        {
            LANG_PT_BR: 'Lia: Passo 2 — em `count_ssr`, o `if` compara com qual raridade? Tem que ser `"SSR"`.',
            LANG_EN: 'Lia: Step 2 — in `count_ssr`, which rarity does the `if` check? It has to be `"SSR"`.',
            LANG_JA: 'リア：ステップ2、`count_ssr` の `if` はどのレア？`"SSR"` じゃないとダメ。',
        },
    ),
    (
        LINE_SELL_RETURN,
        {
            LANG_PT_BR: (
                "Lia: Passo 3 — em `sell_total`, o `return` está dentro do `for`: para no 1º item. Joga ele pra depois."
            ),
            LANG_EN: (
                "Lia: Step 3 — in `sell_total`, `return` sits inside "
                "the `for`: it stops at item 1. Move it after."
            ),
            LANG_JA: "リア：ステップ3、`sell_total` の `return` が `for` の中。1個目で止まるから外へ。",
        },
    ),
    (
        None,
        {
            LANG_PT_BR: (
                "Lia: Passo 4 — o resto já cumpre a promessa. Roda os testes: cada caso verde é uma promessa mantida!"
            ),
            LANG_EN: (
                "Lia: Step 4 — the other lines already keep their promise. "
                "Run the tests: every green case is a promise kept!"
            ),
            LANG_JA: "リア：ステップ4、残りはもう大丈夫。テストして！緑は守られた約束だよ！",
        },
    ),
)

FIX_FUNCTIONS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_FIX_FUNCTIONS,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_YARA,
    mode=MODE_CODE_FIX,
    title={
        LANG_PT_BR: "O Código das 3 da Manhã",
        LANG_EN: "The 3 A.M. Code",
        LANG_JA: "深夜3時のコード",
    },
    prompt={
        LANG_PT_BR: (
            '`count_ssr(items)` deve contar quantos itens são "SSR". `sell_total(items)` deve somar o `sell_gold` '
            'dos itens "C". Troque só as linhas com ✎ e faça os 6 testes passarem.'
        ),
        LANG_EN: (
            '`count_ssr(items)` must count how many items are "SSR". `sell_total(items)` must add up the '
            '`sell_gold` of the "C" items. Change only the ✎ lines and make all 6 tests pass.'
        ),
        LANG_JA: (
            '`count_ssr(items)` は "SSR" のアイテム数を数え、`sell_total(items)` は "C" のアイテムの '
            "`sell_gold` を合計します。✎ の行だけを直して、6つのテストを全部通してください。"
        ),
    },
    hints={
        1: {
            LANG_PT_BR: (
                "Lia: Teste verde não prova que a função tá certa! Olha os ✗: em qual mochila cada função quebrou, "
                "e o que ela devolveu no lugar do esperado."
            ),
            LANG_EN: (
                "Lia: A green test doesn't prove a function is right! Look at the ✗ rows: which backpack broke each "
                "function, and what it returned instead."
            ),
            LANG_JA: (
                "リア：テストが緑でも、関数が正しいとは限らないよ！✗ を見て。"
                "どのバッグでどの関数が壊れて、代わりに何を返したか。"
            ),
        },
        2: {
            LANG_PT_BR: (
                "Yara: Só duas linhas estão erradas: a 4 da `count_ssr` e a 6 da `sell_total`. "
                "As outras com ✎ já estão certas. Não mexe nelas."
            ),
            LANG_EN: (
                "Yara: Only two lines are wrong: line 4 of `count_ssr` and line 6 of `sell_total`. "
                "The other ✎ lines are already right. Leave them alone."
            ),
            LANG_JA: (
                "ヤラ：間違ってるのは2行だけ。`count_ssr` の4行目と `sell_total` の6行目。"
                "ほかの ✎ の行は正しいから触らないで。"
            ),
        },
        3: {
            LANG_PT_BR: (
                'Lia: Cola! Na `count_ssr`, linha 4 vira `if item["rarity"] == "SSR":`. '
                'Na `sell_total`, o `return total` da linha 6 vai pra "depois do `for`". Testa!'
            ),
            LANG_EN: (
                'Lia: Cheat sheet! In `count_ssr`, line 4 becomes `if item["rarity"] == "SSR":`. '
                'In `sell_total`, the `return total` on line 6 moves "after the `for`". Test it!'
            ),
            LANG_JA: (
                'リア：カンペ！`count_ssr` の4行目は `if item["rarity"] == "SSR":`。'
                "`sell_total` の6行目の `return total` は「`for` のあと」へ。テストして！"
            ),
        },
    },
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    sequence_index=SEQUENCE_INDEX_FIX_FUNCTIONS,
    sequence_total=CH00_SEQUENCE_TOTAL,
    max_failed_tests_for_s=CH00_MAX_FAILED_TESTS_FOR_S,
    walkthrough=WALKTHROUGH_STEPS,
)


PRETEST_MESSAGE: dict[str, str] = {
    LANG_PT_BR: (
        "Yara: Esse é o relatório da Lia, do jeito que ela mandou. Roda ▶ TESTAR antes de mexer em qualquer linha."
    ),
    LANG_EN: "Yara: This is Lia's report, exactly as she sent it. Hit ▶ TEST before you touch a single line.",
    LANG_JA: "ヤラ：これがリアの送ってきたレポート、そのままよ。どの行を触る前にも、まず ▶ テスト。",
}

FEEDBACK_MESSAGES: dict[str, dict[str, str]] = {
    ERR_INVALID_CHOICES: {
        LANG_PT_BR: "Tem uma linha com opção inválida. Restaura o código original e tenta de novo.",
        LANG_EN: "One line has an invalid option. Restore the original code and try again.",
        LANG_JA: "無効な選択肢の行があるよ。元のコードに戻してやり直してね。",
    },
    ERR_WRONG_RARITY_SR: {
        LANG_PT_BR: (
            "Na mochila sem SSR, a `count_ssr` ainda achou o que contar. Ela tá contando alguma coisa, só não é SSR. "
            "E cuidado com teste verde: às vezes é sorte."
        ),
        LANG_EN: (
            "On the backpack with no SSR, `count_ssr` still found something to count. It's counting something, "
            "just not SSRs. And careful with green tests: sometimes it's luck."
        ),
        LANG_JA: (
            "SSRなしのバッグでも、`count_ssr` は何かを数えてる。数えてるのはSSRじゃないわね。"
            "それと、緑のテストを信じすぎないこと。たまたまってこともあるから。"
        ),
    },
    ERR_COUNTS_NON_SSR: {
        LANG_PT_BR: (
            "Na mochila sem SSR, a `count_ssr` devia dar 0 e passou longe. "
            "A condição conta todo mundo, menos quem devia."
        ),
        LANG_EN: (
            "On the backpack with no SSR, `count_ssr` should give 0 and it's way off. "
            "The condition counts everyone except the one it should."
        ),
        LANG_JA: (
            "SSRなしのバッグなら0のはずなのに、`count_ssr` は大外れ。その条件、数えるべきもの以外を全部数えてるわ。"
        ),
    },
    ERR_COUNT_ADDS_GOLD: {
        LANG_PT_BR: (
            "5000 SSRs?! Eu queria essa conta! A `count_ssr` tá somando o ouro do item em vez de contar um por um."
        ),
        LANG_EN: "5,000 SSRs?! I want that account! `count_ssr` is adding the item's gold instead of counting them one "
        "by one.",
        LANG_JA: (
            "SSRが5000個！？そのアカウント欲しい！`count_ssr` が1個ずつ数えないで、アイテムのゴールドを足しちゃってる！"
        ),
    },
    ERR_SUMS_SSR: {
        LANG_PT_BR: (
            "A `sell_total` tá somando a Astral Dragon Blade. Espada trancada não vai pra venda. "
            "Confere quem a condição deixa passar."
        ),
        LANG_EN: (
            "`sell_total` is adding the Astral Dragon Blade. A locked sword doesn't go up for sale. "
            "Check who your condition lets through."
        ),
        LANG_JA: (
            "`sell_total` がアストラルドラゴンブレードを足してる。"
            "ロックした剣は売らないの。条件が何を通してるか確認しなさい。"
        ),
    },
    ERR_SUMS_KEPT_ITEMS: {
        LANG_PT_BR: (
            "A `sell_total` deixou passar o escudo e o arco. Eles são KEEP. "
            "Na venda só entra o que o filtro mandou vender."
        ),
        LANG_EN: "`sell_total` let the shield and the bow through. They're KEEP. Only what the filter marked for sale "
        "goes in.",
        LANG_JA: (
            "`sell_total` が盾と弓を通してる。あれは KEEP よ。売上に入れるのは、フィルターが売ると決めたものだけ。"
        ),
    },
    ERR_RETURN_INSIDE_LOOP: {
        LANG_PT_BR: (
            "A mochila toda deu 10 e a vazia deu `None`, que é o Python dizendo 'não devolvi nada'. "
            "O `return` sai da função no primeiro item, e sem item nenhum nunca chega nele!"
        ),
        LANG_EN: (
            "The full backpack gave 10 and the empty one gave `None`, which is Python saying 'I returned nothing'. "
            "The `return` leaves the function on the first item, and with no items it never gets there!"
        ),
        LANG_JA: (
            "バッグ全部で10、空のバッグで `None`。`None` は Python の「何も返してないよ」って意味。"
            "`return` が1個目で関数を抜けちゃうし、アイテムがないとそこまで届かないの！"
        ),
    },
    FEEDBACK_PASS_HIGH: {
        LANG_PT_BR: (
            "SEIS DE SEIS!! Meu relatório funciona de verdade agora! "
            "Você achou em minutos o que eu não achei em três dias, sabia?"
        ),
        LANG_EN: (
            "SIX OUT OF SIX!! My report actually works now! "
            "You found in minutes what I couldn't find in three days, you know?"
        ),
        LANG_JA: (
            "6つ全部クリア！！私のレポート、ちゃんと動いてる！"
            "3日かけても見つけられなかったのに、数分で見つけちゃうなんて…！"
        ),
    },
    FEEDBACK_PASS_B: {
        LANG_PT_BR: "Passou tudo! Com cola, e daí? Eu colo mensagem de erro no buscador todo santo dia!",
        LANG_EN: "All green! With the cheat sheet, so what? I paste error messages into a search bar every single day!",
        LANG_JA: "全部通った！カンペ使った？いいじゃん！私なんて毎日エラーメッセージを検索窓に貼ってるよ！",
    },
}
