"""Challenge 1.1 A: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_GRIN, MENTOR_LIA
from engines.screenplay.chapter_01.ep1 import GREETING_LABEL

CHALLENGE_ID_GREETING_LABEL = "ch01_greeting_label"
FILE_LABEL_GREETING = "greeting.py"

GREETING_LABEL_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_GREETING_LABEL,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=GREETING_LABEL.title,
    prompt=GREETING_LABEL.prompt,
    hints=GREETING_LABEL.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_GRIN),
    pretest_message=GREETING_LABEL.pretest,
    awards_affinity=False,
    clock="08:52",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=GREETING_LABEL.walkthrough,
    briefing=GREETING_LABEL.briefing,
)
