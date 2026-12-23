"""Training extra (Lia, `for`-loop accumulator review): "What's the SR Stock Worth?".

Only in the main-menu "Desafios" mode. Same engine and screen as Chapter 0's loop challenge:
sum `sell_gold` of the SR items only (the event material) over the event backpack (2 SR).
The starter keeps challenge 2's habits (`== "C"`) plus a `return` inside the loop, so the
first test stops after one item. Teaches (review + twist): the same loop answers a new
question once the filter changes.
"""

from engines.challenges.loop_sum.content import ARC_INDEX_CH00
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
    ERR_SUMS_NON_SR_ITEMS,
    ERR_SUMS_SOLD_ITEMS,
    POSITION_AFTER_LOOP,
    POSITION_BEFORE_LOOP,
    POSITION_INSIDE_LOOP,
)
from engines.core.contracts import MODE_LOOP_BLOCKS, ChallengeDefinition
from engines.core.mentors import (
    EXPR_EXCITED,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_PANIC,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.datasets import CH00_EVENT_BACKPACK_ITEMS, TABLE_ITEMS
from engines.screenplay.training import SR_STOCK

CHALLENGE_ID_EXTRA_SR_STOCK = "extra_sr_stock"
EXTRA_MAX_FAILED_TESTS_FOR_S = 5
FILE_LABEL_SR_STOCK = "sr_stock.py"
CODE_DEF_SR_STOCK = "def sr_stock_value(items):"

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


EXTRA_SR_STOCK_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_EXTRA_SR_STOCK,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_LIA,
    mode=MODE_LOOP_BLOCKS,
    title=SR_STOCK.title,
    prompt=SR_STOCK.prompt,
    hints=SR_STOCK.hints,
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    max_failed_tests_for_s=EXTRA_MAX_FAILED_TESTS_FOR_S,
    walkthrough=SR_STOCK.walkthrough,
)


EXTRA_SR_STOCK_VARIANT = LoopVariant(
    definition=EXTRA_SR_STOCK_DEFINITION,
    items=tuple(CH00_EVENT_BACKPACK_ITEMS),
    slot_options=SR_STOCK_SLOT_OPTIONS,
    correct_draft=SR_STOCK_CORRECT_DRAFT,
    starter_draft=SR_STOCK_STARTER_DRAFT,
    wrong_value_errors=SR_STOCK_WRONG_VALUE_ERRORS,
    error_priority=SR_STOCK_ERROR_PRIORITY,
    error_mentors=SR_STOCK_ERROR_MENTORS,
    feedback_messages=SR_STOCK.feedback,
    pretest_message=SR_STOCK.pretest,
    file_label=FILE_LABEL_SR_STOCK,
    code_def=CODE_DEF_SR_STOCK,
    pass_mentor_high=(MENTOR_LIA, EXPR_EXCITED),
    pass_mentor_b=(MENTOR_LIA, EXPR_GRIN),
)


def build_extra_sr_stock_engine() -> LoopSumEngine:
    return LoopSumEngine(variant=EXTRA_SR_STOCK_VARIANT)
