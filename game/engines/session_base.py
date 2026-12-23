"""Shared UI ViewModel flow for every Notebook challenge (Arcs 0..6).

`ChallengeSessionBase` owns the parts every challenge screen repeats: the
Test -> Complete flow, the dirty flag (edits after the last test), progressive
hints, the mentor feedback panel, and the rollback-safe completion payload.
Each challenge Session inherits it and only implements its own editing actions
and how its draft becomes an engine submission.
"""

from abc import ABC, abstractmethod
from typing import Any

from engines.base import MAX_HINT_TIER, BaseChallengeEngine
from engines.contracts import (
    DEFAULT_LANGUAGE,
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
    NOT_IN_SEQUENCE,
    PAYLOAD_ATTEMPTS,
    PAYLOAD_CHALLENGE_ID,
    PAYLOAD_FAILED_ATTEMPTS,
    PAYLOAD_IS_REPLAY,
    PAYLOAD_MASTERY_RANK,
    PAYLOAD_MAX_HINT_TIER,
    PAYLOAD_PASSED,
    ROW_ANIM_FAIL,
    ROW_ANIM_NONE,
    ROW_ANIM_PASS,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_SKIPPED,
    ChallengeResult,
    resolve_localized,
)
from engines.item_code import EXPR_EXPLAINING, MENTOR_LIA
from engines.progression import compute_mastery_rank

NO_HINT = 0

NO_WALKTHROUGH = -1
WALKTHROUGH_UNLOCK_FAILED_TESTS = 1
WALKTHROUGH_MENTOR = (MENTOR_LIA, EXPR_EXPLAINING)

PANEL_TONE_NEUTRAL = "neutral"
PANEL_TONE_HINT = "hint"
PANEL_TONE_STALE = "stale"
PANEL_TONE_ERROR = "error"
PANEL_TONE_PASS = "pass"

ROW_STATUS_KEY = "status"
FAILING_ROW_STATUSES: tuple[str, ...] = (STATUS_FAIL, STATUS_SKIPPED)

BLOCKER_NOT_TESTED: dict[str, str] = {
    LANG_PT_BR: "Teste antes de entregar",
    LANG_EN: "Test before you submit",
    LANG_JA: "提出の前にテストして",
}
BLOCKER_UNTESTED_EDITS: dict[str, str] = {
    LANG_PT_BR: "Você mudou o código: teste de novo",
    LANG_EN: "You changed the code: test again",
    LANG_JA: "コードを変えたよ：もう一度テスト",
}
BLOCKER_FAILING: dict[str, str] = {
    LANG_PT_BR: "Ainda há testes falhando",
    LANG_EN: "Some tests are still failing",
    LANG_JA: "まだ失敗しているテストがある",
}


class ChallengeSessionBase(ABC):
    """Test -> Complete flow, hints, dirty tracking and payload shared by all challenge screens.

    Invariants:
    - `can_complete` is True only after a passing test with no edit since (no stale submission).
    - Testing never changes Mastery: the rank comes only from `max_hint_tier`.
    - `max_hint_tier` never decreases, not even after `reset_draft()`.
    - Lia's walkthrough unlocks only after hint 3 plus a failed test; it never changes the rank.
    """

    def __init__(self, engine: BaseChallengeEngine, is_replay: bool = False) -> None:
        self.engine = engine
        self.is_replay = bool(is_replay)
        self.last_result: ChallengeResult | None = None
        self.max_hint_tier: int = NO_HINT
        self.showing_hint: bool = False
        self.attempts: int = 0
        self.failed_attempts: int = 0
        self._dirty: bool = True
        self.failed_after_final_hint: int = 0
        self.walkthrough_step: int = NO_WALKTHROUGH

    # Hooks each challenge implements -------------------------------------------------
    @abstractmethod
    def current_submission(self) -> Any:
        """Return the player's current draft in the format `engine.evaluate` expects."""

    @abstractmethod
    def _restore_starter_draft(self) -> None:
        """Replace the draft with the engine's starter submission."""

    @abstractmethod
    def hint_mentor(self, tier: int) -> tuple[str, str]:
        """Return (mentor_id, expression) that delivers hint `tier`."""

    @abstractmethod
    def pretest_panel(self) -> tuple[str, str, dict[str, str]]:
        """Return (mentor_id, expression, localized message) shown before the first test."""

    # Shared flow ------------------------------------------------------------------
    def _mark_dirty(self) -> None:
        """Call after every draft edit so Complete waits for a new test run."""
        self._dirty = True

    def reset_draft(self) -> None:
        """Restore the starter draft, keeping `max_hint_tier` (hints already seen stay counted)."""
        self._restore_starter_draft()
        self.last_result = None
        self.showing_hint = False
        self.walkthrough_step = NO_WALKTHROUGH
        self._mark_dirty()

    def run_tests(self, language: str | None = DEFAULT_LANGUAGE) -> ChallengeResult:
        """Evaluate the current draft, record the attempt and clear the dirty flag."""
        self.attempts += 1
        self.showing_hint = False
        self.walkthrough_step = NO_WALKTHROUGH
        self.last_result = self.engine.evaluate(
            self.current_submission(),
            language=language,
            max_hint_tier=self.max_hint_tier,
        )
        self._dirty = False
        if not self.last_result.passed:
            self.failed_attempts += 1
            if self.max_hint_tier == MAX_HINT_TIER:
                self.failed_after_final_hint += 1
            return self.last_result
        self.last_result.mastery_rank = compute_mastery_rank(
            self.max_hint_tier,
            self.failed_attempts,
            self.engine.definition.max_failed_tests_for_s,
        )
        return self.last_result

    def request_hint(self, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Unlock the next progressive hint tier (up to MAX_HINT_TIER) and return its text."""
        if self.max_hint_tier < MAX_HINT_TIER:
            self.max_hint_tier += 1
        self.showing_hint = True
        self.walkthrough_step = NO_WALKTHROUGH
        return self.engine.get_hint(self.max_hint_tier, language)

    # Lia's step-by-step walkthrough ---------------------------------------------------
    @property
    def can_open_walkthrough(self) -> bool:
        """True once the cheat sheet (hint 3) was not enough: a test failed after it."""
        return bool(self.engine.definition.walkthrough) and (
            self.failed_after_final_hint >= WALKTHROUGH_UNLOCK_FAILED_TESTS
        )

    @property
    def showing_walkthrough(self) -> bool:
        return self.walkthrough_step != NO_WALKTHROUGH

    @property
    def walkthrough_total(self) -> int:
        return len(self.engine.definition.walkthrough)

    def open_walkthrough(self) -> None:
        """Show step 1 of Lia's reasoning (ignored while it is still locked)."""
        if not self.can_open_walkthrough:
            return
        self.showing_hint = False
        self.walkthrough_step = 0

    def close_walkthrough(self) -> None:
        self.walkthrough_step = NO_WALKTHROUGH

    def next_walkthrough_step(self) -> None:
        """Advance one step; past the last step the walkthrough closes."""
        if not self.showing_walkthrough:
            return
        self.walkthrough_step += 1
        if self.walkthrough_step >= self.walkthrough_total:
            self.close_walkthrough()

    def previous_walkthrough_step(self) -> None:
        if self.walkthrough_step > 0:
            self.walkthrough_step -= 1

    @property
    def walkthrough_focus_id(self) -> str | None:
        """Slot/line id the current walkthrough step points at (None: no highlight)."""
        if not self.showing_walkthrough:
            return None
        return self.engine.definition.walkthrough[self.walkthrough_step][0]

    def walkthrough_text(self, language: str | None = DEFAULT_LANGUAGE) -> str:
        return resolve_localized(self.engine.definition.walkthrough[self.walkthrough_step][1], language)

    def get_active_hint(self, language: str | None = DEFAULT_LANGUAGE) -> str | None:
        """Resolve the current unlocked hint in the active language."""
        if self.max_hint_tier == NO_HINT:
            return None
        return self.engine.get_hint(self.max_hint_tier, language)

    def active_mentor_panel(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, str, str]:
        """Return synchronized (mentor_id, expression, message) for the reactive portrait box."""
        if self.showing_walkthrough:
            mentor_id, expression = WALKTHROUGH_MENTOR
            return mentor_id, expression, self.walkthrough_text(language)
        if self.showing_hint and self.max_hint_tier > NO_HINT:
            mentor_id, expression = self.hint_mentor(self.max_hint_tier)
            return mentor_id, expression, self.engine.get_hint(self.max_hint_tier, language)
        if self.last_result is not None:
            return (
                self.last_result.mentor_id,
                self.last_result.mentor_expression,
                self.last_result.feedback_message,
            )
        mentor_id, expression, message = self.pretest_panel()
        return mentor_id, expression, resolve_localized(message, language)

    @property
    def has_untested_edits(self) -> bool:
        """True when the draft changed after the last test run (explains disabled Complete)."""
        return bool(self._dirty and self.last_result is not None)

    @property
    def should_animate_results(self) -> bool:
        """True right after running tests (before the player edits the draft again)."""
        return bool(self.last_result is not None and not self._dirty)

    @property
    def can_complete(self) -> bool:
        return bool(self.last_result is not None and self.last_result.passed and not self._dirty)

    @property
    def mentor_panel_tone(self) -> str:
        """Semantic visual tone for the mentor feedback panel (neutral/hint/stale/error/pass)."""
        if self.showing_walkthrough or (self.showing_hint and self.max_hint_tier > NO_HINT):
            return PANEL_TONE_HINT
        if self.has_untested_edits:
            return PANEL_TONE_STALE
        if self.can_complete:
            return PANEL_TONE_PASS
        if self.last_result is not None and not self.last_result.passed:
            return PANEL_TONE_ERROR
        return PANEL_TONE_NEUTRAL

    @property
    def sequence_position(self) -> tuple[int, int] | None:
        """(index, total), 1-based, when the challenge is part of a chapter sequence; else None."""
        definition = self.engine.definition
        if definition.sequence_total == NOT_IN_SEQUENCE:
            return None
        return definition.sequence_index, definition.sequence_total

    def completion_blocker(self, language: str | None = DEFAULT_LANGUAGE) -> str | None:
        """Localized reason why Complete is disabled, or None when the player can complete."""
        if self.can_complete:
            return None
        if self.last_result is None:
            return resolve_localized(BLOCKER_NOT_TESTED, language)
        if self.has_untested_edits:
            return resolve_localized(BLOCKER_UNTESTED_EDITS, language)
        return resolve_localized(BLOCKER_FAILING, language)

    def _shake_error_codes(self) -> tuple[str, ...]:
        """Error codes that shake the mentor portrait (override per challenge; default none)."""
        return ()

    @property
    def should_shake_mentor(self) -> bool:
        """True while a shake-worthy error from the latest test is on screen (no hint, no edit)."""
        return bool(
            not self.showing_hint
            and not self.showing_walkthrough
            and not self._dirty
            and self.last_result is not None
            and self.last_result.error_code in self._shake_error_codes()
        )

    @property
    def case_count(self) -> int:
        """Number of result rows (cases) the challenge evaluates."""
        if self.last_result is None:
            return len(self.preview_rows())
        return len(self.last_result.rows_preview)

    @property
    def passed_count(self) -> int:
        """Rows marked PASS in the latest result (0 before the first test)."""
        if self.last_result is None:
            return 0
        return sum(1 for row in self.last_result.rows_preview if row.get(ROW_STATUS_KEY) == STATUS_PASS)

    def preview_rows(self) -> list[dict[str, Any]]:
        """Rows shown before the first test (override with a pending preview); default: none."""
        if self.last_result is not None:
            return self.last_result.rows_preview
        return []

    def row_feedback_anim(self, row: dict[str, Any]) -> str:
        """ATL feedback tag for a result row right after a test (none while editing)."""
        if not self.should_animate_results:
            return ROW_ANIM_NONE
        status = row.get(ROW_STATUS_KEY)
        if status == STATUS_PASS:
            return ROW_ANIM_PASS
        if status in FAILING_ROW_STATUSES:
            return ROW_ANIM_FAIL
        return ROW_ANIM_NONE

    def build_completion_payload(self) -> dict[str, Any]:
        """Return a simple pickle/rollback-safe dict to hand back to the Ren'Py script."""
        if not self.can_complete or self.last_result is None:
            raise ValueError("Challenge cannot be completed until the current draft passes tests.")
        return {
            PAYLOAD_CHALLENGE_ID: self.engine.challenge_id,
            PAYLOAD_PASSED: True,
            PAYLOAD_MASTERY_RANK: self.last_result.mastery_rank,
            PAYLOAD_MAX_HINT_TIER: self.max_hint_tier,
            PAYLOAD_ATTEMPTS: self.attempts,
            PAYLOAD_FAILED_ATTEMPTS: self.failed_attempts,
            PAYLOAD_IS_REPLAY: self.is_replay,
        }
