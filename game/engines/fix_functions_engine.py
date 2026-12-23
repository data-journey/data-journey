"""Chapter 0, challenge 3: fix two real Python functions by choosing line options.

- `FixFunctionsEngine(BaseChallengeEngine)` simulates `count_ssr` and `sell_total`
  from the chosen option of each editable line (no `exec`/`eval`) and runs 6 cases.
- `FixFunctionsSession(ChallengeSessionBase)` holds the chosen options and the inline
  line picker of the `laptop_debug_challenge` screen.
Spec: `openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/spec.md`.
"""

from typing import Any

from engines.base import BaseChallengeEngine
from engines.contracts import (
    DEFAULT_LANGUAGE,
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
    MODE_CODE_FIX,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeDefinition,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.datasets import CH00_BACKPACK_ITEMS, TABLE_ITEMS
from engines.item_code import (
    COND_NOT_SSR,
    COND_RARITY_C,
    COND_RARITY_SR,
    COND_RARITY_SSR,
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_KEPT_ITEMS,
    ERR_SUMS_SSR,
    EXPR_EXCITED,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_PANIC,
    EXPR_SHOCK,
    EXPR_SMUG,
    FEEDBACK_PASS_B,
    FEEDBACK_PASS_HIGH,
    HINT_MENTOR_DISPATCH,
    KEY_SELL_GOLD,
    MENTOR_LIA,
    MENTOR_YARA,
    POSITION_AFTER_LOOP,
    POSITION_INSIDE_LOOP,
    items_by_ids,
    matches,
)
from engines.progression import RANK_A, RANK_S, compute_mastery_rank
from engines.session_base import ChallengeSessionBase

CHALLENGE_ID_FIX_FUNCTIONS = "ch00_fix_functions"
ARC_INDEX_CH00 = 0
SEQUENCE_INDEX_FIX_FUNCTIONS = 3
CH00_SEQUENCE_TOTAL = 3
CH00_MAX_FAILED_TESTS_FOR_S = 5
FILE_LABEL_FIX_FUNCTIONS = "report.py"
HINT_TIER_SHOWS_BUG_LINES = 2
NONE_TEXT = "None"
PENDING_TEXT = "—"

FUNC_COUNT_SSR = "count_ssr"
FUNC_SELL_TOTAL = "sell_total"

LINE_COUNT_CONDITION = "LINE_COUNT_CONDITION"
LINE_COUNT_STEP = "LINE_COUNT_STEP"
LINE_SELL_CONDITION = "LINE_SELL_CONDITION"
LINE_SELL_RETURN = "LINE_SELL_RETURN"
LINE_ORDER: tuple[str, ...] = (LINE_COUNT_CONDITION, LINE_COUNT_STEP, LINE_SELL_CONDITION, LINE_SELL_RETURN)

STEP_ADD_ONE = "ADD_ONE"
STEP_ADD_GOLD = "ADD_GOLD"

INDENT = "    "

# line_id -> options in display order (index 0 = original). Each option: (shown code, semantic token).
LINE_OPTIONS: dict[str, tuple[tuple[str, str], ...]] = {
    LINE_COUNT_CONDITION: (
        (INDENT * 2 + "if " + COND_RARITY_SR + ":", COND_RARITY_SR),
        (INDENT * 2 + "if " + COND_RARITY_SSR + ":", COND_RARITY_SSR),
        (INDENT * 2 + "if " + COND_NOT_SSR + ":", COND_NOT_SSR),
    ),
    LINE_COUNT_STEP: (
        (INDENT * 3 + "count += 1", STEP_ADD_ONE),
        (INDENT * 3 + 'count += item["sell_gold"]', STEP_ADD_GOLD),
    ),
    LINE_SELL_CONDITION: (
        (INDENT * 2 + "if " + COND_RARITY_C + ":", COND_RARITY_C),
        (INDENT * 2 + "if " + COND_RARITY_SSR + ":", COND_RARITY_SSR),
        (INDENT * 2 + "if " + COND_NOT_SSR + ":", COND_NOT_SSR),
    ),
    LINE_SELL_RETURN: (
        (INDENT * 2 + "return total", POSITION_INSIDE_LOOP),
        (INDENT + "return total", POSITION_AFTER_LOOP),
    ),
}
ORIGINAL_OPTION = 0
STARTER_CHOICES: dict[str, int] = dict.fromkeys(LINE_ORDER, ORIGINAL_OPTION)
CORRECT_CHOICES: dict[str, int] = {
    LINE_COUNT_CONDITION: 1,
    LINE_COUNT_STEP: 0,
    LINE_SELL_CONDITION: 0,
    LINE_SELL_RETURN: 1,
}
BUG_LINES: tuple[str, ...] = tuple(
    line_id for line_id in LINE_ORDER if CORRECT_CHOICES[line_id] != STARTER_CHOICES[line_id]
)

OPTION_LABELS: dict[tuple[str, int], dict[str, str]] = {
    (LINE_SELL_RETURN, 0): {LANG_PT_BR: "dentro do for", LANG_EN: "inside the for", LANG_JA: "for の中"},
    (LINE_SELL_RETURN, 1): {LANG_PT_BR: "depois do for", LANG_EN: "after the for", LANG_JA: "for のあと"},
}

# Function code layout: (line_id or None for fixed lines, fixed code).
FUNCTION_LAYOUT: dict[str, tuple[tuple[str | None, str], ...]] = {
    FUNC_COUNT_SSR: (
        (None, "def count_ssr(items):"),
        (None, INDENT + "count = 0"),
        (None, INDENT + "for item in items:"),
        (LINE_COUNT_CONDITION, ""),
        (LINE_COUNT_STEP, ""),
        (None, INDENT + "return count"),
    ),
    FUNC_SELL_TOTAL: (
        (None, "def sell_total(items):"),
        (None, INDENT + "total = 0"),
        (None, INDENT + "for item in items:"),
        (LINE_SELL_CONDITION, ""),
        (None, INDENT * 3 + 'total += item["sell_gold"]'),
        (LINE_SELL_RETURN, ""),
    ),
}
FUNCTION_ORDER: tuple[str, ...] = (FUNC_COUNT_SSR, FUNC_SELL_TOTAL)
FUNCTION_SIGNATURES: dict[str, str] = {FUNC_COUNT_SSR: "count_ssr(items)", FUNC_SELL_TOTAL: "sell_total(items)"}

CASE_FULL_BACKPACK = "CASE_FULL_BACKPACK"
CASE_NO_SSR = "CASE_NO_SSR"
CASE_RARE_ONLY = "CASE_RARE_ONLY"
CASE_EMPTY = "CASE_EMPTY"
FULL_BACKPACK_IDS: tuple[int, ...] = (101, 102, 201, 301, 401)

TEST_CASES: tuple[tuple[str, str, tuple[int, ...]], ...] = (
    (FUNC_COUNT_SSR, CASE_FULL_BACKPACK, FULL_BACKPACK_IDS),
    (FUNC_COUNT_SSR, CASE_NO_SSR, (101, 102, 201, 301)),
    (FUNC_COUNT_SSR, CASE_EMPTY, ()),
    (FUNC_SELL_TOTAL, CASE_FULL_BACKPACK, FULL_BACKPACK_IDS),
    (FUNC_SELL_TOTAL, CASE_RARE_ONLY, (201, 301, 401)),
    (FUNC_SELL_TOTAL, CASE_EMPTY, ()),
)
CASE_LABELS: dict[str, dict[str, str]] = {
    CASE_FULL_BACKPACK: {LANG_PT_BR: "mochila toda", LANG_EN: "full backpack", LANG_JA: "バッグ全部"},
    CASE_NO_SSR: {LANG_PT_BR: "mochila sem SSR", LANG_EN: "backpack without SSR", LANG_JA: "SSRなしのバッグ"},
    CASE_RARE_ONLY: {LANG_PT_BR: "só itens raros", LANG_EN: "rare items only", LANG_JA: "レアアイテムだけ"},
    CASE_EMPTY: {LANG_PT_BR: "mochila vazia", LANG_EN: "empty backpack", LANG_JA: "空のバッグ"},
}

ROW_FUNCTION = "function_name"
ROW_CASE = "case_id"
ROW_INPUT_IDS = "input_item_ids"
ROW_EXPECTED = "expected"
ROW_ACTUAL = "actual"
ROW_STATUS = "status"

ERR_INVALID_CHOICES = "INVALID_CHOICES"
ERR_WRONG_RARITY_SR = "WRONG_RARITY_SR"
ERR_COUNTS_NON_SSR = "COUNTS_NON_SSR"
ERR_COUNT_ADDS_GOLD = "COUNT_ADDS_GOLD"

# (line_id, wrong option index) -> error code. Priority = LINE_ORDER (reading order, top to bottom).
WRONG_OPTION_ERRORS: dict[tuple[str, int], str] = {
    (LINE_COUNT_CONDITION, 0): ERR_WRONG_RARITY_SR,
    (LINE_COUNT_CONDITION, 2): ERR_COUNTS_NON_SSR,
    (LINE_COUNT_STEP, 1): ERR_COUNT_ADDS_GOLD,
    (LINE_SELL_CONDITION, 1): ERR_SUMS_SSR,
    (LINE_SELL_CONDITION, 2): ERR_SUMS_KEPT_ITEMS,
    (LINE_SELL_RETURN, 0): ERR_RETURN_INSIDE_LOOP,
}

_ERROR_MENTOR_DISPATCH: dict[str, tuple[str, str]] = {
    ERR_INVALID_CHOICES: (MENTOR_LIA, EXPR_PANIC),
    ERR_WRONG_RARITY_SR: (MENTOR_YARA, EXPR_SMUG),
    ERR_COUNTS_NON_SSR: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_COUNT_ADDS_GOLD: (MENTOR_LIA, EXPR_PANIC),
    ERR_SUMS_SSR: (MENTOR_YARA, EXPR_SHOCK),
    ERR_SUMS_KEPT_ITEMS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_RETURN_INSIDE_LOOP: (MENTOR_LIA, EXPR_PANIC),
    FEEDBACK_PASS_HIGH: (MENTOR_LIA, EXPR_EXCITED),
    FEEDBACK_PASS_B: (MENTOR_LIA, EXPR_GRIN),
}

# Lia's step-by-step reasoning (unlocked after hint 3 + a failed test). Step: (focus line or None, text).
WALKTHROUGH_STEPS: tuple[tuple[str | None, dict[str, str]], ...] = (
    (None, {
        LANG_PT_BR: (
            "Lia: Passo 1 — o nome é uma promessa: `count_ssr` "
            "conta SSR, `sell_total` soma o ouro do que vende."
        ),
        LANG_EN: (
            "Lia: Step 1 — a name is a promise: `count_ssr` counts "
            "SSR, `sell_total` sums the gold of what is sold."
        ),
        LANG_JA: "リア：ステップ1、名前は約束。`count_ssr` はSSRを数え、`sell_total` は売る金貨を足す。",
    }),
    (LINE_COUNT_CONDITION, {
        LANG_PT_BR: 'Lia: Passo 2 — em `count_ssr`, o `if` compara com qual raridade? Tem que ser `"SSR"`.',
        LANG_EN: 'Lia: Step 2 — in `count_ssr`, which rarity does the `if` check? It has to be `"SSR"`.',
        LANG_JA: 'リア：ステップ2、`count_ssr` の `if` はどのレア？`"SSR"` じゃないとダメ。',
    }),
    (LINE_SELL_RETURN, {
        LANG_PT_BR: (
            "Lia: Passo 3 — em `sell_total`, o `return` está dentro "
            "do `for`: para no 1º item. Joga ele pra depois."
        ),
        LANG_EN: "Lia: Step 3 — in `sell_total`, `return` sits inside the `for`: it stops at item 1. Move it after.",
        LANG_JA: "リア：ステップ3、`sell_total` の `return` が `for` の中。1個目で止まるから外へ。",
    }),
    (None, {
        LANG_PT_BR: (
            "Lia: Passo 4 — o resto já cumpre a promessa. Roda "
            "os testes: cada caso verde é uma promessa mantida!"
        ),
        LANG_EN: (
            "Lia: Step 4 — the other lines already keep their promise. "
            "Run the tests: every green case is a promise kept!"
        ),
        LANG_JA: "リア：ステップ4、残りはもう大丈夫。テストして！緑は守られた約束だよ！",
    }),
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
            "dos itens \"C\". Troque só as linhas com ✎ e faça os 6 testes passarem."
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


_PRETEST_MESSAGE: dict[str, str] = {
    LANG_PT_BR: (
        "Yara: Esse é o relatório da Lia, do jeito que ela "
        "mandou. Roda ▶ TESTAR antes de mexer em qualquer linha."
    ),
    LANG_EN: "Yara: This is Lia's report, exactly as she sent it. Hit ▶ TEST before you touch a single line.",
    LANG_JA: "ヤラ：これがリアの送ってきたレポート、そのままよ。どの行を触る前にも、まず ▶ テスト。",
}

_FEEDBACK_MESSAGES: dict[str, dict[str, str]] = {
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
            "SSRなしのバッグなら0のはずなのに、`count_ssr` "
            "は大外れ。その条件、数えるべきもの以外を全部数えてるわ。"
        ),
    },
    ERR_COUNT_ADDS_GOLD: {
        LANG_PT_BR: (
            "5000 SSRs?! Eu queria essa conta! A `count_ssr` tá "
            "somando o ouro do item em vez de contar um por um."
        ),
        LANG_EN: "5,000 SSRs?! I want that account! `count_ssr` is adding the item's gold instead of counting them one "
        "by one.",
        LANG_JA: (
            "SSRが5000個！？そのアカウント欲しい！`count_ssr` "
            "が1個ずつ数えないで、アイテムのゴールドを足しちゃってる！"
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
            "`sell_total` が盾と弓を通してる。あれは KEEP "
            "よ。売上に入れるのは、フィルターが売ると決めたものだけ。"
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


def option_token(choices: dict[str, int], line_id: str) -> str:
    """Semantic token of the option chosen for `line_id`."""
    return LINE_OPTIONS[line_id][choices[line_id]][1]


def run_count_ssr(choices: dict[str, int], items: list[dict[str, Any]]) -> int:
    """Simulate the drafted `count_ssr` over `items`."""
    condition = option_token(choices, LINE_COUNT_CONDITION)
    adds_gold = option_token(choices, LINE_COUNT_STEP) == STEP_ADD_GOLD
    count = 0
    for item in items:
        if matches(condition, item):
            count += item[KEY_SELL_GOLD] if adds_gold else 1
    return count


def run_sell_total(choices: dict[str, int], items: list[dict[str, Any]]) -> int | None:
    """Simulate the drafted `sell_total`; `return` inside the loop returns after item 1 (None when empty)."""
    condition = option_token(choices, LINE_SELL_CONDITION)
    returns_inside = option_token(choices, LINE_SELL_RETURN) == POSITION_INSIDE_LOOP
    total = 0
    for item in items:
        if matches(condition, item):
            total += item[KEY_SELL_GOLD]
        if returns_inside:
            return total
    return None if returns_inside else total


FUNCTION_RUNNERS = {FUNC_COUNT_SSR: run_count_ssr, FUNC_SELL_TOTAL: run_sell_total}


def is_valid_choices(choices: Any) -> bool:
    """True when every editable line has an existing option index."""
    if not isinstance(choices, dict):
        return False
    return all(
        isinstance(choices.get(line_id), int) and 0 <= choices[line_id] < len(LINE_OPTIONS[line_id])
        for line_id in LINE_ORDER
    )


def format_value(value: int | None) -> str:
    """Show a returned value the way Python prints it (None stays `None`)."""
    return NONE_TEXT if value is None else str(value)


class FixFunctionsEngine(BaseChallengeEngine):
    """Pure-Python validator for the Chapter 0 fix-the-functions challenge."""

    def __init__(self, items: list[dict[str, Any]] | None = None) -> None:
        self._items: list[dict[str, Any]] = list(items) if items is not None else list(CH00_BACKPACK_ITEMS)

    @property
    def definition(self) -> ChallengeDefinition:
        return FIX_FUNCTIONS_DEFINITION

    @property
    def items(self) -> list[dict[str, Any]]:
        return list(self._items)

    def default_submission(self) -> dict[str, int]:
        """Lia's original code: option 0 on every editable line (2 bugs, 2 correct lines)."""
        return dict(STARTER_CHOICES)

    def expected_value(self, function_id: str, item_ids: tuple[int, ...]) -> int | None:
        """Value the correct function returns for a case."""
        return FUNCTION_RUNNERS[function_id](CORRECT_CHOICES, items_by_ids(self._items, item_ids))

    def first_error(self, choices: dict[str, int]) -> str | None:
        """Error of the first wrong line in reading order, or None when every line is right."""
        for line_id in LINE_ORDER:
            error_code = WRONG_OPTION_ERRORS.get((line_id, choices[line_id]))
            if error_code is not None:
                return error_code
        return None

    def run_cases(self, choices: dict[str, int]) -> list[dict[str, Any]]:
        """Run the 6 test cases; one row per case with expected vs actual and status."""
        rows: list[dict[str, Any]] = []
        for function_id, case_id, item_ids in TEST_CASES:
            case_items = items_by_ids(self._items, item_ids)
            runner = FUNCTION_RUNNERS[function_id]
            expected = self.expected_value(function_id, item_ids)
            actual = runner(choices, case_items)
            rows.append(
                {
                    ROW_FUNCTION: function_id,
                    ROW_CASE: case_id,
                    ROW_INPUT_IDS: list(item_ids),
                    ROW_EXPECTED: expected,
                    ROW_ACTUAL: actual,
                    ROW_STATUS: STATUS_PASS if actual == expected else STATUS_FAIL,
                }
            )
        return rows

    def _result(self, rows: list[dict[str, Any]], code: str, language: str) -> ChallengeResult:
        passed = code in (FEEDBACK_PASS_HIGH, FEEDBACK_PASS_B)
        mentor_id, expression = _ERROR_MENTOR_DISPATCH[code]
        return ChallengeResult(
            passed=passed,
            rows_preview=rows,
            error_code=None if passed else code,
            mentor_id=mentor_id,
            mentor_expression=expression,
            feedback_message=resolve_localized(_FEEDBACK_MESSAGES[code], language),
            mastery_rank=None,
        )

    def evaluate(
        self,
        submission: Any,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = 0,
    ) -> ChallengeResult:
        """Run every case and diagnose the first wrong line from the top."""
        active_language = normalize_language(language)
        if not is_valid_choices(submission):
            return self._result([], ERR_INVALID_CHOICES, active_language)
        rows = self.run_cases(submission)
        error_code = self.first_error(submission)
        if error_code is not None:
            return self._result(rows, error_code, active_language)
        mastery_rank = compute_mastery_rank(max_hint_tier)
        feedback_key = FEEDBACK_PASS_HIGH if mastery_rank in (RANK_S, RANK_A) else FEEDBACK_PASS_B
        result = self._result(rows, feedback_key, active_language)
        result.mastery_rank = mastery_rank
        return result


class FixFunctionsSession(ChallengeSessionBase):
    """Testable ViewModel for the `laptop_debug_challenge` screen (code lines + inline picker)."""

    def __init__(self, engine: FixFunctionsEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or FixFunctionsEngine(), is_replay=is_replay)
        self.choices: dict[str, int] = self.engine.default_submission()
        self.open_line_id: str | None = None

    # ChallengeSessionBase hooks
    def current_submission(self) -> dict[str, int]:
        return dict(self.choices)

    def _restore_starter_draft(self) -> None:
        self.choices = self.engine.default_submission()
        self.open_line_id = None

    def hint_mentor(self, tier: int) -> tuple[str, str]:
        return HINT_MENTOR_DISPATCH[tier]

    def pretest_panel(self) -> tuple[str, str, dict[str, str]]:
        return MENTOR_YARA, EXPR_SMUG, _PRETEST_MESSAGE

    def run_tests(self, language: str | None = DEFAULT_LANGUAGE) -> ChallengeResult:
        self.open_line_id = None
        return super().run_tests(language)

    @property
    def file_label(self) -> str:
        return FILE_LABEL_FIX_FUNCTIONS

    # Code view
    def code_lines(self) -> list[dict[str, Any]]:
        """13 lines: count_ssr (6), a blank separator, sell_total (6); editable lines show the chosen option."""
        lines: list[dict[str, Any]] = []
        for function_id in FUNCTION_ORDER:
            if lines:
                lines.append(self._line(None, 0, "", is_blank=True))
            for line_no, (line_id, fixed_code) in enumerate(FUNCTION_LAYOUT[function_id], start=1):
                code = LINE_OPTIONS[line_id][self.choices[line_id]][0] if line_id else fixed_code
                lines.append(self._line(line_id, line_no, code))
        return lines

    def _line(self, line_id: str | None, line_no: int, code: str, is_blank: bool = False) -> dict[str, Any]:
        is_edited = bool(line_id) and self.choices[line_id] != STARTER_CHOICES[line_id]
        return {
            "line_id": line_id,
            "line_no": line_no,
            "code": code,
            "is_editable": bool(line_id),
            "is_edited": is_edited,
            "is_blank": is_blank,
        }

    @property
    def open_line_index(self) -> int | None:
        """Index in `code_lines()` of the line whose picker is open (to anchor the popover)."""
        if self.open_line_id is None:
            return None
        ids = [line["line_id"] for line in self.code_lines()]
        return ids.index(self.open_line_id) if self.open_line_id in ids else None

    @property
    def edited_count(self) -> int:
        return sum(1 for line_id in LINE_ORDER if self.choices[line_id] != STARTER_CHOICES[line_id])

    @property
    def hint_line_ids(self) -> tuple[str, ...]:
        """Lines highlighted in the gutter: Lia's walkthrough focus, or the bug lines after hint 2."""
        if self.showing_walkthrough:
            focus_id = self.walkthrough_focus_id
            return (focus_id,) if focus_id else ()
        if self.max_hint_tier < HINT_TIER_SHOWS_BUG_LINES:
            return ()
        return BUG_LINES

    # Picker actions
    def toggle_line_picker(self, line_id: str) -> None:
        """Open the picker on `line_id`, close it if already open; ignores fixed lines."""
        if line_id not in LINE_OPTIONS:
            return
        self.open_line_id = None if self.open_line_id == line_id else line_id

    def close_line_picker(self) -> None:
        self.open_line_id = None

    def line_options(self, line_id: str, language: str | None = DEFAULT_LANGUAGE) -> list[dict[str, Any]]:
        """Options of an editable line, marking the current and the original one."""
        options = LINE_OPTIONS.get(line_id, ())
        return [
            {
                "option_index": index,
                "code": code,
                "label": resolve_localized(OPTION_LABELS[(line_id, index)], language)
                if (line_id, index) in OPTION_LABELS
                else None,
                "is_current": self.choices.get(line_id) == index,
                "is_original": index == ORIGINAL_OPTION,
            }
            for index, (code, _token) in enumerate(options)
        ]

    def choose_line_option(self, line_id: str, option_index: int) -> None:
        """Swap a line to another option and close the picker; only a real change marks the draft dirty."""
        if line_id not in LINE_OPTIONS or not 0 <= option_index < len(LINE_OPTIONS[line_id]):
            return
        self.open_line_id = None
        if self.choices[line_id] == option_index:
            return
        self.choices[line_id] = option_index
        self._mark_dirty()

    # Results
    def preview_rows(self) -> list[dict[str, Any]]:
        if self.last_result is not None:
            return self.last_result.rows_preview
        return [
            {
                ROW_FUNCTION: function_id,
                ROW_CASE: case_id,
                ROW_INPUT_IDS: list(item_ids),
                ROW_EXPECTED: self.engine.expected_value(function_id, item_ids),
                ROW_ACTUAL: None,
                ROW_STATUS: STATUS_PENDING,
            }
            for function_id, case_id, item_ids in TEST_CASES
        ]

    def test_groups(self, language: str | None = DEFAULT_LANGUAGE) -> list[dict[str, Any]]:
        """Cases grouped per function for the right-hand table."""
        is_pending = self.last_result is None
        groups: list[dict[str, Any]] = []
        for function_id in FUNCTION_ORDER:
            rows = [row for row in self.preview_rows() if row[ROW_FUNCTION] == function_id]
            cases = [
                {
                    "input_text": resolve_localized(CASE_LABELS[row[ROW_CASE]], language),
                    "expected_text": format_value(row[ROW_EXPECTED]),
                    "actual_text": PENDING_TEXT if is_pending else format_value(row[ROW_ACTUAL]),
                    "actual_is_error": not is_pending and row[ROW_ACTUAL] is None,
                    "status": row[ROW_STATUS],
                }
                for row in rows
            ]
            groups.append(
                {
                    "function_id": function_id,
                    "function_signature": FUNCTION_SIGNATURES[function_id],
                    "passed": sum(1 for row in rows if row[ROW_STATUS] == STATUS_PASS),
                    "total": len(rows),
                    "cases": cases,
                }
            )
        return groups
