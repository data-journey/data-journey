"""Challenge 2.7 A: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_TWO_LINES_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.screenplay.chapter_02.ep7 import PLAYER_MOULD

CHALLENGE_ID_PLAYER_MOULD = "ch02_player_mould"
FILE_LABEL_PLAYER_MOULD = "player.py"

PLAYER_MOULD_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_PLAYER_MOULD,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=PLAYER_MOULD.title,
    prompt=PLAYER_MOULD.prompt,
    hints=PLAYER_MOULD.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=PLAYER_MOULD.pretest,
    awards_affinity=False,
    clock="10:40",
    max_failed_tests_for_s=CH01_TWO_LINES_MAX_FAILED_TESTS_FOR_S,
    walkthrough=PLAYER_MOULD.walkthrough,
    briefing=PLAYER_MOULD.briefing,
)
