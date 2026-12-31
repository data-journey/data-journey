"""Challenge 1.2 A: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_GRIN, MENTOR_LIA
from engines.screenplay.chapter_01.ep2 import CLEAN_NAME

CHALLENGE_ID_CLEAN_NAME = "ch01_clean_name"
FILE_LABEL_CLEAN_NAME = "welcome.py"

CLEAN_NAME_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_CLEAN_NAME,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=CLEAN_NAME.title,
    prompt=CLEAN_NAME.prompt,
    hints=CLEAN_NAME.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_GRIN),
    pretest_message=CLEAN_NAME.pretest,
    awards_affinity=False,
    clock="14:11",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=CLEAN_NAME.walkthrough,
    briefing=CLEAN_NAME.briefing,
)
