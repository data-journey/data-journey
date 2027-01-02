"""Challenge 2.1 A: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_TWO_LINES_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep1 import SKIP_BLANK

CHALLENGE_ID_SKIP_BLANK = "ch02_skip_blank"
FILE_LABEL_SKIP_BLANK = "report.py"

# Chapters 1 and 2 are the same technical arc: Python.
SKIP_BLANK_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_SKIP_BLANK,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=SKIP_BLANK.title,
    prompt=SKIP_BLANK.prompt,
    hints=SKIP_BLANK.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=SKIP_BLANK.pretest,
    awards_affinity=False,
    clock="09:14",
    max_failed_tests_for_s=CH01_TWO_LINES_MAX_FAILED_TESTS_FOR_S,
    walkthrough=SKIP_BLANK.walkthrough,
    briefing=SKIP_BLANK.briefing,
)
