"""Chapter 0 content: the challenge definition and its lines.

Every text (title, prompt, hints, walkthrough, feedback) lives in the screenplay:
`engines/screenplay/chapter_00.py`.
"""

from engines.challenges.shared.chapter_00 import ARC_INDEX_CH00, CH00_MAX_FAILED_TESTS_FOR_S, CH00_SEQUENCE_TOTAL
from engines.core.contracts import (
    MODE_CODE_FIX,
    ChallengeDefinition,
)
from engines.core.mentors import EXPR_SMUG, MENTOR_YARA
from engines.data.datasets import TABLE_ITEMS
from engines.screenplay.chapter_00 import FIX_FUNCTIONS

CHALLENGE_ID_FIX_FUNCTIONS = "ch00_fix_functions"
SEQUENCE_INDEX_FIX_FUNCTIONS = 3
FILE_LABEL_FIX_FUNCTIONS = "report.py"
FIX_FUNCTIONS_FEEDBACK = FIX_FUNCTIONS.feedback


FIX_FUNCTIONS_DEFINITION = ChallengeDefinition(
    challenge_id=CHALLENGE_ID_FIX_FUNCTIONS,
    arc=ARC_INDEX_CH00,
    mentor_id=MENTOR_YARA,
    mode=MODE_CODE_FIX,
    title=FIX_FUNCTIONS.title,
    prompt=FIX_FUNCTIONS.prompt,
    hints=FIX_FUNCTIONS.hints,
    pretest_mentor=(MENTOR_YARA, EXPR_SMUG),
    pretest_message=FIX_FUNCTIONS.pretest,
    dataset_refs=[TABLE_ITEMS],
    awards_affinity=False,
    sequence_index=SEQUENCE_INDEX_FIX_FUNCTIONS,
    sequence_total=CH00_SEQUENCE_TOTAL,
    max_failed_tests_for_s=CH00_MAX_FAILED_TESTS_FOR_S,
    walkthrough=FIX_FUNCTIONS.walkthrough,
    briefing=FIX_FUNCTIONS.briefing,
)
