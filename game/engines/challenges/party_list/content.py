"""Challenge 1.6 B: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXCITED, MENTOR_LIA
from engines.screenplay.chapter_01.ep6 import PARTY_LIST

CHALLENGE_ID_PARTY_LIST = "ch01_party_list"
FILE_LABEL_PARTY_LIST = "party.py"

PARTY_LIST_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_PARTY_LIST,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=PARTY_LIST.title,
    prompt=PARTY_LIST.prompt,
    hints=PARTY_LIST.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXCITED),
    pretest_message=PARTY_LIST.pretest,
    awards_affinity=False,
    clock="19:10",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=PARTY_LIST.walkthrough,
    briefing=PARTY_LIST.briefing,
)
