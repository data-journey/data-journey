"""Challenge 2.3 A: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.screenplay.chapter_02.ep3 import COLLECT_IDS

CHALLENGE_ID_COLLECT_IDS = "ch02_collect_ids"
FILE_LABEL_COLLECT_IDS = "request.py"

COLLECT_IDS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_COLLECT_IDS,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=COLLECT_IDS.title,
    prompt=COLLECT_IDS.prompt,
    hints=COLLECT_IDS.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=COLLECT_IDS.pretest,
    awards_affinity=False,
    clock="09:48",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=COLLECT_IDS.walkthrough,
    briefing=COLLECT_IDS.briefing,
)
