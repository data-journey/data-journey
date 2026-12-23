"""Splits the affinity a challenge pays among its reward mentors (round-robin, replay-consistent)."""

from collections.abc import Iterable


class AffinityRewardService:
    """Who receives each point; how many points a challenge pays is `MasteryService`'s job."""

    def distribute_challenge_affinity(
        self,
        mentor_ids: Iterable[str],
        affinity_delta: int,
        previous_awarded: int = 0,
    ) -> dict[str, int]:
        """Distribute newly earned challenge affinity points round-robin across reward mentors.

        Guarantees that earning Rank B (+1) then upgrading via Replay to Rank S (+1)
        produces the exact same per-mentor totals as achieving Rank S on the first try.
        """
        mentors = [mentor_id for mentor_id in mentor_ids if mentor_id]
        safe_delta = max(0, int(affinity_delta))
        if not mentors or safe_delta == 0:
            return {}

        start_index = max(0, int(previous_awarded))
        grants: dict[str, int] = {}
        for step in range(safe_delta):
            target = mentors[(start_index + step) % len(mentors)]
            grants[target] = grants.get(target, 0) + 1
        return grants


DEFAULT_REWARDS = AffinityRewardService()
