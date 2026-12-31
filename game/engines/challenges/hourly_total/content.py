"""Challenge 1.6 A: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_SMUG, MENTOR_YARA
from engines.screenplay.chapter_01.ep6 import HOURLY_TOTAL

CHALLENGE_ID_HOURLY_TOTAL = "ch01_hourly_total"
FILE_LABEL_HOURLY_TOTAL = "total.py"

HOURLY_TOTAL_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_HOURLY_TOTAL,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=HOURLY_TOTAL.title,
    prompt=HOURLY_TOTAL.prompt,
    hints=HOURLY_TOTAL.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_SMUG),
    pretest_message=HOURLY_TOTAL.pretest,
    awards_affinity=False,
    clock="18:25",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=HOURLY_TOTAL.walkthrough,
    briefing=HOURLY_TOTAL.briefing,
)
