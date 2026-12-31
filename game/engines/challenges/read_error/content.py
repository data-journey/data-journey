"""Challenge 1.2 B: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_GRIN, MENTOR_LIA
from engines.screenplay.chapter_01.ep2 import READ_ERROR

CHALLENGE_ID_READ_ERROR = "ch01_read_error"
FILE_LABEL_READ_ERROR = "resend.py"

READ_ERROR_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_READ_ERROR,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=READ_ERROR.title,
    prompt=READ_ERROR.prompt,
    hints=READ_ERROR.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_GRIN),
    pretest_message=READ_ERROR.pretest,
    awards_affinity=False,
    clock="14:40",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=READ_ERROR.walkthrough,
    briefing=READ_ERROR.briefing,
)
