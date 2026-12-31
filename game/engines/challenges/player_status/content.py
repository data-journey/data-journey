"""Challenge 1.4 A: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_01.ep4 import PLAYER_STATUS

CHALLENGE_ID_PLAYER_STATUS = "ch01_player_status"
FILE_LABEL_PLAYER_STATUS = "status.py"

PLAYER_STATUS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_PLAYER_STATUS,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=PLAYER_STATUS.title,
    prompt=PLAYER_STATUS.prompt,
    hints=PLAYER_STATUS.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=PLAYER_STATUS.pretest,
    awards_affinity=False,
    clock="15:40",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=PLAYER_STATUS.walkthrough,
    briefing=PLAYER_STATUS.briefing,
)
