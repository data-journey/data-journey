"""Challenge 1.9 B: definition. Every text lives in `engines/screenplay/chapter_01/`."""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01, CH01_MAX_FAILED_TESTS_FOR_S
from engines.core.contracts import MODE_TYPED_PIECE, ChallengeDefinition
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA
from engines.screenplay.chapter_01.ep9 import WEEKLY_REPORT

CHALLENGE_ID_WEEKLY_REPORT = "ch01_weekly_report"
FILE_LABEL_WEEKLY_REPORT = "weekly.py"

WEEKLY_REPORT_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_WEEKLY_REPORT,
    arc=ARC_INDEX_CH01,
    mentor_id=MENTOR_LIA,
    mode=MODE_TYPED_PIECE,
    title=WEEKLY_REPORT.title,
    prompt=WEEKLY_REPORT.prompt,
    hints=WEEKLY_REPORT.hints,
    pretest_mentor=(MENTOR_LIA, EXPR_EXPLAINING),
    pretest_message=WEEKLY_REPORT.pretest,
    awards_affinity=False,
    clock="16:34",
    max_failed_tests_for_s=CH01_MAX_FAILED_TESTS_FOR_S,
    walkthrough=WEEKLY_REPORT.walkthrough,
    briefing=WEEKLY_REPORT.briefing,
)
