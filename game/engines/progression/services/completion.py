"""What finishing a challenge changes in a save: rank, mastery record and points per mentor.

Pure calculation: `record_challenge_completion` (`game/state/player_state.rpy`) only applies the outcome.
"""

from collections.abc import Iterable
from dataclasses import dataclass

from engines.core.base import ChallengeRegistry
from engines.progression.services.mastery import KEY_AFFINITY_AWARDED, MasteryService
from engines.progression.services.rewards import AffinityRewardService


@dataclass(frozen=True)
class CompletionOutcome:
    """Best rank kept, points earned now, the new mastery record and who gets each point."""

    rank: str
    affinity_delta: int
    record: dict[str, object]
    grants: dict[str, int]


class ChallengeCompletionService:
    """Joins the mastery rule (how many points) with the reward rule (for whom)."""

    def __init__(
        self, registry: ChallengeRegistry, mastery: MasteryService, rewards: AffinityRewardService
    ) -> None:
        self.registry = registry
        self.mastery = mastery
        self.rewards = rewards

    def _reward_mentors(self, challenge_id: str, mentor_ids: str | Iterable[str] | None) -> tuple[str, ...]:
        """The given mentor(s); with none given, the ones the challenge itself declares."""
        if isinstance(mentor_ids, str):
            return (mentor_ids,) if mentor_ids else ()
        if mentor_ids:
            return tuple(mentor_ids)
        if self.registry.has(challenge_id):
            return self.registry.get(challenge_id).definition.effective_reward_mentors
        return ()

    def settle(
        self,
        challenge_mastery: dict[str, dict[str, object]],
        challenge_id: str,
        max_hint_tier: int,
        failed_attempts: int = 0,
        mentor_ids: str | Iterable[str] | None = None,
    ) -> CompletionOutcome:
        """Outcome of one completion; the input dict is not mutated."""
        s_rank_limit = None
        if self.registry.has(challenge_id):
            s_rank_limit = self.registry.get(challenge_id).definition.max_failed_tests_for_s
        rank, affinity_delta, record = self.mastery.apply_challenge_mastery(
            challenge_mastery=challenge_mastery,
            challenge_id=challenge_id,
            max_hint_tier=max_hint_tier,
            failed_attempts=failed_attempts,
            max_failed_tests_for_s=s_rank_limit,
        )
        grants = self.rewards.distribute_challenge_affinity(
            self._reward_mentors(challenge_id, mentor_ids),
            affinity_delta,
            previous_awarded=int(challenge_mastery.get(challenge_id, {}).get(KEY_AFFINITY_AWARDED, 0)),
        )
        return CompletionOutcome(rank, affinity_delta, record, grants)
