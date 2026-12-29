"""Challenge 1.5 B: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXCITED, MENTOR_LIA
from engines.screenplay.chapter_01.ep5 import PODIUM

CHALLENGE_ID_PODIUM = "ch01_podium"
FILE_LABEL_PODIUM = "podium.py"

PODIUM_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_PODIUM,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=PODIUM.title,
    prompt=PODIUM.prompt,
    hints=PODIUM.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXCITED),
    pretest_message=PODIUM.pretest,
    awards_affinity=False,
    clock="13:46",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=PODIUM.walkthrough,
    briefing=PODIUM.briefing,
)
