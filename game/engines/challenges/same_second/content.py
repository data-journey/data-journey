"""Challenge 2.9 B: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep9 import SAME_SECOND

CHALLENGE_ID_SAME_SECOND = "ch02_same_second"
FILE_LABEL_SAME_SECOND = "night.py"

SAME_SECOND_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_SAME_SECOND,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=SAME_SECOND.title,
    prompt=SAME_SECOND.prompt,
    hints=SAME_SECOND.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=SAME_SECOND.pretest,
    awards_affinity=False,
    clock="17:20",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=SAME_SECOND.walkthrough,
    briefing=SAME_SECOND.briefing,
)
