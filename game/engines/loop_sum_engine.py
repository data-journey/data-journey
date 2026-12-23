"""Chapter 0, challenge 2: `for` loop with an accumulator (`sell_total(items)`).

- `LoopSumEngine(BaseChallengeEngine)` simulates the 4-slot skeleton over `items`
  with dispatch tables (no `exec`/`eval`) and returns a per-item trace.
- `LoopSumSession(ChallengeSessionBase)` holds the draft and the slot actions of the
  `laptop_loop_challenge` screen.
Spec: `openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/spec.md`.
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from engines.base import MAX_HINT_TIER, BaseChallengeEngine
from engines.contracts import (
    DEFAULT_LANGUAGE,
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
    MODE_LOOP_BLOCKS,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    STATUS_SKIPPED,
    ChallengeDefinition,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.datasets import CH00_BACKPACK_ITEMS, TABLE_ITEMS
from engines.item_code import (
    COND_NOT_SSR,
    COND_RARITY_C,
    COND_RARITY_SSR,
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_KEPT_ITEMS,
    ERR_SUMS_SSR,
    EXPR_BLUSH,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_HAPPY,
    EXPR_PANIC,
    EXPR_SHOCK,
    EXPR_SMUG,
    FEEDBACK_PASS_B,
    FEEDBACK_PASS_HIGH,
    HINT_MENTOR_DISPATCH,
    KEY_ITEM_NAME,
    KEY_RARITY,
    KEY_SELL_GOLD,
    MENTOR_LIA,
    MENTOR_YARA,
    POSITION_AFTER_LOOP,
    POSITION_BEFORE_LOOP,
    POSITION_INSIDE_LOOP,
    matches,
)
from engines.progression import RANK_A, RANK_S, compute_mastery_rank
from engines.session_base import ChallengeSessionBase

CHALLENGE_ID_LOOP_SUM = "ch00_loop_sum"
ARC_INDEX_CH00 = 0
SEQUENCE_INDEX_LOOP_SUM = 2
CH00_SEQUENCE_TOTAL = 3
CH00_MAX_FAILED_TESTS_FOR_S = 5
FILE_LABEL_LOOP_SUM = "sell_total.py"

SLOT_TOTAL_INIT = "init_position"
SLOT_CONDITION = "condition"
SLOT_OPERATION = "operation"
SLOT_RETURN = "return_position"
SLOT_IDS: tuple[str, ...] = (SLOT_TOTAL_INIT, SLOT_CONDITION, SLOT_OPERATION, SLOT_RETURN)
SLOT_TAGS: dict[str, str] = {
    SLOT_TOTAL_INIT: "S1",
    SLOT_CONDITION: "S2",
    SLOT_OPERATION: "S3",
    SLOT_RETURN: "S4",
}

OP_ADD_GOLD = 'total += item["sell_gold"]'
OP_ADD_ONE = "total += 1"
OP_ASSIGN_GOLD = 'total = item["sell_gold"]'

SLOT_OPTIONS: dict[str, tuple[str, ...]] = {
    SLOT_TOTAL_INIT: (POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP),
    SLOT_CONDITION: (COND_RARITY_C, COND_RARITY_SSR, COND_NOT_SSR),
    SLOT_OPERATION: (OP_ADD_GOLD, OP_ADD_ONE, OP_ASSIGN_GOLD),
    SLOT_RETURN: (POSITION_AFTER_LOOP, POSITION_INSIDE_LOOP),
}
POSITION_SLOTS: tuple[str, ...] = (SLOT_TOTAL_INIT, SLOT_RETURN)

CORRECT_DRAFT: dict[str, str] = {
    SLOT_TOTAL_INIT: POSITION_BEFORE_LOOP,
    SLOT_CONDITION: COND_RARITY_C,
    SLOT_OPERATION: OP_ADD_GOLD,
    SLOT_RETURN: POSITION_AFTER_LOOP,
}
STARTER_DRAFT: dict[str, str] = {
    SLOT_TOTAL_INIT: POSITION_INSIDE_LOOP,
    SLOT_CONDITION: COND_NOT_SSR,
    SLOT_OPERATION: OP_ADD_GOLD,
    SLOT_RETURN: POSITION_AFTER_LOOP,
}

_OPERATIONS: dict[str, Callable[[int, dict[str, Any]], int]] = {
    OP_ADD_GOLD: lambda total, item: total + item[KEY_SELL_GOLD],
    OP_ADD_ONE: lambda total, _item: total + 1,
    OP_ASSIGN_GOLD: lambda _total, item: item[KEY_SELL_GOLD],
}

ERR_INVALID_DRAFT = "INVALID_DRAFT"
ERR_ACCUMULATOR_RESET = "ACCUMULATOR_RESET"
ERR_TOTAL_OVERWRITTEN = "TOTAL_OVERWRITTEN"
ERR_COUNTS_INSTEAD_OF_SUM = "COUNTS_INSTEAD_OF_SUM"

# (slot, wrong value) -> error code; priority order below.
_WRONG_VALUE_ERRORS: dict[tuple[str, str], str] = {
    (SLOT_RETURN, POSITION_INSIDE_LOOP): ERR_RETURN_INSIDE_LOOP,
    (SLOT_CONDITION, COND_RARITY_SSR): ERR_SUMS_SSR,
    (SLOT_CONDITION, COND_NOT_SSR): ERR_SUMS_KEPT_ITEMS,
    (SLOT_TOTAL_INIT, POSITION_INSIDE_LOOP): ERR_ACCUMULATOR_RESET,
    (SLOT_OPERATION, OP_ASSIGN_GOLD): ERR_TOTAL_OVERWRITTEN,
    (SLOT_OPERATION, OP_ADD_ONE): ERR_COUNTS_INSTEAD_OF_SUM,
}
ERROR_PRIORITY: tuple[str, ...] = (
    ERR_RETURN_INSIDE_LOOP,
    ERR_SUMS_SSR,
    ERR_SUMS_KEPT_ITEMS,
    ERR_ACCUMULATOR_RESET,
    ERR_TOTAL_OVERWRITTEN,
    ERR_COUNTS_INSTEAD_OF_SUM,
)
ERROR_SLOT: dict[str, str] = {code: slot for (slot, _value), code in _WRONG_VALUE_ERRORS.items()}

_ERROR_MENTOR_DISPATCH: dict[str, tuple[str, str]] = {
    ERR_INVALID_DRAFT: (MENTOR_LIA, EXPR_PANIC),
    ERR_RETURN_INSIDE_LOOP: (MENTOR_YARA, EXPR_SMUG),
    ERR_SUMS_SSR: (MENTOR_YARA, EXPR_SHOCK),
    ERR_SUMS_KEPT_ITEMS: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_ACCUMULATOR_RESET: (MENTOR_LIA, EXPR_PANIC),
    ERR_TOTAL_OVERWRITTEN: (MENTOR_LIA, EXPR_EXPLAINING),
    ERR_COUNTS_INSTEAD_OF_SUM: (MENTOR_LIA, EXPR_GRIN),
}

ENTERED_YES = "yes"
ENTERED_NO = "no"
ENTERED_SKIPPED = "skipped"

ROW_ITEM_NAME = "item_name"
ROW_RARITY = "rarity"
ROW_MATCHED = "matched"
ROW_ENTERED = "entered_if"
ROW_ACTUAL_TOTAL = "actual_total"
ROW_EXPECTED_MATCHED = "expected_matched"
ROW_EXPECTED_TOTAL = "expected_total"
ROW_STATUS = "status"
ROW_IS_SUMMARY = "is_summary"

ENTERED_LABELS: dict[str, dict[str, str]] = {
    ENTERED_YES: {LANG_PT_BR: "sim", LANG_EN: "yes", LANG_JA: "はい"},
    ENTERED_NO: {LANG_PT_BR: "não", LANG_EN: "no", LANG_JA: "いいえ"},
    ENTERED_SKIPPED: {LANG_PT_BR: "não rodou", LANG_EN: "skipped", LANG_JA: "未実行"},
}
SLOT_LABELS: dict[str, dict[str, str]] = {
    SLOT_TOTAL_INIT: {LANG_PT_BR: "Onde zera o total", LANG_EN: "Where total starts", LANG_JA: "total の初期化"},
    SLOT_CONDITION: {LANG_PT_BR: "Condição do if", LANG_EN: "The if condition", LANG_JA: "if の条件"},
    SLOT_OPERATION: {LANG_PT_BR: "Conta no total", LANG_EN: "Total operation", LANG_JA: "total の計算"},
    SLOT_RETURN: {LANG_PT_BR: "Onde devolve", LANG_EN: "Where it returns", LANG_JA: "return の位置"},
}
POSITION_LABELS: dict[str, dict[str, str]] = {
    POSITION_BEFORE_LOOP: {LANG_PT_BR: "antes do for", LANG_EN: "before the for", LANG_JA: "for の前"},
    POSITION_INSIDE_LOOP: {LANG_PT_BR: "dentro do for", LANG_EN: "inside the for", LANG_JA: "for の中"},
    POSITION_AFTER_LOOP: {LANG_PT_BR: "depois do for", LANG_EN: "after the for", LANG_JA: "for のあと"},
}

INDENT = "    "
CODE_DEF = "def sell_total(items):"
CODE_FOR = INDENT + "for item in items:"
CODE_INIT = "total = 0"
CODE_RETURN = "return total"

# Lia's step-by-step reasoning (unlocked after hint 3 + a failed test). Step: (focus slot or None, text).
WALKTHROUGH_STEPS: tuple[tuple[str | None, dict[str, str]], ...] = (
    (SLOT_TOTAL_INIT, {
        LANG_PT_BR: (
            "Lia: Passo 1 — a função devolve UMA soma. Ela nasce "
            "com `total = 0` ANTES do laço, senão zera a cada volta."
        ),
        LANG_EN: (
            "Lia: Step 1 — the function returns ONE sum. It starts "
            "as `total = 0` BEFORE the loop, or it resets every lap."
        ),
        LANG_JA: "リア：ステップ1、返すのは合計ひとつ。`total = 0` はループの前！中だと毎回リセット。",
    }),
    (SLOT_CONDITION, {
        LANG_PT_BR: (
            'Lia: Passo 2 — em cada volta pergunta: esse item '
            'vai ser vendido? Só o C: `item["rarity"] == "C"`.'
        ),
        LANG_EN: 'Lia: Step 2 — each lap, ask: is this item sold? Only C is: `item["rarity"] == "C"`.',
        LANG_JA: 'リア：ステップ2、毎回「これは売る？」と聞く。売るのはCだけ：`item["rarity"] == "C"`',
    }),
    (SLOT_OPERATION, {
        LANG_PT_BR: (
            'Lia: Passo 3 — vendeu? O ouro ENTRA na soma: `total '
            '+= item["sell_gold"]`. Com `=` só sobra o último.'
        ),
        LANG_EN: (
            'Lia: Step 3 — sold? Its gold JOINS the sum: `total += '
            'item["sell_gold"]`. With `=` only the last one stays.'
        ),
        LANG_JA: 'リア：ステップ3、売るなら金貨を足す：`total += item["sell_gold"]`。`=` だと最後だけ残る。',
    }),
    (SLOT_RETURN, {
        LANG_PT_BR: (
            "Lia: Passo 4 — `return` só DEPOIS do laço, quando todos "
            "os itens passaram. Dentro, a função sai na 1ª volta."
        ),
        LANG_EN: (
            "Lia: Step 4 — `return` only AFTER the loop, once every "
            "item went by. Inside, the function quits on lap 1."
        ),
        LANG_JA: "リア：ステップ4、`return` はループのあと。中に置くと1周目で終わっちゃう。",
    }),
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
            '`sell_total(items)` を組み立てて、売るアイテム（"SELL"）の `sell_gold` だけを'
            "合計してください。正解は 35。"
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

_PRETEST_MESSAGE: dict[str, str] = {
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

_FEEDBACK_MESSAGES: dict[str, dict[str, str]] = {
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


@dataclass(frozen=True)
class LoopVariant:
    """Content of one `for`-loop accumulator challenge; the simulation and session stay shared.

    `wrong_value_errors` maps (slot, wrong option) -> error code; `error_priority` orders them.
    """

    definition: ChallengeDefinition
    items: tuple[dict[str, Any], ...]
    slot_options: dict[str, tuple[str, ...]]
    correct_draft: dict[str, str]
    starter_draft: dict[str, str]
    wrong_value_errors: dict[tuple[str, str], str]
    error_priority: tuple[str, ...]
    error_mentors: dict[str, tuple[str, str]]
    feedback_messages: dict[str, dict[str, str]]
    pretest_message: dict[str, str]
    file_label: str
    code_def: str
    pass_mentor_high: tuple[str, str] = (MENTOR_YARA, EXPR_BLUSH)
    pass_mentor_b: tuple[str, str] = (MENTOR_YARA, EXPR_HAPPY)

    @property
    def error_slot(self) -> dict[str, str]:
        """Error code -> slot it points at (drives the ✗ marker and the hint-3 highlight)."""
        return {code: slot for (slot, _value), code in self.wrong_value_errors.items()}


def simulate_sell_total(draft: dict[str, str], items: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    """Run the drafted `sell_total` over `items` and return (per-item trace, returned total).

    With `total = 0` inside the loop it resets at the start of every iteration; with
    `return total` inside the loop the function stops after the first item.
    """
    operation = _OPERATIONS[draft[SLOT_OPERATION]]
    resets_each_item = draft[SLOT_TOTAL_INIT] == POSITION_INSIDE_LOOP
    returns_early = draft[SLOT_RETURN] == POSITION_INSIDE_LOOP
    total = 0
    returned = 0
    trace: list[dict[str, Any]] = []
    for item in items:
        if trace and returns_early:
            trace.append({ROW_MATCHED: None, ROW_ACTUAL_TOTAL: None})
            continue
        if resets_each_item:
            total = 0
        matched = matches(draft[SLOT_CONDITION], item)
        if matched:
            total = operation(total, item)
        trace.append({ROW_MATCHED: matched, ROW_ACTUAL_TOTAL: total})
        if returns_early:
            returned = total
    return trace, returned if returns_early and trace else total


def is_valid_draft(draft: Any, slot_options: dict[str, tuple[str, ...]] = SLOT_OPTIONS) -> bool:
    """True when `draft` has a known option in every slot."""
    if not isinstance(draft, dict):
        return False
    return all(draft.get(slot) in slot_options[slot] for slot in SLOT_IDS)


def _row_status(matched: bool | None, row_passed: bool) -> str:
    """SKIPPED when the iteration never ran (return inside the loop), else PASS/FAIL."""
    if matched is None:
        return STATUS_SKIPPED
    return STATUS_PASS if row_passed else STATUS_FAIL


def _entered_key(matched: bool | None) -> str:
    if matched is None:
        return ENTERED_SKIPPED
    return ENTERED_YES if matched else ENTERED_NO


LOOP_SUM_VARIANT = LoopVariant(
    definition=LOOP_SUM_DEFINITION,
    items=tuple(CH00_BACKPACK_ITEMS),
    slot_options=SLOT_OPTIONS,
    correct_draft=CORRECT_DRAFT,
    starter_draft=STARTER_DRAFT,
    wrong_value_errors=_WRONG_VALUE_ERRORS,
    error_priority=ERROR_PRIORITY,
    error_mentors=_ERROR_MENTOR_DISPATCH,
    feedback_messages=_FEEDBACK_MESSAGES,
    pretest_message=_PRETEST_MESSAGE,
    file_label=FILE_LABEL_LOOP_SUM,
    code_def=CODE_DEF,
)


class LoopSumEngine(BaseChallengeEngine):
    """Pure-Python validator for the Chapter 0 `for`-loop accumulator challenge."""

    def __init__(self, items: list[dict[str, Any]] | None = None, variant: LoopVariant = LOOP_SUM_VARIANT) -> None:
        self.variant = variant
        self._items: list[dict[str, Any]] = list(items) if items is not None else list(variant.items)
        self._expected_trace, self._expected_total = simulate_sell_total(variant.correct_draft, self._items)

    @property
    def definition(self) -> ChallengeDefinition:
        return self.variant.definition

    @property
    def items(self) -> list[dict[str, Any]]:
        return list(self._items)

    @property
    def expected_total(self) -> int:
        return self._expected_total

    @property
    def expected_row_totals(self) -> list[int]:
        """Correct running total after each item (shown before the first test, too)."""
        return [row[ROW_ACTUAL_TOTAL] for row in self._expected_trace]

    def default_submission(self) -> dict[str, str]:
        """Starter draft: condition sums kept items and `total = 0` sits inside the loop."""
        return dict(self.variant.starter_draft)

    def first_error(self, draft: dict[str, str]) -> str | None:
        """Highest-priority diagnostic code among the wrong slots, or None when all are right."""
        detected = {self.variant.wrong_value_errors.get((slot, draft[slot])) for slot in SLOT_IDS}
        return next((code for code in self.variant.error_priority if code in detected), None)

    def build_rows(self, trace: list[dict[str, Any]], language: str) -> list[dict[str, Any]]:
        """Merge the actual trace with the expected one into display rows (status per item)."""
        rows: list[dict[str, Any]] = []
        for item, actual, expected in zip(self._items, trace, self._expected_trace, strict=True):
            row_passed = actual[ROW_MATCHED] == expected[ROW_MATCHED] and (
                actual[ROW_ACTUAL_TOTAL] == expected[ROW_ACTUAL_TOTAL]
            )
            status = _row_status(actual[ROW_MATCHED], row_passed)
            rows.append(
                {
                    ROW_ITEM_NAME: item[KEY_ITEM_NAME],
                    ROW_RARITY: item[KEY_RARITY],
                    ROW_MATCHED: actual[ROW_MATCHED],
                    ROW_ENTERED: resolve_localized(ENTERED_LABELS[_entered_key(actual[ROW_MATCHED])], language),
                    ROW_ACTUAL_TOTAL: actual[ROW_ACTUAL_TOTAL],
                    ROW_EXPECTED_MATCHED: expected[ROW_MATCHED],
                    ROW_EXPECTED_TOTAL: expected[ROW_ACTUAL_TOTAL],
                    ROW_STATUS: status,
                }
            )
        return rows

    def _result(self, passed: bool, rows: list[dict[str, Any]], code: str, language: str) -> ChallengeResult:
        mentor_id, expression = self.variant.error_mentors.get(code, (MENTOR_YARA, EXPR_BLUSH))
        return ChallengeResult(
            passed=passed,
            rows_preview=rows,
            error_code=None if passed else code,
            mentor_id=mentor_id,
            mentor_expression=expression,
            feedback_message=resolve_localized(self.variant.feedback_messages[code], language),
            mastery_rank=None,
        )

    def evaluate(
        self,
        submission: Any,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = 0,
    ) -> ChallengeResult:
        """Simulate the drafted function and diagnose the first wrong slot by priority."""
        active_language = normalize_language(language)
        if not is_valid_draft(submission, self.variant.slot_options):
            return self._result(False, [], ERR_INVALID_DRAFT, active_language)
        trace, _returned = simulate_sell_total(submission, self._items)
        rows = self.build_rows(trace, active_language)
        error_code = self.first_error(submission)
        if error_code is not None:
            return self._result(False, rows, error_code, active_language)
        mastery_rank = compute_mastery_rank(max_hint_tier)
        is_high_rank = mastery_rank in (RANK_S, RANK_A)
        result = self._result(True, rows, FEEDBACK_PASS_HIGH if is_high_rank else FEEDBACK_PASS_B, active_language)
        pass_mentor = self.variant.pass_mentor_high if is_high_rank else self.variant.pass_mentor_b
        result.mentor_id, result.mentor_expression = pass_mentor
        result.mastery_rank = mastery_rank
        return result


class LoopSumSession(ChallengeSessionBase):
    """Testable ViewModel for the `laptop_loop_challenge` screen (4 cyclable slots + trace)."""

    def __init__(self, engine: LoopSumEngine | None = None, is_replay: bool = False) -> None:
        super().__init__(engine or LoopSumEngine(), is_replay=is_replay)
        self.draft: dict[str, str] = self.engine.default_submission()
        self.last_total: int | None = None

    # ChallengeSessionBase hooks
    def current_submission(self) -> dict[str, str]:
        return dict(self.draft)

    def _restore_starter_draft(self) -> None:
        self.draft = self.engine.default_submission()
        self.last_total = None

    def hint_mentor(self, tier: int) -> tuple[str, str]:
        return HINT_MENTOR_DISPATCH[tier]

    def pretest_panel(self) -> tuple[str, str, dict[str, str]]:
        return MENTOR_LIA, EXPR_GRIN, self.engine.variant.pretest_message

    def run_tests(self, language: str | None = DEFAULT_LANGUAGE) -> ChallengeResult:
        """Run the shared test flow and keep the value the drafted function returned."""
        result = super().run_tests(language)
        is_valid = is_valid_draft(self.draft, self.engine.variant.slot_options)
        self.last_total = simulate_sell_total(self.draft, self.engine.items)[1] if is_valid else None
        return result

    # Slots
    @property
    def slot_ids(self) -> tuple[str, ...]:
        return SLOT_IDS

    @property
    def file_label(self) -> str:
        return self.engine.variant.file_label

    def slot_tag(self, slot_id: str) -> str:
        return SLOT_TAGS.get(slot_id, "")

    def slot_label(self, slot_id: str, language: str | None = DEFAULT_LANGUAGE) -> str:
        return resolve_localized(SLOT_LABELS.get(slot_id, {}), language)

    def slot_display(self, slot_id: str, language: str | None = DEFAULT_LANGUAGE) -> dict[str, Any]:
        """Current slot value: positions are localized words, condition/operation are code."""
        value = self.draft.get(slot_id, "")
        if slot_id in POSITION_SLOTS:
            return {"text": resolve_localized(POSITION_LABELS.get(value, {}), language), "is_code": False}
        return {"text": value, "is_code": True}

    def cycle_slot(self, slot_id: str, step: int = 1) -> None:
        """Move a slot to the next/previous option (wraps around); unknown slots are ignored."""
        options = self.engine.variant.slot_options.get(slot_id)
        if not options:
            return
        current = self.draft.get(slot_id)
        position = options.index(current) if current in options else 0
        self.draft[slot_id] = options[(position + step) % len(options)]
        self._mark_dirty()

    def code_lines(self) -> list[dict[str, Any]]:
        """Always 8 code lines; the unused position of S1/S4 is a ghost line (no code)."""
        init_before = self.draft[SLOT_TOTAL_INIT] == POSITION_BEFORE_LOOP
        return_after = self.draft[SLOT_RETURN] == POSITION_AFTER_LOOP
        layout = (
            (self.engine.variant.code_def, None, False),
            (INDENT + CODE_INIT, SLOT_TOTAL_INIT, not init_before),
            (CODE_FOR, None, False),
            (INDENT * 2 + CODE_INIT, SLOT_TOTAL_INIT, init_before),
            (INDENT * 2 + "if " + self.draft[SLOT_CONDITION] + ":", SLOT_CONDITION, False),
            (INDENT * 3 + self.draft[SLOT_OPERATION], SLOT_OPERATION, False),
            (INDENT * 2 + CODE_RETURN, SLOT_RETURN, return_after),
            (INDENT + CODE_RETURN, SLOT_RETURN, not return_after),
        )
        return [
            {"line_no": number, "code": "" if is_ghost else code, "slot_id": slot_id, "is_ghost": is_ghost}
            for number, (code, slot_id, is_ghost) in enumerate(layout, start=1)
        ]

    # Feedback
    def is_flagged_slot(self, slot_id: str) -> bool:
        """True only for the slot behind the main error of the latest test (no pending edit)."""
        if self._dirty or self.last_result is None or self.last_result.error_code is None:
            return False
        return self.engine.variant.error_slot.get(self.last_result.error_code) == slot_id

    @property
    def hint_target_slot_id(self) -> str | None:
        """Slot to highlight: Lia's walkthrough focus, or the top wrong slot while hint 3 is shown."""
        if self.showing_walkthrough:
            return self.walkthrough_focus_id
        if not (self.showing_hint and self.max_hint_tier == MAX_HINT_TIER):
            return None
        error_code = self.engine.first_error(self.draft)
        return self.engine.variant.error_slot.get(error_code) if error_code else None

    def preview_rows(self) -> list[dict[str, Any]]:
        """Latest trace, or one pending row per item before the first test."""
        if self.last_result is not None:
            return self.last_result.rows_preview
        return [
            {
                ROW_ITEM_NAME: item[KEY_ITEM_NAME],
                ROW_RARITY: item[KEY_RARITY],
                ROW_MATCHED: None,
                ROW_ENTERED: "",
                ROW_ACTUAL_TOTAL: None,
                ROW_EXPECTED_TOTAL: expected_total,
                ROW_STATUS: STATUS_PENDING,
            }
            for item, expected_total in zip(self.engine.items, self.engine.expected_row_totals, strict=True)
        ]

    def trace_rows(self) -> list[dict[str, Any]]:
        return self.preview_rows()

    def total_summary(self) -> dict[str, Any]:
        """Returned total vs expected; the verdict of the test run."""
        expected = self.engine.expected_total
        if self.last_result is None:
            return {"actual": None, "expected": expected, "status": STATUS_PENDING}
        status = STATUS_PASS if self.last_result.passed else STATUS_FAIL
        return {"actual": self.last_total, "expected": expected, "status": status}
