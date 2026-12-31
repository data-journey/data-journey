"""Challenge 1.7 A: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXCITED, MENTOR_LIA
from engines.screenplay.chapter_01.ep7 import PLAYER_CARD

CHALLENGE_ID_PLAYER_CARD = "ch01_player_card"
FILE_LABEL_PLAYER_CARD = "card.py"

PLAYER_CARD_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_PLAYER_CARD,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=PLAYER_CARD.title,
    prompt=PLAYER_CARD.prompt,
    hints=PLAYER_CARD.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXCITED),
    pretest_message=PLAYER_CARD.pretest,
    awards_affinity=False,
    clock="09:41",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=PLAYER_CARD.walkthrough,
    briefing=PLAYER_CARD.briefing,
)
