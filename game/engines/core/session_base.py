"""Shared UI ViewModel flow for every Notebook challenge (Arcs 0..6).

`ChallengeSessionBase` owns the attempt cycle every challenge screen repeats: the
Test -> Complete flow, the dirty flag (edits after the last test), progressive hints
and the rollback-safe completion payload. What the screen shows from that state lives
in small composed parts: `walkthrough` (Lia's steps), `mentor_panel` (the mentor card)
and `results` (the result table). Each challenge Session inherits this class and only
implements its own editing actions and how its draft becomes an engine submission.
"""

from abc import ABC, abstractmethod
from typing import Any

from engines.core.base import BaseChallengeEngine
from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    MAX_HINT_TIER,
    NO_HINT,
    NOT_IN_SEQUENCE,
    PAYLOAD_ATTEMPTS,
    PAYLOAD_CHALLENGE_ID,
    PAYLOAD_FAILED_ATTEMPTS,
    PAYLOAD_IS_REPLAY,
    PAYLOAD_MASTERY_RANK,
    PAYLOAD_MAX_HINT_TIER,
    PAYLOAD_PASSED,
    ChallengeResult,
    MentorPose,
    ResultRow,
)
from engines.core.mentor_panel import MentorPanel
from engines.core.mentors import HINT_MENTOR_DISPATCH
from engines.core.mission_briefing import MissionBriefing, build_mission_briefing
from engines.core.result_table import ResultTable
from engines.core.run_state import RESULT_ON_SCREEN_STATES, RunState
from engines.core.walkthrough import Walkthrough
from engines.progression.services.mastery import compute_mastery_rank


class ChallengeSessionBase(ABC):
    """Test -> Complete flow, hints, dirty tracking and payload shared by all challenge screens.

    Invariants:
    - `can_complete` is True only after a passing test with no edit since (no stale submission).
    - Testing never changes Mastery: the rank comes only from `max_hint_tier` and failed tests.
    - `max_hint_tier` never decreases, not even after `reset_draft()`.
    - Lia's walkthrough unlocks only after hint 3 plus a failed test; it never changes the rank.
    """

    # Error codes that shake the mentor portrait (each challenge may override).
    shake_error_codes: tuple[str, ...] = ()

    def __init__(self, engine: BaseChallengeEngine, is_replay: bool = False) -> None:
        self.engine = engine
        self.is_replay = bool(is_replay)
        self.last_result: ChallengeResult | None = None
        self.max_hint_tier: int = NO_HINT
        self.showing_hint: bool = False
        self.attempts: int = 0
        self.failed_attempts: int = 0
        self._dirty: bool = True
        self.walkthrough = Walkthrough(engine.definition.walkthrough)
        self.mentor_panel = MentorPanel(self)
        self.results = ResultTable(self)

    # Class default, so sessions restored from older saves start with no cache.
    _mission_briefings: dict[str | None, MissionBriefing] | None = None

    def mission_briefing(self, language: str | None = DEFAULT_LANGUAGE) -> MissionBriefing:
        """The Mission Card (read-only: opening it never touches attempts, hints or Mastery).

        Built once per language: the screen reads it on every redraw.
        """
        if self._mission_briefings is None:
            self._mission_briefings = {}
        if language not in self._mission_briefings:
            self._mission_briefings[language] = build_mission_briefing(self.engine, language)
        return self._mission_briefings[language]

    # Hooks each challenge implements -------------------------------------------------
    @abstractmethod
    def current_submission(self) -> Any:
        """Return the player's current draft in the format `engine.evaluate` expects."""

    @abstractmethod
    def _restore_starter_draft(self) -> None:
        """Replace the draft with the engine's starter submission."""

    @abstractmethod
    def _is_draft_valid(self) -> bool:
        """Whether this version still knows every option of the draft (it may come from an older save)."""

    def hint_mentor(self, tier: int) -> MentorPose:
        """Mentor delivering hint `tier` (default: the shared concept/scaffold/cheat-sheet ladder)."""
        return HINT_MENTOR_DISPATCH[tier]

    def pending_rows(self) -> list[ResultRow]:
        """Rows of the result table before the first test."""
        return self.engine.pending_rows()

    def _is_draft_edited(self) -> bool:
        return self.current_submission() != self.engine.default_submission()

    # Save from another version -------------------------------------------------------
    def rebind_engine(self, engine: BaseChallengeEngine) -> None:
        """Swap the engine copy that came inside a save for the current one.

        Texts and answers then follow this version. Hints and attempts stay; only a draft whose
        options no longer exist goes back to the starter one.
        """
        if engine is self.engine:
            return
        self.engine = engine
        self._mission_briefings = None
        self.walkthrough.replace_steps(engine.definition.walkthrough)
        if not self._is_draft_valid():
            self.reset_draft()
        elif self.should_animate_results:
            self.last_result = self._evaluate_draft(DEFAULT_LANGUAGE)

    # Attempt cycle -------------------------------------------------------------------
    def _mark_dirty(self) -> None:
        """Call after every draft edit so Complete waits for a new test run."""
        self._dirty = True

    def reset_draft(self) -> None:
        """Restore the starter draft, keeping `max_hint_tier` (hints already seen stay counted)."""
        self._restore_starter_draft()
        self.last_result = None
        self.showing_hint = False
        self.walkthrough.close()
        self._mark_dirty()

    def _evaluate_draft(self, language: str | None) -> ChallengeResult:
        """Verdict and rank of the current draft, without counting an attempt."""
        result = self.engine.evaluate(self.current_submission(), language=language, max_hint_tier=self.max_hint_tier)
        if result.passed:
            result.mastery_rank = compute_mastery_rank(
                self.max_hint_tier,
                self.failed_attempts,
                self.engine.definition.max_failed_tests_for_s,
            )
        return result

    def run_tests(self, language: str | None = DEFAULT_LANGUAGE) -> ChallengeResult:
        """Evaluate the current draft, record the attempt and clear the dirty flag."""
        self.attempts += 1
        self.showing_hint = False
        self.walkthrough.close()
        self.last_result = self._evaluate_draft(language)
        self._dirty = False
        if not self.last_result.passed:
            self.failed_attempts += 1
            self.walkthrough.record_failed_test(saw_final_hint=self.max_hint_tier == MAX_HINT_TIER)
        return self.last_result

    def request_hint(self, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Unlock the next progressive hint tier (up to MAX_HINT_TIER) and return its text.

        Ignored after a passing test: the rank on screen would silently drop.
        """
        if not self.can_request_hint:
            return ""
        if self.max_hint_tier < MAX_HINT_TIER:
            self.max_hint_tier += 1
        self.showing_hint = True
        self.walkthrough.close()
        return self.engine.get_hint(self.max_hint_tier, language)

    def review_hint(self) -> None:
        """Show again the last hint seen, without unlocking the next one (never changes the rank)."""
        if self.can_review_hint:
            self.showing_hint = True
            self.walkthrough.close()

    def open_walkthrough(self) -> None:
        """Show step 1 of Lia's reasoning in place of the hint (ignored while it is still locked)."""
        if self.walkthrough.open():
            self.showing_hint = False

    # Run state: every "can I complete / what tone / animate?" question reads from here ----
    @property
    def run_state(self) -> RunState:
        """Where the draft stands: untested, edited after the test, failed or passed."""
        if self.last_result is None:
            return RunState.UNTESTED
        if self._dirty:
            return RunState.STALE
        return RunState.PASSED if self.last_result.passed else RunState.FAILED

    @property
    def has_untested_edits(self) -> bool:
        """True when the draft changed after the last test run (explains disabled Complete)."""
        return self.run_state is RunState.STALE

    @property
    def should_animate_results(self) -> bool:
        """True right after running tests (before the player edits the draft again)."""
        return self.run_state in RESULT_ON_SCREEN_STATES

    @property
    def can_complete(self) -> bool:
        return self.run_state is RunState.PASSED

    @property
    def can_request_hint(self) -> bool:
        """Hints close once the draft passes (editing it again reopens them)."""
        return not self.can_complete

    @property
    def can_review_hint(self) -> bool:
        """True when a hint already seen is off screen and asking again would unlock the next tier."""
        return self.can_request_hint and not self.showing_hint and NO_HINT < self.max_hint_tier < MAX_HINT_TIER

    @property
    def has_progress(self) -> bool:
        """True when leaving now would throw something away: a test, a hint or an edited draft."""
        if self.attempts > 0 or self.max_hint_tier > NO_HINT:
            return True
        return self._is_draft_edited()

    @property
    def failed_error_code(self) -> str | None:
        """Error code of the latest test while it is still on screen (no edit since); else None."""
        if self.run_state is not RunState.FAILED:
            return None
        return self.last_result.error_code

    # What the mentor card is showing ---------------------------------------------------
    @property
    def is_final_hint_showing(self) -> bool:
        """True while the card shows the cheat sheet (hint 3)."""
        return self.showing_hint and self.max_hint_tier == MAX_HINT_TIER

    @property
    def is_guidance_showing(self) -> bool:
        """True while the card shows a hint or Lia's walkthrough instead of a test reaction."""
        return self.walkthrough.is_showing or self.showing_hint

    @property
    def sequence_position(self) -> tuple[int, int] | None:
        """(index, total), 1-based, when the challenge is part of a chapter sequence; else None."""
        definition = self.engine.definition
        if definition.sequence_total == NOT_IN_SEQUENCE:
            return None
        return definition.sequence_index, definition.sequence_total

    def build_completion_payload(self) -> dict[str, Any]:
        """Return a simple pickle/rollback-safe dict to hand back to the Ren'Py script."""
        if not self.can_complete or self.last_result is None:
            raise ValueError("Challenge cannot be completed until the current draft passes tests.")
        return {
            PAYLOAD_CHALLENGE_ID: self.engine.definition.challenge_id,
            PAYLOAD_PASSED: True,
            PAYLOAD_MASTERY_RANK: self.last_result.mastery_rank,
            PAYLOAD_MAX_HINT_TIER: self.max_hint_tier,
            PAYLOAD_ATTEMPTS: self.attempts,
            PAYLOAD_FAILED_ATTEMPTS: self.failed_attempts,
            PAYLOAD_IS_REPLAY: self.is_replay,
        }
