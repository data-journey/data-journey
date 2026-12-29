"""Challenge 1.4 B: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXCITED, MENTOR_LIA
from engines.screenplay.chapter_01.ep4 import ACTIVE_PLAYER

CHALLENGE_ID_ACTIVE_PLAYER = "ch01_active_player"
FILE_LABEL_ACTIVE_PLAYER = "active.py"

ACTIVE_PLAYER_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_ACTIVE_PLAYER,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=ACTIVE_PLAYER.title,
    prompt=ACTIVE_PLAYER.prompt,
    hints=ACTIVE_PLAYER.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXCITED),
    pretest_message=ACTIVE_PLAYER.pretest,
    awards_affinity=False,
    clock="16:20",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=ACTIVE_PLAYER.walkthrough,
    briefing=ACTIVE_PLAYER.briefing,
)
