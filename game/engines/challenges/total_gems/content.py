"""Challenge 1.3 A: definition. Every text lives in `engines/screenplay/chapter_01.py`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_PANIC, MENTOR_LIA
from engines.screenplay.chapter_01 import TOTAL_GEMS

CHALLENGE_ID_TOTAL_GEMS = "ch01_total_gems"
FILE_LABEL_TOTAL_GEMS = "total.py"

# One line with 4 wrong blocks: the chapter's limit (5) would let trying them all still pay Rank S.
MAX_FAILED_TESTS_FOR_S = 3

TOTAL_GEMS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_TOTAL_GEMS,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=TOTAL_GEMS.title,
    prompt=TOTAL_GEMS.prompt,
    hints=TOTAL_GEMS.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_PANIC),
    pretest_message=TOTAL_GEMS.pretest,
    awards_affinity=False,
    clock="10:12",
    max_failed_tests_for_s=MAX_FAILED_TESTS_FOR_S,
    walkthrough=TOTAL_GEMS.walkthrough,
    briefing=TOTAL_GEMS.briefing,
)
