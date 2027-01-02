"""Challenge 2.8 B: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.screenplay.chapter_02.ep8 import CALL_MOTHER

CHALLENGE_ID_CALL_MOTHER = "ch02_call_mother"
FILE_LABEL_CALL_MOTHER = "suspect.py"

CALL_MOTHER_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_CALL_MOTHER,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=CALL_MOTHER.title,
    prompt=CALL_MOTHER.prompt,
    hints=CALL_MOTHER.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=CALL_MOTHER.pretest,
    awards_affinity=False,
    clock="02:10",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=CALL_MOTHER.walkthrough,
    briefing=CALL_MOTHER.briefing,
)
