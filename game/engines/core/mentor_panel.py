"""`MentorPanel`: what the mentor card shows (who, which face, which line, tone, shake, blocker).

Composed inside `ChallengeSessionBase` (like `Walkthrough`): it stores nothing of its own
and reads the Session's state, so the card's rules live in one small class.
"""

from typing import TYPE_CHECKING

from engines.core.contracts import DEFAULT_LANGUAGE, LocalizedText, resolve_localized
from engines.core.run_state import RunState
from engines.core.walkthrough import WALKTHROUGH_MENTOR
from engines.screenplay.ui_labels import (
    BLOCKER_FAILING,
    BLOCKER_NOT_TESTED,
    BLOCKER_OTHER_WAY,
    BLOCKER_UNTESTED_EDITS,
)

if TYPE_CHECKING:
    from engines.core.contracts import ChallengeResult
    from engines.core.session_base import ChallengeSessionBase

PANEL_TONE_NEUTRAL = "neutral"
PANEL_TONE_HINT = "hint"
PANEL_TONE_STALE = "stale"
PANEL_TONE_ERROR = "error"
PANEL_TONE_PASS = "pass"

PANEL_TONE_BY_RUN_STATE: dict[RunState, str] = {
    RunState.UNTESTED: PANEL_TONE_NEUTRAL,
    RunState.STALE: PANEL_TONE_STALE,
    RunState.FAILED: PANEL_TONE_ERROR,
    RunState.PASSED: PANEL_TONE_PASS,
}
BLOCKER_BY_RUN_STATE: dict[RunState, LocalizedText] = {
    RunState.UNTESTED: BLOCKER_NOT_TESTED,
    RunState.STALE: BLOCKER_UNTESTED_EDITS,
    RunState.FAILED: BLOCKER_FAILING,
}


class MentorPanel:
    """The reactive mentor card of a challenge screen.

    Priority of what it shows: Lia's walkthrough > the open hint > the last test reaction > the pretest line.
    """

    def __init__(self, session: "ChallengeSessionBase") -> None:
        self.session = session

    def content(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, str, str]:
        """Synchronized (mentor_id, expression, message) for the portrait box."""
        session = self.session
        if session.walkthrough.is_showing:
            mentor_id, expression = WALKTHROUGH_MENTOR
            return mentor_id, expression, session.walkthrough.text(language)
        if session.showing_hint:
            mentor_id, expression = session.hint_mentor(session.max_hint_tier)
            return mentor_id, expression, session.engine.get_hint(session.max_hint_tier, language)
        # A celebration does not survive a change in the code: what was right must be tested again.
        is_old_praise = session.run_state is RunState.STALE and session.last_result.passed
        if session.last_result is not None and not is_old_praise:
            result = session.last_result
            return result.mentor_id, result.mentor_expression, self._reaction_text(result, language)
        definition = session.engine.definition
        mentor_id, expression = definition.pretest_mentor
        return mentor_id, expression, resolve_localized(definition.pretest_message, language)

    @staticmethod
    def _reaction_text(result: "ChallengeResult", language: str | None) -> str:
        """The test reaction in the current language (old results carry only the resolved line)."""
        if result.feedback_texts is None:
            return result.feedback_message
        return resolve_localized(result.feedback_texts, language)

    @property
    def tone(self) -> str:
        """Semantic visual tone of the card (neutral/hint/stale/error/pass)."""
        if self.session.is_guidance_showing:
            return PANEL_TONE_HINT
        return PANEL_TONE_BY_RUN_STATE[self.session.run_state]

    @property
    def should_shake(self) -> bool:
        """True while a shake-worthy error of the latest test is on screen (no hint, no edit)."""
        if self.session.is_guidance_showing:
            return False
        return self.session.failed_error_code in self.session.shake_error_codes

    def completion_blocker(self, language: str | None = DEFAULT_LANGUAGE) -> str | None:
        """Localized reason why Complete is disabled, or None when the player can complete."""
        blocker = BLOCKER_BY_RUN_STATE.get(self.session.run_state)
        results = self.session.results
        if blocker is BLOCKER_FAILING and results.passed_count == results.case_count:
            blocker = BLOCKER_OTHER_WAY
        return resolve_localized(blocker, language) if blocker is not None else None
