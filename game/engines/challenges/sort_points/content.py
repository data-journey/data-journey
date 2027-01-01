"""Challenge 2.2 A: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep2 import SORT_POINTS

CHALLENGE_ID_SORT_POINTS = "ch02_sort_points"
FILE_LABEL_SORT_POINTS = "points.py"

SORT_POINTS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_SORT_POINTS,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=SORT_POINTS.title,
    prompt=SORT_POINTS.prompt,
    hints=SORT_POINTS.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=SORT_POINTS.pretest,
    awards_affinity=False,
    clock="15:22",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=SORT_POINTS.walkthrough,
    briefing=SORT_POINTS.briefing,
)
