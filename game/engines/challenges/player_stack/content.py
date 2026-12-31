"""Challenge 1.7 B: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXCITED, MENTOR_LIA
from engines.screenplay.chapter_01.ep7 import PLAYER_STACK

CHALLENGE_ID_PLAYER_STACK = "ch01_player_stack"
FILE_LABEL_PLAYER_STACK = "stack.py"

PLAYER_STACK_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_PLAYER_STACK,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=PLAYER_STACK.title,
    prompt=PLAYER_STACK.prompt,
    hints=PLAYER_STACK.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXCITED),
    pretest_message=PLAYER_STACK.pretest,
    awards_affinity=False,
    clock="10:05",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=PLAYER_STACK.walkthrough,
    briefing=PLAYER_STACK.briefing,
)
