"""Challenge 2.2 B: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.screenplay.chapter_02.ep2 import SORT_CARDS

CHALLENGE_ID_SORT_CARDS = "ch02_sort_cards"
FILE_LABEL_SORT_CARDS = "ranking.py"

SORT_CARDS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_SORT_CARDS,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=SORT_CARDS.title,
    prompt=SORT_CARDS.prompt,
    hints=SORT_CARDS.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=SORT_CARDS.pretest,
    awards_affinity=False,
    clock="16:31",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=SORT_CARDS.walkthrough,
    briefing=SORT_CARDS.briefing,
)
