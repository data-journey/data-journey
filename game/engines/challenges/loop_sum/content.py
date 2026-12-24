"""Chapter 0 content: the challenge definition and its default variant.

Every text (title, prompt, hints, walkthrough, feedback) lives in the screenplay:
`engines/screenplay/chapter_00.py`.
"""

from engines.challenges.loop_sum.rules import (
    CORRECT_DRAFT,
    ERROR_MENTOR_DISPATCH,
    FUNCTION_SIGNATURE,
    SLOT_OPTIONS,
    STARTER_DRAFT,
    WRONG_VALUE_ERRORS,
)
from engines.challenges.loop_sum.variant import LoopVariant
from engines.challenges.shared.chapter_00 import ARC_INDEX_CH00, CH00_MAX_FAILED_TESTS_FOR_S, CH00_SEQUENCE_TOTAL
from engines.core.contracts import MODE_LOOP_BLOCKS, ChallengeDefinition
from engines.core.mentors import EXPR_GRIN, MENTOR_LIA
from engines.data.datasets import CH00_BACKPACK_ITEMS, TABLE_ITEMS
from engines.screenplay.chapter_00 import LOOP_SUM

CHALLENGE_ID_LOOP_SUM = "ch00_loop_sum"
SEQUENCE_INDEX_LOOP_SUM = 2
FILE_LABEL_LOOP_SUM = "sell_total.py"


LOOP_SUM_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_LOOP_SUM,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_LIA,
    mode=MODE_LOOP_BLOCKS,
    title=LOOP_SUM.title,
    prompt=LOOP_SUM.prompt,
    hints=LOOP_SUM.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_GRIN),
    pretest_message=LOOP_SUM.pretest,
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    sequence_index=SEQUENCE_INDEX_LOOP_SUM,
    sequence_total=CH00_SEQUENCE_TOTAL,
    max_failed_tests_for_s=CH00_MAX_FAILED_TESTS_FOR_S,
    walkthrough=LOOP_SUM.walkthrough,
    briefing=LOOP_SUM.briefing,
)


LOOP_SUM_VARIANT = LoopVariant(
    definition=LOOP_SUM_DEFINITION,
    items=tuple(CH00_BACKPACK_ITEMS),
    slot_options=SLOT_OPTIONS,
    correct_draft=CORRECT_DRAFT,
    starter_draft=STARTER_DRAFT,
    wrong_value_errors=WRONG_VALUE_ERRORS,
    error_mentors=ERROR_MENTOR_DISPATCH,
    feedback_messages=LOOP_SUM.feedback,
    file_label=FILE_LABEL_LOOP_SUM,
    function_signature=FUNCTION_SIGNATURE,
)
