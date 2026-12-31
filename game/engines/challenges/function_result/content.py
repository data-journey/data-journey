"""Challenge 1.8 B: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_01.ep8 import FUNCTION_RESULT

CHALLENGE_ID_FUNCTION_RESULT = "ch01_function_result"
FILE_LABEL_FUNCTION_RESULT = "report.py"

FUNCTION_RESULT_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_FUNCTION_RESULT,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=FUNCTION_RESULT.title,
    prompt=FUNCTION_RESULT.prompt,
    hints=FUNCTION_RESULT.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=FUNCTION_RESULT.pretest,
    awards_affinity=False,
    clock="18:21",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=FUNCTION_RESULT.walkthrough,
    briefing=FUNCTION_RESULT.briefing,
)
