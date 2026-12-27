"""Training extra (Yara, IF/ELIF/ELSE review): "Pre-Event Cleanup".

Only in the main-menu "Desafios" mode. Same engine and screen as Chapter 0's backpack filter,
new business rule: the anniversary event needs SR as upgrade material, so only SR is kept
and R joins C in the sell pile. The starter draft still carries the old rule
(`rarity in ("R", "SR") -> KEEP`) and an `else -> KEEP`, so the first test shows R and C being kept:
two lines to fix, not one swap.
Teaches (review + twist): when the request changes, the rule must change with it.
"""

from engines.challenges.backpack_filter.content import CH00_FILTER_VARIANT
from engines.challenges.backpack_filter.engine import BackpackFilterEngine
from engines.challenges.backpack_filter.rules import (
    COND_ELSE,
    COND_R_OR_SR,
    COND_SR,
    COND_SSR,
)
from engines.challenges.backpack_filter.variant import FilterVariant
from engines.challenges.shared.chapter_00 import ARC_INDEX_CH00, CH00_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_LOGIC_BLOCKS, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA, MENTOR_YARA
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
from engines.screenplay.training import EVENT_FILTER

CHALLENGE_ID_EXTRA_EVENT_FILTER = "extra_event_filter"

EVENT_EXPECTED_BY_RARITY: dict[str, str] = {
    RARITY_SSR: ACTION_LOCK_SSR,
    RARITY_SR: ACTION_KEEP,
    RARITY_R: ACTION_SELL,
    RARITY_C: ACTION_SELL,
}


EXTRA_EVENT_FILTER_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_EXTRA_EVENT_FILTER,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_YARA,
    mode=MODE_LOGIC_BLOCKS,
    title=EVENT_FILTER.title,
    prompt=EVENT_FILTER.prompt,
    hints=EVENT_FILTER.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=EVENT_FILTER.pretest,
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    max_failed_tests_for_s=CH00_MAX_FAILED_TESTS_FOR_S,
    walkthrough=EVENT_FILTER.walkthrough,
    briefing=EVENT_FILTER.briefing,
)


FILE_LABEL_EVENT_FILTER = "event_filter.py"

EXTRA_EVENT_FILTER_VARIANT = FilterVariant(
    definition=EXTRA_EVENT_FILTER_DEFINITION,
    items=tuple(CH00_EVENT_BACKPACK_ITEMS),
    starter_rules=((COND_SSR, ACTION_LOCK_SSR), (COND_R_OR_SR, ACTION_KEEP), (COND_ELSE, ACTION_KEEP)),
    feedback_messages={**CH00_FILTER_VARIANT.feedback_messages, **EVENT_FILTER.feedback},
    expected_by_rarity=EVENT_EXPECTED_BY_RARITY,
    file_label=FILE_LABEL_EVENT_FILTER,
)

# Correct answer, shared with the tests (any SSR/SR order works; ELSE must close).
EXTRA_EVENT_FILTER_SOLUTION: tuple[tuple[str, str], ...] = (
    (COND_SSR, ACTION_LOCK_SSR),
    (COND_SR, ACTION_KEEP),
    (COND_ELSE, ACTION_SELL),
)


def build_extra_event_filter_engine() -> BackpackFilterEngine:
    return BackpackFilterEngine(variant=EXTRA_EVENT_FILTER_VARIANT)
