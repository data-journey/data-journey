"""Challenge 1.8 A: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_TWO_LINES_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXCITED, MENTOR_LIA
from engines.screenplay.chapter_01.ep8 import FIRST_FUNCTION

CHALLENGE_ID_FIRST_FUNCTION = "ch01_first_function"
FILE_LABEL_FIRST_FUNCTION = "count.py"

FIRST_FUNCTION_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_FIRST_FUNCTION,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=FIRST_FUNCTION.title,
    prompt=FIRST_FUNCTION.prompt,
    hints=FIRST_FUNCTION.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXCITED),
    pretest_message=FIRST_FUNCTION.pretest,
    awards_affinity=False,
    clock="17:58",
    max_failed_tests_for_s=CH01_TWO_LINES_MAX_FAILED_TESTS_FOR_S,
    walkthrough=FIRST_FUNCTION.walkthrough,
    briefing=FIRST_FUNCTION.briefing,
)
