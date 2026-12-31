"""`PodiumEngine`: runs the player's line on three rankings of different sizes."""

from engines.challenges.podium.content import PODIUM_DEFINITION
from engines.challenges.podium.rules import BLOCK_CODE, CASES, ERROR_MENTOR_DISPATCH, PRINT_LINE, SLOTS, diagnose
from engines.core.fixed_cases import FixedCasesEngine
from engines.core.mentors import PASS_MENTORS_LIA
from engines.core.typed_engine import OutputRow
from engines.screenplay.chapter_01.ep5 import PODIUM
from engines.screenplay.ui_labels import PODIUM_EXPECTED


class PodiumEngine(FixedCasesEngine):
    """Challenge 1.5 B: from zero, stopping before the fourth player."""

    definition = PODIUM_DEFINITION
    feedback_messages = PODIUM.feedback
    error_mentors = ERROR_MENTOR_DISPATCH
    pass_mentors = PASS_MENTORS_LIA
    slots = SLOTS
    cases = CASES
    given_lines = CASES[0].given_lines
    closing_lines = (PRINT_LINE,)
    block_codes = BLOCK_CODE
    expected_text = PODIUM_EXPECTED

    def find_error(self, rows: list[OutputRow], pieces: tuple[str, ...]) -> str | None:
        return diagnose(rows, pieces[0])
