"""Challenge 2.8 A: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.screenplay.chapter_02.ep8 import SUSPECT_ACCOUNT

CHALLENGE_ID_SUSPECT_ACCOUNT = "ch02_suspect_account"
FILE_LABEL_SUSPECT_ACCOUNT = "suspect.py"

SUSPECT_ACCOUNT_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_SUSPECT_ACCOUNT,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=SUSPECT_ACCOUNT.title,
    prompt=SUSPECT_ACCOUNT.prompt,
    hints=SUSPECT_ACCOUNT.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=SUSPECT_ACCOUNT.pretest,
    awards_affinity=False,
    clock="00:20",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=SUSPECT_ACCOUNT.walkthrough,
    briefing=SUSPECT_ACCOUNT.briefing,
)
