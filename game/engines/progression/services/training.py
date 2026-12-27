"""Training mode ("Desafios" in the main menu): replay challenges outside the story, anti-farm.

Training runs with no save open, so its results live in `persistent` as plain dicts:
- `training_mastery`: challenge_id -> {"rank", "affinity_awarded"}, built by
  `MasteryService.apply_challenge_mastery` (best rank kept, points capped per challenge).
- `delivered` (one per save): challenge_id -> points already added to that save's affinity.

`TrainingService.pending_grants` hands each save only the difference between what training
earned and what that save already received, so every paid challenge pays at most its rank cap
(+2 for Rank S) once per save: never infinite farm, never a downgrade. A save only starts
receiving after its Prologue ends (G3A-D4), so a New Game always opens with affinity 0.
"""

from collections.abc import Iterable
from typing import Any

from engines.core.base import ChallengeRegistry
from engines.core.contracts import DEFAULT_LANGUAGE
from engines.progression.roles import ROLE_PRE_SELECIONADO
from engines.progression.services.mastery import KEY_AFFINITY_AWARDED, KEY_RANK, MasteryService

ENTRY_CHALLENGE_ID = "challenge_id"
ENTRY_TITLE = "title"
ENTRY_MENTOR_ID = "mentor_id"
ENTRY_BEST_RANK = "best_rank"
ENTRY_POINTS_EARNED = "points_earned"
ENTRY_MAX_POINTS = "max_points"
NO_POINTS = 0


def has_finished_prologue(prologue_completed: bool, role_id: str, hud_visible: bool) -> bool:
    """Whether a save is past the Prologue.

    Saves made on the end card before `prologue_completed` existed have the flag unset; they are the
    only ones with the role won at the end of the Prologue and the HUD already hidden.
    """
    return prologue_completed or (role_id == ROLE_PRE_SELECIONADO and not hud_visible)


class TrainingService:
    """Lists training challenges, records training results and computes per-save point delivery.

    Only `paid_challenge_ids` give points, to the challenge's own mentor (`definition.mentor_id`): the
    story's challenges already paid in the story, so here they only improve the rank.
    """

    def __init__(
        self,
        registry: ChallengeRegistry,
        mastery: MasteryService,
        challenge_ids: Iterable[str],
        paid_challenge_ids: Iterable[str],
    ) -> None:
        self.registry = registry
        self.mastery = mastery
        self.challenge_ids: tuple[str, ...] = tuple(
            challenge_id for challenge_id in challenge_ids if registry.has(challenge_id)
        )
        self.paid_challenge_ids: frozenset[str] = frozenset(paid_challenge_ids)

    def mentor_for(self, challenge_id: str) -> str:
        return self.registry.get(challenge_id).definition.mentor_id

    def entries(
        self,
        training_mastery: dict[str, dict[str, Any]],
        language: str | None = DEFAULT_LANGUAGE,
    ) -> list[dict[str, Any]]:
        """Rows for the training list: title, mentor, best training rank (None if never done) and points."""
        rows = []
        for challenge_id in self.challenge_ids:
            record = training_mastery.get(challenge_id) or {}
            is_paid = challenge_id in self.paid_challenge_ids
            rows.append(
                {
                    ENTRY_CHALLENGE_ID: challenge_id,
                    ENTRY_TITLE: self.registry.get(challenge_id).get_title(language),
                    ENTRY_MENTOR_ID: self.mentor_for(challenge_id),
                    ENTRY_BEST_RANK: record.get(KEY_RANK),
                    ENTRY_POINTS_EARNED: int(record.get(KEY_AFFINITY_AWARDED, 0)) if is_paid else NO_POINTS,
                    ENTRY_MAX_POINTS: self.mastery.max_challenge_affinity() if is_paid else NO_POINTS,
                }
            )
        return rows

    def record(
        self,
        training_mastery: dict[str, dict[str, Any]],
        challenge_id: str,
        max_hint_tier: int,
        failed_attempts: int = 0,
    ) -> tuple[str, dict[str, dict[str, Any]]]:
        """Return (rank achieved this run, new training_mastery dict); the input dict is not mutated."""
        s_rank_limit = self.registry.get(challenge_id).definition.max_failed_tests_for_s
        _best_rank, _delta, updated_record = self.mastery.apply_challenge_mastery(
            challenge_mastery=training_mastery,
            challenge_id=challenge_id,
            max_hint_tier=max_hint_tier,
            failed_attempts=failed_attempts,
            max_failed_tests_for_s=s_rank_limit,
        )
        achieved_rank = self.mastery.compute_mastery_rank(max_hint_tier, failed_attempts, s_rank_limit)
        updated = dict(training_mastery)
        updated[challenge_id] = updated_record
        return achieved_rank, updated

    def pending_grants(
        self,
        training_mastery: dict[str, dict[str, Any]],
        delivered: dict[str, int],
        *,
        prologue_completed: bool,
    ) -> tuple[dict[str, int], dict[str, int]]:
        """Return ({mentor_id: points to add to this save}, new delivered dict for this save).

        Before the Prologue ends nothing is granted nor marked as delivered: the points stay pending.
        """
        grants: dict[str, int] = {}
        updated_delivered = dict(delivered)
        if not prologue_completed:
            return grants, updated_delivered
        for challenge_id in self.challenge_ids:
            if challenge_id not in self.paid_challenge_ids:
                continue
            earned = int((training_mastery.get(challenge_id) or {}).get(KEY_AFFINITY_AWARDED, 0))
            already = int(delivered.get(challenge_id, 0))
            missing = max(0, earned - already)
            if missing == 0:
                continue
            mentor_id = self.mentor_for(challenge_id)
            grants[mentor_id] = grants.get(mentor_id, 0) + missing
            updated_delivered[challenge_id] = already + missing
        return grants, updated_delivered
