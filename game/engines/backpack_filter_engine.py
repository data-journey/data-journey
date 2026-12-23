"""Chapter 0 Pure-Python Engine & UI Session Controller: Visual Backpack Filter.

- `BackpackFilterEngine(BaseChallengeEngine)` validates clickable IF/ELIF/ELSE rules.
- `BackpackFilterSession` encapsulates all interactive screen actions so 100% of
  UI logic stays flat, readable, constant-driven, and unit-tested outside Ren'Py.
"""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from engines.base import BaseChallengeEngine
from engines.contracts import (  # noqa: F401 - row constants re-exported for the challenge screen
    DEFAULT_LANGUAGE,
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
    MODE_LOGIC_BLOCKS,
    ROW_ANIM_FAIL,
    ROW_ANIM_NONE,
    ROW_ANIM_PASS,
    ROW_ANIM_SSR_TRASH,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_PENDING,
    ChallengeDefinition,
    ChallengeResult,
    normalize_language,
    resolve_localized,
)
from engines.datasets import (
    ACTION_KEEP,
    ACTION_LOCK_SSR,
    ACTION_SELL,
    CH00_BACKPACK_ITEMS,
    RARITY_C,
    RARITY_R,
    RARITY_SR,
    RARITY_SSR,
    TABLE_ITEMS,
)
from engines.progression import RANK_A, RANK_S, compute_mastery_rank
from engines.session_base import (  # noqa: F401 - tones re-exported for the challenge screen
    PANEL_TONE_ERROR,
    PANEL_TONE_HINT,
    PANEL_TONE_NEUTRAL,
    PANEL_TONE_PASS,
    PANEL_TONE_STALE,
    ChallengeSessionBase,
)

CHALLENGE_ID_CH00 = "ch00_backpack_filter"
ARC_INDEX_CH00 = 0

MENTOR_YARA = "yara"
MENTOR_LIA = "lia"

EXPR_BLUSH = "blush"
EXPR_EXPLAINING = "explaining"
EXPR_GRIN = "grin"
EXPR_HAPPY = "happy"
EXPR_PANIC = "panic"
EXPR_SHOCK = "shock"
EXPR_SMUG = "smug"

COND_SSR = 'rarity == "SSR"'
COND_SR = 'rarity == "SR"'
COND_R = 'rarity == "R"'
COND_C = 'rarity == "C"'
COND_R_OR_SR = 'rarity in ("R", "SR")'
COND_ELSE = "ELSE"

KEYWORD_IF = "IF"
KEYWORD_ELIF = "ELIF"
KEYWORD_ELSE = "ELSE"

ACTION_NONE = "NONE"
ACTION_PENDING = "—"

ERR_EMPTY_RULES = "EMPTY_RULES"
ERR_INVALID_RULE = "INVALID_RULE"
ERR_ELSE_BEFORE_IF = "ELSE_BEFORE_IF"
ERR_SSR_SOLD = "SSR_SOLD"
ERR_SSR_NOT_LOCKED = "SSR_NOT_LOCKED"
ERR_UNMATCHED_ITEM = "UNMATCHED_ITEM"
ERR_WRONG_ACTION = "WRONG_ACTION"

FEEDBACK_PASS_HIGH = "PASS_HIGH"
FEEDBACK_PASS_B = "PASS_B"

VALID_CONDITIONS: tuple[str, ...] = (
    COND_SSR,
    COND_SR,
    COND_R,
    COND_C,
    COND_R_OR_SR,
    COND_ELSE,
)

VALID_ACTIONS: tuple[str, ...] = (
    ACTION_LOCK_SSR,
    ACTION_KEEP,
    ACTION_SELL,
)

_CONDITION_PREDICATES: dict[str, Callable[[str], bool]] = {
    COND_ELSE: lambda _rarity: True,
    COND_SSR: lambda rarity: rarity == RARITY_SSR,
    COND_SR: lambda rarity: rarity == RARITY_SR,
    COND_R: lambda rarity: rarity == RARITY_R,
    COND_C: lambda rarity: rarity == RARITY_C,
    COND_R_OR_SR: lambda rarity: rarity in (RARITY_R, RARITY_SR),
}

_ERROR_MENTOR_DISPATCH: dict[str, tuple[str, str]] = {
    ERR_EMPTY_RULES: (MENTOR_LIA, EXPR_PANIC),
    ERR_INVALID_RULE: (MENTOR_LIA, EXPR_PANIC),
    ERR_ELSE_BEFORE_IF: (MENTOR_YARA, EXPR_SMUG),
    ERR_SSR_SOLD: (MENTOR_YARA, EXPR_SHOCK),
    ERR_SSR_NOT_LOCKED: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_UNMATCHED_ITEM: (MENTOR_LIA, EXPR_PANIC),
    ERR_WRONG_ACTION: (MENTOR_LIA, EXPR_PANIC),
}

_HINT_MENTOR_DISPATCH: dict[int, tuple[str, str]] = {
    1: (MENTOR_LIA, EXPR_EXPLAINING),
    2: (MENTOR_YARA, EXPR_EXPLAINING),
    3: (MENTOR_LIA, EXPR_GRIN),
}

_PRETEST_PROMPT_MESSAGE: dict[str, str] = {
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

_STRUCTURAL_BLOCKERS: tuple[str, ...] = (ERR_EMPTY_RULES, ERR_INVALID_RULE)

SEQUENCE_INDEX_BACKPACK_FILTER = 1
CH00_SEQUENCE_TOTAL = 3

# Lia's step-by-step reasoning (unlocked after hint 3 + a failed test). Step: (focus id or None, text).
WALKTHROUGH_STEPS: tuple[tuple[str | None, dict[str, str]], ...] = (
    (None, {
        LANG_PT_BR: "Lia: Passo 1 — pergunta o que NUNCA pode acontecer. Vender o SSR! Então ele é a Regra 1.",
        LANG_EN: "Lia: Step 1 — ask what must NEVER happen. Selling the SSR! So it becomes Rule 1.",
        LANG_JA: "リア：ステップ1、絶対ダメなことは？SSRを売ること！だからルール1にする。",
    }),
    (None, {
        LANG_PT_BR: "Lia: Passo 2 — o código lê de cima pra baixo e para na primeira regra que bate. Proteção no topo!",
        LANG_EN: "Lia: Step 2 — code reads top to bottom and stops at the first rule that matches. Guard goes on top!",
        LANG_JA: "リア：ステップ2、コードは上から読んで最初に合うルールで止まる。守りは一番上！",
    }),
    (None, {
        LANG_PT_BR: 'Lia: Passo 3 — R e SR têm o mesmo destino, KEEP. Cabem numa condição só: `rarity in ("R", "SR")`.',
        LANG_EN: 'Lia: Step 3 — R and SR share one fate, KEEP. One condition fits both: `rarity in ("R", "SR")`.',
        LANG_JA: 'リア：ステップ3、RとSRは同じKEEP。条件ひとつでOK：`rarity in ("R", "SR")`',
    }),
    (None, {
        LANG_PT_BR: "Lia: Passo 4 — quem não bateu em nada é o C: cai no `ELSE` e vira SELL. Monta e testa!",
        LANG_EN: "Lia: Step 4 — whatever matched nothing is C: it falls to `ELSE` and becomes SELL. Build it and test!",
        LANG_JA: "リア：ステップ4、どれにも合わないのはC。`ELSE` でSELLにする。組んでテスト！",
    }),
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


_FEEDBACK_MESSAGES: dict[str, dict[str, str]] = {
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


@dataclass(frozen=True)
class FilterVariant:
    """Content of one IF/ELIF/ELSE filter challenge (the engine logic stays the same).

    `expected_by_rarity` overrides each item's canonical `expected_action` (None keeps it),
    so a variant can change the business rule without a parallel dataset.
    """

    definition: ChallengeDefinition
    items: tuple[dict[str, Any], ...]
    starter_rules: tuple[tuple[str, str], ...]
    feedback_messages: dict[str, dict[str, str]]
    pretest_message: dict[str, str]
    expected_by_rarity: dict[str, str] | None = None

    def expected_action(self, item: dict[str, Any]) -> str:
        if self.expected_by_rarity is None:
            return item["expected_action"]
        return self.expected_by_rarity[item["rarity"]]


CH00_FILTER_VARIANT = FilterVariant(
    definition=CH00_DEFINITION,
    items=tuple(CH00_BACKPACK_ITEMS),
    starter_rules=((COND_C, ACTION_SELL), (COND_R, ACTION_KEEP), (COND_ELSE, ACTION_SELL)),
    feedback_messages=_FEEDBACK_MESSAGES,
    pretest_message=_PRETEST_PROMPT_MESSAGE,
)


class BackpackFilterEngine(BaseChallengeEngine):
    """Pure-Python validator for Chapter 0's clickable IF/ELIF/ELSE rule builder."""

    def __init__(
        self,
        items: Sequence[dict[str, Any]] | None = None,
        variant: FilterVariant = CH00_FILTER_VARIANT,
    ) -> None:
        self.variant = variant
        self._items: list[dict[str, Any]] = list(items) if items is not None else list(variant.items)

    @property
    def definition(self) -> ChallengeDefinition:
        return self.variant.definition

    @property
    def items(self) -> list[dict[str, Any]]:
        return list(self._items)

    def default_submission(self) -> list[dict[str, str]]:
        """Return the variant's flawed starter rules (Ch. 0: triggers SSR_SOLD, needs (R, SR) grouping)."""
        return [{"condition": condition, "action": action} for condition, action in self.variant.starter_rules]

    @staticmethod
    def _normalize_condition(condition: str) -> str:
        collapsed = " ".join(str(condition or "").strip().split())
        return collapsed.replace("'", '"')

    @staticmethod
    def _find_matching_action(rules: Sequence[dict[str, str]], rarity: str) -> str | None:
        """Evaluate rules top-to-bottom and return the first matching action."""
        for rule in rules:
            predicate = _CONDITION_PREDICATES.get(rule["condition"])
            if predicate and predicate(rarity):
                return rule["action"]
        return None

    @staticmethod
    def _classify_item_mismatch(rarity: str, actual_action: str | None, expected_action: str) -> str | None:
        """Map a single item's mismatch to a semantic diagnostic error code."""
        if actual_action is None:
            return ERR_UNMATCHED_ITEM
        if actual_action == expected_action:
            return None
        if rarity == RARITY_SSR and actual_action == ACTION_SELL:
            return ERR_SSR_SOLD
        if rarity == RARITY_SSR:
            return ERR_SSR_NOT_LOCKED
        return ERR_WRONG_ACTION

    def _validate_rule_list(self, rules: Sequence[dict[str, Any]]) -> tuple[str | None, list[dict[str, str]]]:
        """Validate rule structure and detect an ELSE placed before lower rules."""
        if not rules:
            return ERR_EMPTY_RULES, []

        normalized_rules: list[dict[str, str]] = []
        for raw_rule in rules:
            if not isinstance(raw_rule, dict):
                return ERR_INVALID_RULE, []
            condition = self._normalize_condition(raw_rule.get("condition", ""))
            action = str(raw_rule.get("action", "")).strip()
            if condition not in VALID_CONDITIONS or action not in VALID_ACTIONS:
                return ERR_INVALID_RULE, []
            normalized_rules.append({"condition": condition, "action": action})

        last_index = len(normalized_rules) - 1
        for rule_index, rule in enumerate(normalized_rules):
            if rule["condition"] == COND_ELSE and rule_index < last_index:
                return ERR_ELSE_BEFORE_IF, normalized_rules

        return None, normalized_rules

    def _build_failure_result(
        self, error_code: str, rows_preview: list[dict[str, Any]], language: str
    ) -> ChallengeResult:
        mentor_id, mentor_expression = _ERROR_MENTOR_DISPATCH[error_code]
        return ChallengeResult(
            passed=False,
            rows_preview=rows_preview,
            error_code=error_code,
            mentor_id=mentor_id,
            mentor_expression=mentor_expression,
            feedback_message=resolve_localized(self.variant.feedback_messages[error_code], language),
            mastery_rank=None,
        )

    def evaluate(
        self,
        submission: Sequence[dict[str, Any]],
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = 0,
    ) -> ChallengeResult:
        """Evaluate clickable rules against Starlight Chronicles items."""
        active_language = normalize_language(language)
        structural_error, normalized_rules = self._validate_rule_list(submission)
        can_run_rules = structural_error not in _STRUCTURAL_BLOCKERS

        rows_preview: list[dict[str, Any]] = []
        detected_errors = set()

        for item in self._items:
            actual_action = self._find_matching_action(normalized_rules, item["rarity"]) if can_run_rules else None
            expected_action = self.variant.expected_action(item)
            row_passed = (actual_action == expected_action) and structural_error is None

            mismatch_code = self._classify_item_mismatch(item["rarity"], actual_action, expected_action)
            if mismatch_code is not None:
                detected_errors.add(mismatch_code)

            rows_preview.append(
                {
                    "item_id": item["item_id"],
                    "item_name": item["item_name"],
                    "rarity": item["rarity"],
                    "expected_action": expected_action,
                    "actual_action": actual_action or ACTION_NONE,
                    "status": STATUS_PASS if row_passed else STATUS_FAIL,
                }
            )

        if structural_error is not None:
            return self._build_failure_result(structural_error, rows_preview, active_language)

        error_priority = (
            ERR_SSR_SOLD,
            ERR_SSR_NOT_LOCKED,
            ERR_UNMATCHED_ITEM,
            ERR_WRONG_ACTION,
        )
        for error_code in error_priority:
            if error_code in detected_errors:
                return self._build_failure_result(error_code, rows_preview, active_language)

        mastery_rank = compute_mastery_rank(max_hint_tier)
        is_high_rank = mastery_rank in (RANK_S, RANK_A)
        feedback_key = FEEDBACK_PASS_HIGH if is_high_rank else FEEDBACK_PASS_B
        expression = EXPR_BLUSH if is_high_rank else EXPR_HAPPY

        return ChallengeResult(
            passed=True,
            rows_preview=rows_preview,
            error_code=None,
            mentor_id=MENTOR_YARA,
            mentor_expression=expression,
            feedback_message=resolve_localized(self.variant.feedback_messages[feedback_key], active_language),
            mastery_rank=mastery_rank,
        )


class BackpackFilterSession(ChallengeSessionBase):
    """Testable UI ViewModel/Controller for the Chapter 0 `laptop_challenge` screen."""

    def __init__(
        self,
        engine: BackpackFilterEngine | None = None,
        is_replay: bool = False,
    ) -> None:
        super().__init__(engine or _DEFAULT_ENGINE, is_replay=is_replay)
        self.rules: list[dict[str, str]] = [dict(rule) for rule in self.engine.default_submission()]

    def current_submission(self) -> list[dict[str, str]]:
        return self.rules

    def _restore_starter_draft(self) -> None:
        self.rules = [dict(rule) for rule in self.engine.default_submission()]

    def hint_mentor(self, tier: int) -> tuple[str, str]:
        return _HINT_MENTOR_DISPATCH[tier]

    def pretest_panel(self) -> tuple[str, str, dict[str, str]]:
        return MENTOR_LIA, EXPR_EXPLAINING, self.engine.variant.pretest_message

    def _is_valid_index(self, index: int) -> bool:
        return 0 <= index < len(self.rules)

    def rule_keyword(self, index: int) -> str:
        """Return display keyword (`IF`, `ELIF`, or `ELSE`) for a rule slot."""
        if not self._is_valid_index(index):
            return KEYWORD_IF
        if self.rules[index]["condition"] == COND_ELSE:
            return KEYWORD_ELSE
        return KEYWORD_IF if index == 0 else KEYWORD_ELIF

    def cycle_condition(self, index: int, step: int = 1) -> None:
        """Advance a rule slot to the next/previous allowed condition."""
        if not self._is_valid_index(index):
            return
        current = self.rules[index]["condition"]
        position = VALID_CONDITIONS.index(current) if current in VALID_CONDITIONS else 0
        next_position = (position + step) % len(VALID_CONDITIONS)
        self.rules[index]["condition"] = VALID_CONDITIONS[next_position]
        self._mark_dirty()

    def cycle_action(self, index: int, step: int = 1) -> None:
        """Advance a rule slot to the next/previous allowed action."""
        if not self._is_valid_index(index):
            return
        current = self.rules[index]["action"]
        position = VALID_ACTIONS.index(current) if current in VALID_ACTIONS else 0
        next_position = (position + step) % len(VALID_ACTIONS)
        self.rules[index]["action"] = VALID_ACTIONS[next_position]
        self._mark_dirty()

    def move_up(self, index: int) -> bool:
        """Swap rule slot with the one above it; returns False if out of bounds."""
        if not (1 <= index < len(self.rules)):
            return False
        self.rules[index - 1], self.rules[index] = self.rules[index], self.rules[index - 1]
        self._mark_dirty()
        return True

    def move_down(self, index: int) -> bool:
        """Swap rule slot with the one below it; returns False if out of bounds."""
        if not (0 <= index < len(self.rules) - 1):
            return False
        self.rules[index + 1], self.rules[index] = self.rules[index], self.rules[index + 1]
        self._mark_dirty()
        return True

    def reset_rules(self) -> None:
        """Reset rule slots to the starter draft while preserving `max_hint_tier`."""
        self.reset_draft()

    @property
    def has_structural_order_error(self) -> bool:
        """True when the latest evaluated run failed because ELSE appears above lower rules."""
        return bool(
            not self._dirty and self.last_result is not None and self.last_result.error_code == ERR_ELSE_BEFORE_IF
        )

    def is_misplaced_else_slot(self, index: int) -> bool:
        """True when a rule slot is an ELSE placed before the final rule on a failed order test."""
        if not self.has_structural_order_error or not self._is_valid_index(index):
            return False
        return self.rules[index]["condition"] == COND_ELSE and index < len(self.rules) - 1

    def _shake_error_codes(self) -> tuple[str, ...]:
        return (ERR_SSR_SOLD,)

    def row_feedback_anim(self, row: dict[str, Any]) -> str:
        """Return the ATL feedback tag for a preview row after running tests (G1); sold SSR gets the trash anim."""
        base_anim = super().row_feedback_anim(row)
        is_sold_ssr = row.get("rarity") == RARITY_SSR and row.get("actual_action") == ACTION_SELL
        if base_anim == ROW_ANIM_FAIL and is_sold_ssr:
            return ROW_ANIM_SSR_TRASH
        return base_anim

    def preview_rows(self) -> list[dict[str, Any]]:
        """Return latest evaluated rows or neutral pending preview before first test."""
        if self.last_result is not None:
            return self.last_result.rows_preview
        return [
            {
                "item_id": item["item_id"],
                "item_name": item["item_name"],
                "rarity": item["rarity"],
                "expected_action": self.engine.variant.expected_action(item),
                "actual_action": ACTION_PENDING,
                "status": STATUS_PENDING,
            }
            for item in self.engine.items
        ]



_DEFAULT_ENGINE = BackpackFilterEngine()


def get_ch00_definition() -> ChallengeDefinition:
    return _DEFAULT_ENGINE.definition


def get_ch00_hint(tier: int, language: str | None = DEFAULT_LANGUAGE) -> str:
    return _DEFAULT_ENGINE.get_hint(tier, language)


def default_ch00_rules() -> list[dict[str, str]]:
    return _DEFAULT_ENGINE.default_submission()


def evaluate_backpack_rules(
    rules: Sequence[dict[str, Any]],
    language: str | None = DEFAULT_LANGUAGE,
    max_hint_tier: int = 0,
    items: Sequence[dict[str, Any]] | None = None,
) -> ChallengeResult:
    engine = BackpackFilterEngine(items=items) if items is not None else _DEFAULT_ENGINE
    return engine.evaluate(rules, language=language, max_hint_tier=max_hint_tier)
