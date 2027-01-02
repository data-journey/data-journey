"""Challenge 2.7 B: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep7 import PLAYER_ANSWERS

CHALLENGE_ID_PLAYER_ANSWERS = "ch02_player_answers"
FILE_LABEL_PLAYER_ANSWERS = "player.py"

PLAYER_ANSWERS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_PLAYER_ANSWERS,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=PLAYER_ANSWERS.title,
    prompt=PLAYER_ANSWERS.prompt,
    hints=PLAYER_ANSWERS.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=PLAYER_ANSWERS.pretest,
    awards_affinity=False,
    clock="11:30",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=PLAYER_ANSWERS.walkthrough,
    briefing=PLAYER_ANSWERS.briefing,
)
