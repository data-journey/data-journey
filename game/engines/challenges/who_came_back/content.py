"""Challenge 2.6 B: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_TWO_LINES_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep6 import WHO_CAME_BACK

CHALLENGE_ID_WHO_CAME_BACK = "ch02_who_came_back"
FILE_LABEL_WHO_CAME_BACK = "came_back.py"

WHO_CAME_BACK_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_WHO_CAME_BACK,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=WHO_CAME_BACK.title,
    prompt=WHO_CAME_BACK.prompt,
    hints=WHO_CAME_BACK.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=WHO_CAME_BACK.pretest,
    awards_affinity=False,
    clock="16:05",
    max_failed_tests_for_s=CH01_TWO_LINES_MAX_FAILED_TESTS_FOR_S,
    walkthrough=WHO_CAME_BACK.walkthrough,
    briefing=WHO_CAME_BACK.briefing,
)
