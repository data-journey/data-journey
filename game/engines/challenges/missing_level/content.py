"""Challenge 2.1 B: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.screenplay.chapter_02.ep1 import MISSING_LEVEL

CHALLENGE_ID_MISSING_LEVEL = "ch02_missing_level"
FILE_LABEL_MISSING_LEVEL = "levels.py"

MISSING_LEVEL_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_MISSING_LEVEL,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=MISSING_LEVEL.title,
    prompt=MISSING_LEVEL.prompt,
    hints=MISSING_LEVEL.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=MISSING_LEVEL.pretest,
    awards_affinity=False,
    clock="09:31",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=MISSING_LEVEL.walkthrough,
    briefing=MISSING_LEVEL.briefing,
)
