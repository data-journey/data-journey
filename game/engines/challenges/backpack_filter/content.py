"""Chapter 0 content: definition, walkthrough, feedback texts and the default variant."""

from engines.challenges.backpack_filter.rules import (
    COND_C,
    COND_ELSE,
    COND_R,
    ERR_ELSE_BEFORE_IF,
    ERR_EMPTY_RULES,
    ERR_INVALID_RULE,
    ERR_SSR_NOT_LOCKED,
    ERR_SSR_SOLD,
    ERR_UNMATCHED_ITEM,
    ERR_WRONG_ACTION,
)
from engines.challenges.backpack_filter.variant import FilterVariant
from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, MODE_LOGIC_BLOCKS, ChallengeDefinition
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.datasets import ACTION_KEEP, ACTION_SELL, CH00_BACKPACK_ITEMS, TABLE_ITEMS

CHALLENGE_ID_CH00 = "ch00_backpack_filter"
ARC_INDEX_CH00 = 0


PRETEST_MESSAGE: dict[str, str] = {
    LANG_PT_BR: (
        "Lia: Já deixei um rascunho rodando aí! Clica em ▶ TESTAR REGRAS primeiro pra ver o que quebra — "
        "depois usa ◀ ▶ e ▲ ▼ pra consertar!"
    ),
    LANG_EN: (
        "Lia: I loaded the starter draft! Click ▶ TEST RULES first to see what breaks — then use ◀ ▶ and ▲ ▼ to fix it!"
    ),
    LANG_JA: (
        "リア：初期ルールを入れておいたよ！まずは ▶ ルールをテスト を押して何が壊れるか見てみて。"
        "それから ◀ ▶ と ▲ ▼ で直そう！"
    ),
}


SEQUENCE_INDEX_BACKPACK_FILTER = 1
CH00_SEQUENCE_TOTAL = 3

# Lia's step-by-step reasoning (unlocked after hint 3 + a failed test). Step: (focus id or None, text).
WALKTHROUGH_STEPS: tuple[tuple[str | None, dict[str, str]], ...] = (
    (
        None,
        {
            LANG_PT_BR: "Lia: Passo 1 — pergunta o que NUNCA pode acontecer. Vender o SSR! Então ele é a Regra 1.",
            LANG_EN: "Lia: Step 1 — ask what must NEVER happen. Selling the SSR! So it becomes Rule 1.",
            LANG_JA: "リア：ステップ1、絶対ダメなことは？SSRを売ること！だからルール1にする。",
        },
    ),
    (
        None,
        {
            LANG_PT_BR: (
                "Lia: Passo 2 — o código lê de cima pra baixo e "
                "para na primeira regra que bate. Proteção no topo!"
            ),
            LANG_EN: (
                "Lia: Step 2 — code reads top to bottom and stops "
                "at the first rule that matches. Guard goes on top!"
            ),
            LANG_JA: "リア：ステップ2、コードは上から読んで最初に合うルールで止まる。守りは一番上！",
        },
    ),
    (
        None,
        {
            LANG_PT_BR: (
                'Lia: Passo 3 — R e SR têm o mesmo destino, KEEP. '
                'Cabem numa condição só: `rarity in ("R", "SR")`.'
            ),
            LANG_EN: 'Lia: Step 3 — R and SR share one fate, KEEP. One condition fits both: `rarity in ("R", "SR")`.',
            LANG_JA: 'リア：ステップ3、RとSRは同じKEEP。条件ひとつでOK：`rarity in ("R", "SR")`',
        },
    ),
    (
        None,
        {
            LANG_PT_BR: "Lia: Passo 4 — quem não bateu em nada é o C: cai no `ELSE` e vira SELL. Monta e testa!",
            LANG_EN: (
                "Lia: Step 4 — whatever matched nothing is C: it "
                "falls to `ELSE` and becomes SELL. Build it and test!"
            ),
            LANG_JA: "リア：ステップ4、どれにも合わないのはC。`ELSE` でSELLにする。組んでテスト！",
        },
    ),
)

CH00_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_CH00,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_YARA,
    mode=MODE_LOGIC_BLOCKS,
    title={
        LANG_PT_BR: "Cap. 0: Filtro de Mochila (Nunca Venda Seu SSR!)",
        LANG_EN: "Ch. 0: Backpack Filter (Never Sell Your SSR!)",
        LANG_JA: "第0章：バックパックフィルター（SSRは絶対売るな！）",
    },
    prompt={
        LANG_PT_BR: (
            'Configure as regras na ordem correta para proteger rarity == "SSR" ("LOCK_SSR"), '
            'guardar "R" e "SR" ("KEEP") e vender o resto ("SELL").'
        ),
        LANG_EN: (
            'Arrange the rules in top-to-bottom order to protect rarity == "SSR" ("LOCK_SSR"), '
            'keep "R" and "SR" ("KEEP"), and sell everything else ("SELL").'
        ),
        LANG_JA: (
            '上から順にルールを設定し、rarity == "SSR" を "LOCK_SSR"、'
            '"R" と "SR" を "KEEP"、それ以外を "SELL" にしてください。'
        ),
    },
    hints={
        1: {
            LANG_PT_BR: (
                "Lia: Olha o truque — você só tem 3 slots para 4 raridades! "
                "Protege o item mais raro no topo, junta as duas raridades intermediárias em 1 única condição e deixa "
                "o resto pro ELSE no fundo."
            ),
            LANG_EN: (
                "Lia: Here is the trick — you only have 3 slots for 4 rarities! "
                "Guard the rarest tier at the top, group the two mid-tier rarities into 1 condition, and let ELSE "
                "catch the rest at the bottom."
            ),
            LANG_JA: (
                "リア：コツはね、4つのレアリティを3つの枠でさばくこと！一番レアなのを一番上で守って、"
                "真ん中2つは1つの条件にまとめて、残りを一番下の ELSE に任せよう！"
            ),
        },
        2: {
            LANG_PT_BR: (
                'Yara: Regra 1: IF rarity == "SSR" -> "LOCK_SSR". '
                'Agora decide na Regra 2 o que fazer com "R" e "SR", e fecha a Regra 3 com ELSE.'
            ),
            LANG_EN: (
                'Yara: Rule 1: IF rarity == "SSR" -> "LOCK_SSR". '
                'Now decide Rule 2 for "R" and "SR", and finish Rule 3 with ELSE.'
            ),
            LANG_JA: (
                'ヤラ：ルール1は IF rarity == "SSR" -> "LOCK_SSR"。'
                'ルール2で "R" と "SR" を処理して、ルール3を ELSE で締めなさい。'
            ),
        },
        3: {
            LANG_PT_BR: (
                'Lia: Cola estratégica! Regra 1: IF rarity == "SSR" -> "LOCK_SSR" | '
                'Regra 2: ELIF rarity in ("R", "SR") -> "KEEP" | '
                'Regra 3: ELSE -> "SELL". Agora testa!'
            ),
            LANG_EN: (
                'Lia: Almost-ready blueprint! Rule 1: IF rarity == "SSR" -> "LOCK_SSR" | '
                'Rule 2: ELIF rarity in ("R", "SR") -> "KEEP" | '
                'Rule 3: ELSE -> "SELL". Hit Test Rules!'
            ),
            LANG_JA: (
                'リア：ほぼ完成ヒント！ルール1: IF rarity == "SSR" -> "LOCK_SSR" | '
                'ルール2: ELIF rarity in ("R", "SR") -> "KEEP" | '
                'ルール3: ELSE -> "SELL"。あとはテストを押すだけ！'
            ),
        },
    },
    dataset_refs=[TABLE_ITEMS],
    reward_mentors=(MENTOR_YARA, MENTOR_LIA),
    sequence_index=SEQUENCE_INDEX_BACKPACK_FILTER,
    sequence_total=CH00_SEQUENCE_TOTAL,
    walkthrough=WALKTHROUGH_STEPS,
)


FEEDBACK_MESSAGES: dict[str, dict[str, str]] = {
    ERR_EMPTY_RULES: {
        LANG_PT_BR: "Monta pelo menos uma regra completa antes de clicar em testar — o computador não lê mentes!",
        LANG_EN: "Configure at least one valid rule before testing — computers still cannot read minds!",
        LANG_JA: "テストする前に少なくとも1つは有効なルールを設定して！コンピュータは心を読めないよ！",
    },
    ERR_INVALID_RULE: {
        LANG_PT_BR: "Ei, tem uma regra incompleta ou com bloco inválido aí. Escolhe uma condição e uma ação válidas.",
        LANG_EN: "Hold on, one of your rule slots has an invalid condition or action. Pick valid blocks first.",
        LANG_JA: "ちょっと待って、条件かアクションが未設定・無効なルールがあるよ。有効なブロックを選んでね。",
    },
    ERR_ELSE_BEFORE_IF: {
        LANG_PT_BR: (
            "Se você colocar o ELSE no topo (ou antes de outras regras), ele engole tudo antes mesmo de checar o "
            "resto. Pensa de cima pra baixo."
        ),
        LANG_EN: (
            "If you place ELSE above other rules, it swallows every item before the lower rules ever run. Think "
            "top-to-bottom."
        ),
        LANG_JA: (
            "ELSE を他のルールより上に置くと、下の条件を見る前に全部吸い込んじゃうよ。"
            "上から下に評価されるのを意識して。"
        ),
    },
    ERR_SSR_SOLD: {
        LANG_PT_BR: "VOCÊ VENDEU A ASTRAL DRAGON BLADE?! O suporte vai receber 40 mil tickets em 3 segundos!",
        LANG_EN: "DID YOU JUST SELL THE ASTRAL DRAGON BLADE?! Support is going to get 40,000 tickets in 3 seconds!",
        LANG_JA: "アストラルドラゴンブレードを売ったの！？3秒でサポートに4万件の問い合わせが来るわよ！！",
    },
    ERR_SSR_NOT_LOCKED: {
        LANG_PT_BR: 'Quase — o SSR não foi vendido, mas precisa receber "LOCK_SSR" para ficar trancado na mochila.',
        LANG_EN: 'Close — the SSR survived, but it must receive "LOCK_SSR" so players can never sell it by mistake.',
        LANG_JA: '惜しい！SSRは売られなかったけど、誤売却を防ぐために "LOCK_SSR" でロックする必要があるよ。',
    },
    ERR_UNMATCHED_ITEM: {
        LANG_PT_BR: (
            "Alguns itens ficaram sem nenhuma ação! Confere se você cobriu todas as raridades ou fechou com um ELSE no "
            "final."
        ),
        LANG_EN: (
            "Some items did not match any rule! Make sure all rarities are covered or finish with an ELSE at the "
            "bottom."
        ),
        LANG_JA: "どのルールにも当てはまらないアイテムがあるよ！全レアリティをカバーするか、最後に ELSE を入れてみて。",
    },
    ERR_WRONG_ACTION: {
        LANG_PT_BR: "Quase lá! Checa a linha marcada com ✗ FAIL na tabela à direita — algum item caiu na ação errada.",
        LANG_EN: (
            "Almost there! Check the row marked ✗ FAIL in the table on the right — at least one item got the wrong "
            "action."
        ),
        LANG_JA: "あと少し！右の表で ✗ FAIL になっている行を確認して。違うアクションになったアイテムがあるよ。",
    },
    FEEDBACK_PASS_HIGH: {
        LANG_PT_BR: (
            "Hmph... Nada mal para quem chegou sem saber o que era um algoritmo. Todas as 5 linhas passaram sem "
            "arranhar nenhum SSR."
        ),
        LANG_EN: (
            "Hmph... Not bad for someone who walked in without knowing what an algorithm was. All 5 rows passed with "
            "zero SSR casualties."
        ),
        LANG_JA: "ふぅん…アルゴリズムも知らずに来た割には悪くないじゃない。5件すべて通過、SSRも無傷ね。",
    },
    FEEDBACK_PASS_B: {
        LANG_PT_BR: (
            "Passou! Você não desistiu quando quebrou — e em Engenharia de Dados, sobreviver ao primeiro bug já te "
            "coloca na frente de muita gente."
        ),
        LANG_EN: (
            "Passed! You didn't quit when it broke — and in Data Engineering, surviving your first bug already puts "
            "you ahead of the pack."
        ),
        LANG_JA: (
            "クリア！壊れても諦めなかったわね。データエンジニアリングでは最初のバグを乗り越えることが何より大事よ。"
        ),
    },
}



CH00_FILTER_VARIANT = FilterVariant(
    definition=CH00_DEFINITION,
    items=tuple(CH00_BACKPACK_ITEMS),
    starter_rules=((COND_C, ACTION_SELL), (COND_R, ACTION_KEEP), (COND_ELSE, ACTION_SELL)),
    feedback_messages=FEEDBACK_MESSAGES,
    pretest_message=PRETEST_MESSAGE,
)
