"""Chapter 0 content: the challenge definition and its default variant.

Every text (title, prompt, hints, walkthrough, feedback) lives in the screenplay:
`engines/screenplay/chapter_00.py`.
"""

from engines.challenges.backpack_filter.rules import (
    COND_C,
    COND_ELSE,
    COND_R,
)
from engines.challenges.backpack_filter.variant import FilterVariant
from engines.challenges.shared.chapter_00 import ARC_INDEX_CH00, CH00_SEQUENCE_TOTAL
from engines.core.contracts import MODE_LOGIC_BLOCKS, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA, MENTOR_YARA
from engines.data.datasets import ACTION_KEEP, ACTION_SELL, CH00_BACKPACK_ITEMS, TABLE_ITEMS
from engines.screenplay.chapter_00 import BACKPACK_FILTER

CHALLENGE_ID_CH00 = "ch00_backpack_filter"
SEQUENCE_INDEX_BACKPACK_FILTER = 1


CH00_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_CH00,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_YARA,
    mode=MODE_LOGIC_BLOCKS,
    title=BACKPACK_FILTER.title,
    prompt=BACKPACK_FILTER.prompt,
    hints=BACKPACK_FILTER.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=BACKPACK_FILTER.pretest,
    dataset_refs=[TABLE_ITEMS],
    reward_mentors=(MENTOR_YARA, MENTOR_LIA),
    sequence_index=SEQUENCE_INDEX_BACKPACK_FILTER,
    sequence_total=CH00_SEQUENCE_TOTAL,
    walkthrough=BACKPACK_FILTER.walkthrough,
    briefing=BACKPACK_FILTER.briefing,
)


CH00_FILTER_VARIANT = FilterVariant(
    definition=CH00_DEFINITION,
    items=tuple(CH00_BACKPACK_ITEMS),
    # The ELSE sits in the middle on purpose: the first fix is about order, the lesson of the Manga Guide.
    starter_rules=((COND_C, ACTION_SELL), (COND_ELSE, ACTION_SELL), (COND_R, ACTION_KEEP)),
    feedback_messages=BACKPACK_FILTER.feedback,
)
