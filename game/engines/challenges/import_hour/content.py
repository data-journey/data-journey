"""Challenge 2.5 A: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep5 import IMPORT_HOUR

CHALLENGE_ID_IMPORT_HOUR = "ch02_import_hour"
FILE_LABEL_IMPORT_HOUR = "night_report.py"

IMPORT_HOUR_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_IMPORT_HOUR,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=IMPORT_HOUR.title,
    prompt=IMPORT_HOUR.prompt,
    hints=IMPORT_HOUR.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=IMPORT_HOUR.pretest,
    awards_affinity=False,
    clock="09:35",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=IMPORT_HOUR.walkthrough,
    briefing=IMPORT_HOUR.briefing,
)
