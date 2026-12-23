"""Training extra (Yara, IF/ELIF/ELSE review): "Pre-Event Cleanup".

Only in the main-menu "Desafios" mode. Same engine and screen as Chapter 0's backpack filter,
new business rule: the anniversary event needs SR as upgrade material, so only SR is kept
and R joins C in the sell pile. The starter draft still carries the old rule
(`rarity in ("R", "SR") -> KEEP`), so the first test shows the R being kept.
Teaches (review + twist): when the request changes, the rule must change with it.
"""

from engines.challenges.backpack_filter.content import ARC_INDEX_CH00, CH00_FILTER_VARIANT
from engines.challenges.backpack_filter.engine import BackpackFilterEngine
from engines.challenges.backpack_filter.rules import (
    COND_ELSE,
    COND_R_OR_SR,
    COND_SR,
    COND_SSR,
    ERR_UNMATCHED_ITEM,
    ERR_WRONG_ACTION,
)
from engines.challenges.backpack_filter.variant import FilterVariant
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, MODE_LOGIC_BLOCKS, ChallengeDefinition
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_YARA
from engines.data.datasets import (
    ACTION_KEEP,
    ACTION_LOCK_SSR,
    ACTION_SELL,
    CH00_EVENT_BACKPACK_ITEMS,
    RARITY_C,
    RARITY_R,
    RARITY_SR,
    RARITY_SSR,
    TABLE_ITEMS,
)

CHALLENGE_ID_EXTRA_EVENT_FILTER = "extra_event_filter"
EXTRA_MAX_FAILED_TESTS_FOR_S = 5

EVENT_EXPECTED_BY_RARITY: dict[str, str] = {
    RARITY_SSR: ACTION_LOCK_SSR,
    RARITY_SR: ACTION_KEEP,
    RARITY_R: ACTION_SELL,
    RARITY_C: ACTION_SELL,
}

WALKTHROUGH_STEPS: tuple[tuple[str | None, dict[str, str]], ...] = (
    (
        None,
        {
            LANG_PT_BR: "Lia: Passo 1 — antes de mexer, relê o pedido novo: só o SR fica. O R agora vai pra venda.",
            LANG_EN: (
                "Lia: Step 1 — before touching anything, reread "
                "the new request: only SR stays. R is now for sale."
            ),
            LANG_JA: "リア：ステップ1、まず新しい依頼を読み直して。残すのはSRだけ。Rも売る側になったよ。",
        },
    ),
    (
        None,
        {
            LANG_PT_BR: 'Lia: Passo 2 — o SSR continua intocável: `IF rarity == "SSR"` → LOCK_SSR, no topo.',
            LANG_EN: 'Lia: Step 2 — the SSR is still untouchable: `IF rarity == "SSR"` → LOCK_SSR, at the top.',
            LANG_JA: 'リア：ステップ2、SSRは今も守る：一番上に `IF rarity == "SSR"` → LOCK_SSR。',
        },
    ),
    (
        None,
        {
            LANG_PT_BR: (
                'Lia: Passo 3 — a regra velha `in ("R", "SR")` guarda o R. Troca por `rarity == "SR"` → KEEP.'
            ),
            LANG_EN: 'Lia: Step 3 — the old rule `in ("R", "SR")` keeps the R. Swap it for `rarity == "SR"` → KEEP.',
            LANG_JA: 'リア：ステップ3、古い `in ("R", "SR")` だとRも残る。`rarity == "SR"` → KEEP に変えて。',
        },
    ),
    (
        None,
        {
            LANG_PT_BR: "Lia: Passo 4 — R e C sobraram juntos: o `ELSE` → SELL pega os dois. Testa!",
            LANG_EN: "Lia: Step 4 — R and C are what's left: `ELSE` → SELL catches both. Test it!",
            LANG_JA: "リア：ステップ4、残りはRとC。`ELSE` → SELL で両方拾える。テストして！",
        },
    ),
)

EXTRA_EVENT_FILTER_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_EXTRA_EVENT_FILTER,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_YARA,
    mode=MODE_LOGIC_BLOCKS,
    title={
        LANG_PT_BR: "Treino: Faxina Pré-Evento",
        LANG_EN: "Training: Pre-Event Cleanup",
        LANG_JA: "トレーニング：イベント前の大掃除",
    },
    prompt={
        LANG_PT_BR: (
            'O evento vai usar SR como material. Regra nova: proteger "SSR" ("LOCK_SSR"), '
            'guardar só "SR" ("KEEP") e vender "R" e "C" ("SELL").'
        ),
        LANG_EN: (
            'The event will use SR as material. New rule: protect "SSR" ("LOCK_SSR"), '
            'keep only "SR" ("KEEP") and sell "R" and "C" ("SELL").'
        ),
        LANG_JA: 'イベントでSRを素材に使う。新ルール："SSR" は "LOCK_SSR"、"SR" だけ "KEEP"、"R" と "C" は "SELL"。',
    },
    hints={
        1: {
            LANG_PT_BR: (
                "Lia: O pedido mudou, então a regra muda junto. Compara o que o código guarda com o que a Yara pediu."
            ),
            LANG_EN: (
                "Lia: The request changed, so the rule changes too. Compare what the code keeps with what Yara asked."
            ),
            LANG_JA: "リア：依頼が変わったらルールも変わる。コードが残すものとヤラの依頼を比べてみて。",
        },
        2: {
            LANG_PT_BR: 'Yara: Regra 1 continua `IF rarity == "SSR"` → LOCK_SSR. A Regra 2 tem que pegar só o "SR".',
            LANG_EN: 'Yara: Rule 1 is still `IF rarity == "SSR"` → LOCK_SSR. Rule 2 must catch only "SR".',
            LANG_JA: 'ヤラ：ルール1は `IF rarity == "SSR"` → LOCK_SSR のまま。ルール2は "SR" だけを拾うこと。',
        },
        3: {
            LANG_PT_BR: (
                'Lia: Cola! Regra 1: IF rarity == "SSR" → "LOCK_SSR" | Regra 2: ELIF rarity == "SR" → "KEEP" | '
                'Regra 3: ELSE → "SELL".'
            ),
            LANG_EN: (
                'Lia: Cheat sheet! Rule 1: IF rarity == "SSR" → "LOCK_SSR" | Rule 2: ELIF rarity == "SR" → "KEEP" | '
                'Rule 3: ELSE → "SELL".'
            ),
            LANG_JA: (
                'リア：カンペ！ルール1：IF rarity == "SSR" → "LOCK_SSR" | ルール2：ELIF rarity == "SR" → "KEEP" | '
                'ルール3：ELSE → "SELL"'
            ),
        },
    },
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    max_failed_tests_for_s=EXTRA_MAX_FAILED_TESTS_FOR_S,
    walkthrough=WALKTHROUGH_STEPS,
)

_FEEDBACK_OVERRIDES: dict[str, dict[str, str]] = {
    ERR_WRONG_ACTION: {
        LANG_PT_BR: "O Silver Knight Shield ficou na mochila. Era a regra de ontem: hoje o R vai pra venda.",
        LANG_EN: "The Silver Knight Shield stayed in the backpack. That was yesterday's rule: today R is for sale.",
        LANG_JA: "シルバーナイトシールドが残ってる。それは昨日のルール。今日はRも売るのよ。",
    },
    ERR_UNMATCHED_ITEM: {
        LANG_PT_BR: "Tem item que não bateu em regra nenhuma. Fecha com um `ELSE` no fundo pra ninguém sobrar.",
        LANG_EN: "Some item matched no rule at all. Close with an `ELSE` at the bottom so nothing is left over.",
        LANG_JA: "どのルールにも合わないアイテムがあるわ。一番下を `ELSE` で締めて、取りこぼしをなくして。",
    },
    FEEDBACK_PASS_HIGH: {
        LANG_PT_BR: "Dois SR guardados pro evento, o resto virou ouro. ...Hmph. Mudou o pedido e você mudou junto.",
        LANG_EN: "Two SR saved for the event, the rest turned into gold. ...Hmph. The request changed and so did you.",
        LANG_JA: "イベント用にSRが2つ、残りはゴールドに。…ふぅん。依頼が変わったら、ちゃんと合わせたわね。",
    },
    FEEDBACK_PASS_B: {
        LANG_PT_BR: "Passou. Com cola. Da próxima, lê o pedido antes de mexer no código.",
        LANG_EN: "Passed. With the cheat sheet. Next time, read the request before touching the code.",
        LANG_JA: "合格。カンペ付きでね。次はコードを触る前に依頼を読みなさい。",
    },
}

PRETEST_MESSAGE: dict[str, str] = {
    LANG_PT_BR: "Lia: Deixei o filtro de ontem carregado. Testa primeiro e vê o que não bate com o pedido novo!",
    LANG_EN: "Lia: I loaded yesterday's filter. Test it first and see what doesn't match the new request!",
    LANG_JA: "リア：昨日のフィルターを入れておいたよ。まずテストして、新しい依頼と合わないところを探そう！",
}

EXTRA_EVENT_FILTER_VARIANT = FilterVariant(
    definition=EXTRA_EVENT_FILTER_DEFINITION,
    items=tuple(CH00_EVENT_BACKPACK_ITEMS),
    starter_rules=((COND_R_OR_SR, ACTION_KEEP), (COND_SSR, ACTION_LOCK_SSR), (COND_ELSE, ACTION_SELL)),
    feedback_messages={**CH00_FILTER_VARIANT.feedback_messages, **_FEEDBACK_OVERRIDES},
    pretest_message=PRETEST_MESSAGE,
    expected_by_rarity=EVENT_EXPECTED_BY_RARITY,
)

# Correct answer, shared with the tests (any SSR/SR order works; ELSE must close).
EXTRA_EVENT_FILTER_SOLUTION: tuple[tuple[str, str], ...] = (
    (COND_SSR, ACTION_LOCK_SSR),
    (COND_SR, ACTION_KEEP),
    (COND_ELSE, ACTION_SELL),
)


def build_extra_event_filter_engine() -> BackpackFilterEngine:
    return BackpackFilterEngine(variant=EXTRA_EVENT_FILTER_VARIANT)
