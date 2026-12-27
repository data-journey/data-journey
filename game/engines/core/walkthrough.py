"""Lia's step-by-step walkthrough: the last safety net after the cheat sheet (hint 3).

A small state machine on its own so `ChallengeSessionBase` only coordinates panels.
Invariants:
- It unlocks only after `UNLOCK_FAILED_TESTS` failed test(s) with the final hint already seen.
- Showing it never changes Mastery (the rank still comes from the hint tier and failed tests).
- Advancing past the last step closes it.
"""

from engines.core.contracts import DEFAULT_LANGUAGE, WalkthroughSteps, resolve_localized
from engines.core.mentors import EXPR_EXPLAINING, MENTOR_LIA

CLOSED = -1
UNLOCK_FAILED_TESTS = 1
WALKTHROUGH_MENTOR = (MENTOR_LIA, EXPR_EXPLAINING)



class Walkthrough:
    """Steps (focus id or None, localized text) and the player's position in them."""

    def __init__(self, steps: WalkthroughSteps) -> None:
        self.steps = steps
        self.total: int = len(steps)
        self.failed_after_final_hint: int = 0
        self.step: int = CLOSED

    def replace_steps(self, steps: WalkthroughSteps) -> None:
        """Use the current version's steps in a session that came from a save (keeps the unlock)."""
        self.steps = steps
        self.total = len(steps)
        if self.step >= self.total:
            self.close()

    def record_failed_test(self, saw_final_hint: bool) -> None:
        """Count a failed test; only failures after the cheat sheet unlock the walkthrough."""
        if saw_final_hint:
            self.failed_after_final_hint += 1

    @property
    def is_unlocked(self) -> bool:
        return bool(self.steps) and self.failed_after_final_hint >= UNLOCK_FAILED_TESTS

    @property
    def is_showing(self) -> bool:
        return self.step != CLOSED

    @property
    def step_number(self) -> int:
        """1-based position for the "STEP n/total" label."""
        return self.step + 1

    @property
    def is_last_step(self) -> bool:
        return self.step_number >= self.total

    def open(self) -> bool:
        """Show step 1; returns False (and does nothing) while still locked."""
        if not self.is_unlocked:
            return False
        self.step = 0
        return True

    def close(self) -> None:
        self.step = CLOSED

    def next_step(self) -> None:
        """Advance one step; past the last step the walkthrough closes."""
        if not self.is_showing:
            return
        self.step += 1
        if self.step >= self.total:
            self.close()

    def previous_step(self) -> None:
        if self.step > 0:
            self.step -= 1

    @property
    def focus_id(self) -> str | None:
        """Slot/line id the current step points at (None: no highlight)."""
        if not self.is_showing:
            return None
        return self.steps[self.step][0]

    def text(self, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Text of the current step ("" while closed)."""
        if not self.is_showing:
            return ""
        return resolve_localized(self.steps[self.step][1], language)
