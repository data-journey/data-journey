"""Challenge 1.9 A: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_01.ep9 import FIRST_ASSERT

CHALLENGE_ID_FIRST_ASSERT = "ch01_first_assert"
FILE_LABEL_FIRST_ASSERT = "test_count.py"

FIRST_ASSERT_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_FIRST_ASSERT,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=FIRST_ASSERT.title,
    prompt=FIRST_ASSERT.prompt,
    hints=FIRST_ASSERT.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=FIRST_ASSERT.pretest,
    awards_affinity=False,
    clock="16:22",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=FIRST_ASSERT.walkthrough,
    briefing=FIRST_ASSERT.briefing,
)
