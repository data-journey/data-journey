"""Challenge 2.4 A: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.screenplay.chapter_02.ep4 import COUNT_COUNTRIES

CHALLENGE_ID_COUNT_COUNTRIES = "ch02_count_countries"
FILE_LABEL_COUNT_COUNTRIES = "flags.py"

COUNT_COUNTRIES_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_COUNT_COUNTRIES,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=COUNT_COUNTRIES.title,
    prompt=COUNT_COUNTRIES.prompt,
    hints=COUNT_COUNTRIES.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=COUNT_COUNTRIES.pretest,
    awards_affinity=False,
    clock="15:20",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=COUNT_COUNTRIES.walkthrough,
    briefing=COUNT_COUNTRIES.briefing,
)
