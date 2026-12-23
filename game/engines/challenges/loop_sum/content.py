"""Chapter 0 content: the challenge definition and its default variant.

Every text (title, prompt, hints, walkthrough, feedback) lives in the screenplay:
`engines/screenplay/chapter_00.py`.
"""

from engines.challenges.loop_sum.rules import (
    CODE_DEF,
    CORRECT_DRAFT,
    ERROR_MENTOR_DISPATCH,
    ERROR_PRIORITY,
    SLOT_OPTIONS,
    STARTER_DRAFT,
    WRONG_VALUE_ERRORS,
)
from engines.challenges.loop_sum.variant import LoopVariant
from engines.core.contracts import MODE_LOOP_BLOCKS, ChallengeDefinition
from engines.core.mentors import MENTOR_LIA
from engines.data.datasets import CH00_BACKPACK_ITEMS, TABLE_ITEMS
from engines.screenplay.chapter_00 import LOOP_SUM

CHALLENGE_ID_LOOP_SUM = "ch00_loop_sum"
ARC_INDEX_CH00 = 0
SEQUENCE_INDEX_LOOP_SUM = 2
CH00_SEQUENCE_TOTAL = 3
CH00_MAX_FAILED_TESTS_FOR_S = 5
FILE_LABEL_LOOP_SUM = "sell_total.py"


LOOP_SUM_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_LOOP_SUM,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_LIA,
    mode=MODE_LOOP_BLOCKS,
    title=LOOP_SUM.title,
    prompt=LOOP_SUM.prompt,
    hints=LOOP_SUM.hints,
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    sequence_index=SEQUENCE_INDEX_LOOP_SUM,
    sequence_total=CH00_SEQUENCE_TOTAL,
    max_failed_tests_for_s=CH00_MAX_FAILED_TESTS_FOR_S,
    walkthrough=LOOP_SUM.walkthrough,
)


LOOP_SUM_VARIANT = LoopVariant(
    definition=LOOP_SUM_DEFINITION,
    items=tuple(CH00_BACKPACK_ITEMS),
    slot_options=SLOT_OPTIONS,
    correct_draft=CORRECT_DRAFT,
    starter_draft=STARTER_DRAFT,
    wrong_value_errors=WRONG_VALUE_ERRORS,
    error_priority=ERROR_PRIORITY,
    error_mentors=ERROR_MENTOR_DISPATCH,
    feedback_messages=LOOP_SUM.feedback,
    pretest_message=LOOP_SUM.pretest,
    file_label=FILE_LABEL_LOOP_SUM,
    code_def=CODE_DEF,
)
