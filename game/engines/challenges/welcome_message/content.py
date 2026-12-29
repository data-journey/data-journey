"""Challenge 1.1 B: definition. Every text lives in `engines/screenplay/chapter_01.py`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_01 import WELCOME_MESSAGE

CHALLENGE_ID_WELCOME_MESSAGE = "ch01_welcome_message"
FILE_LABEL_WELCOME = "welcome.py"

# One line with 4 wrong blocks: the chapter's limit (5) would let trying them all still pay Rank S.
MAX_FAILED_TESTS_FOR_S = 3

WELCOME_MESSAGE_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_WELCOME_MESSAGE,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=WELCOME_MESSAGE.title,
    prompt=WELCOME_MESSAGE.prompt,
    hints=WELCOME_MESSAGE.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=WELCOME_MESSAGE.pretest,
    awards_affinity=False,
    clock="09:20",
    max_failed_tests_for_s=MAX_FAILED_TESTS_FOR_S,
    walkthrough=WELCOME_MESSAGE.walkthrough,
    briefing=WELCOME_MESSAGE.briefing,
)
