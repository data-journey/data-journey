"""Challenge 1.3 B: definition. Every text lives in `engines/screenplay/chapter_01.py`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_01 import GOAL_CHECK

CHALLENGE_ID_GOAL_CHECK = "ch01_goal_check"
FILE_LABEL_GOAL_CHECK = "goal.py"

# One line with 4 wrong blocks: the chapter's limit (5) would let trying them all still pay Rank S.
MAX_FAILED_TESTS_FOR_S = 3

GOAL_CHECK_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_GOAL_CHECK,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=GOAL_CHECK.title,
    prompt=GOAL_CHECK.prompt,
    hints=GOAL_CHECK.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=GOAL_CHECK.pretest,
    awards_affinity=False,
    clock="10:40",
    max_failed_tests_for_s=MAX_FAILED_TESTS_FOR_S,
    walkthrough=GOAL_CHECK.walkthrough,
    briefing=GOAL_CHECK.briefing,
)
