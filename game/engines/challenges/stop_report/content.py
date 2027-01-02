"""Challenge 2.9 A: definition. Every text lives in `engines/screenplay/chapter_02/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_YARA
from engines.screenplay.chapter_02.ep9 import STOP_REPORT

CHALLENGE_ID_STOP_REPORT = "ch02_stop_report"
FILE_LABEL_STOP_REPORT = "turnaround.py"

STOP_REPORT_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_STOP_REPORT,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_YARA,
    mode=MODE_TYPED_PIECE,
    title=STOP_REPORT.title,
    prompt=STOP_REPORT.prompt,
    hints=STOP_REPORT.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_EXPLAINING),
    pretest_message=STOP_REPORT.pretest,
    awards_affinity=False,
    clock="17:05",
    max_failed_tests_for_s=CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S,
    walkthrough=STOP_REPORT.walkthrough,
    briefing=STOP_REPORT.briefing,
)
