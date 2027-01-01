"""Challenge 2.4 B: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep4 import MATCH_IDS

CHALLENGE_ID_MATCH_IDS = "ch02_match_ids"
FILE_LABEL_MATCH_IDS = "who_played.py"

MATCH_IDS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_MATCH_IDS,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=MATCH_IDS.title,
    prompt=MATCH_IDS.prompt,
    hints=MATCH_IDS.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=MATCH_IDS.pretest,
    awards_affinity=False,
    clock="16:05",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=MATCH_IDS.walkthrough,
    briefing=MATCH_IDS.briefing,
)
