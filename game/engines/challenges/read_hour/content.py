"""Challenge 2.5 B: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep5 import READ_HOUR

CHALLENGE_ID_READ_HOUR = "ch02_read_hour"
FILE_LABEL_READ_HOUR = "created_at.py"

READ_HOUR_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_READ_HOUR,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=READ_HOUR.title,
    prompt=READ_HOUR.prompt,
    hints=READ_HOUR.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=READ_HOUR.pretest,
    awards_affinity=False,
    clock="10:20",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=READ_HOUR.walkthrough,
    briefing=READ_HOUR.briefing,
)
