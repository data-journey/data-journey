"""Mastery Ranks (S/A/B) per challenge and the anti-farm affinity cap each rank allows.

Stateless; works on the save-safe `challenge_mastery` dict. Matches `openspec/specs/progression-and-affinity/spec.md`.
"""

from collections.abc import Iterable

from engines.core.contracts import NO_HINT
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH

RANK_S = "S"
RANK_A = "A"
RANK_B = "B"
HIGH_RANKS: frozenset[str] = frozenset({RANK_S, RANK_A})
MEDIUM_HINT_TIERS: tuple[int, ...] = (1, 2)

KEY_RANK = "rank"
KEY_AFFINITY_AWARDED = "affinity_awarded"

MASTERY_ORDER: dict[str, int] = {RANK_B: 1, RANK_A: 2, RANK_S: 3}
MASTERY_AFFINITY_CAP: dict[str, int] = {RANK_B: 1, RANK_A: 2, RANK_S: 2}


class MasteryService:
    """Rank of one challenge run, chapter rank of a sequence, and the points a challenge may still pay."""

    def compute_mastery_rank(
        self,
        max_hint_tier: int,
        failed_attempts: int = 0,
        max_failed_tests_for_s: int | None = None,
    ) -> str:
        """Map the highest hint tier used into Mastery Rank (S, A, or B).

        With `max_failed_tests_for_s` set, a no-hint run with more failed tests than
        the limit gets A instead of S (blocks blind brute force); hints still decide A/B.
        """
        safe_tier = max(NO_HINT, int(max_hint_tier))
        if safe_tier == NO_HINT:
            over_limit = max_failed_tests_for_s is not None and int(failed_attempts) > max_failed_tests_for_s
            return RANK_A if over_limit else RANK_S
        if safe_tier in MEDIUM_HINT_TIERS:
            return RANK_A
        return RANK_B

    def combine_mastery_ranks(self, ranks: Iterable[str]) -> str:
        """Chapter rank for a sequence of challenges: the weakest rank wins (B < A < S).

        Unknown ranks count as B; an empty sequence is B (nothing proved yet).
        """
        known_ranks = [rank if rank in MASTERY_ORDER else RANK_B for rank in ranks]
        if not known_ranks:
            return RANK_B
        return min(known_ranks, key=MASTERY_ORDER.__getitem__)

    def max_challenge_affinity(self) -> int:
        """Highest affinity a single challenge can ever award (anti-farm cap shown in the UI)."""
        return max(MASTERY_AFFINITY_CAP.values())

    def next_replay_target(
        self,
        challenge_mastery: dict[str, dict[str, object]],
        challenge_ids: Iterable[str],
    ) -> str | None:
        """Pick the challenge holding back a chapter's Rank S (weakest rank first, chapter order on ties).

        None when nothing holds it back (every challenge is Rank S, or there is none). A challenge
        with no record, or with an unknown rank, counts as B: same rule as `combine_mastery_ranks`.
        """
        rank_orders = {
            challenge_id: MASTERY_ORDER.get(
                str(challenge_mastery.get(challenge_id, {}).get(KEY_RANK, RANK_B)), MASTERY_ORDER[RANK_B]
            )
            for challenge_id in challenge_ids
        }
        below_s = [challenge_id for challenge_id, order in rank_orders.items() if order < MASTERY_ORDER[RANK_S]]
        return min(below_s, key=rank_orders.__getitem__, default=None)

    def remaining_chapter_affinity(
        self,
        challenge_mastery: dict[str, dict[str, object]],
        affinity_challenge_ids: Iterable[str],
    ) -> int:
        """Total remaining affinity points still claimable across a chapter's affinity-bearing challenges."""
        cap = self.max_challenge_affinity()
        return sum(
            max(0, cap - int(challenge_mastery.get(cid, {}).get(KEY_AFFINITY_AWARDED, 0)))
            for cid in affinity_challenge_ids
        )

    def apply_challenge_mastery(
        self,
        challenge_mastery: dict[str, dict[str, object]],
        challenge_id: str,
        max_hint_tier: int,
        failed_attempts: int = 0,
        max_failed_tests_for_s: int | None = None,
    ) -> tuple[str, int, dict[str, object]]:
        """Update mastery record and compute non-farmable affinity delta for a challenge.

        Invariants:
        - Saved rank never downgrades (e.g., S -> B remains S).
        - Total affinity granted per challenge never exceeds its rank cap.
        """
        achieved_rank = self.compute_mastery_rank(max_hint_tier, failed_attempts, max_failed_tests_for_s)
        achieved_cap = MASTERY_AFFINITY_CAP[achieved_rank]
        previous_record = challenge_mastery.get(challenge_id)

        if not previous_record:
            initial_record: dict[str, object] = {
                KEY_RANK: achieved_rank,
                KEY_AFFINITY_AWARDED: achieved_cap,
            }
            return achieved_rank, achieved_cap, initial_record

        previous_rank = str(previous_record.get(KEY_RANK, RANK_B))
        previous_awarded = int(previous_record.get(KEY_AFFINITY_AWARDED, 0))
        is_rank_upgrade = MASTERY_ORDER[achieved_rank] > MASTERY_ORDER.get(previous_rank, 0)
        best_rank = achieved_rank if is_rank_upgrade else previous_rank

        target_cap = MASTERY_AFFINITY_CAP[best_rank]
        affinity_delta = max(0, target_cap - previous_awarded)
        updated_record: dict[str, object] = {
            KEY_RANK: best_rank,
            KEY_AFFINITY_AWARDED: previous_awarded + affinity_delta,
        }
        return best_rank, affinity_delta, updated_record


DEFAULT_MASTERY = MasteryService()


def compute_mastery_rank(
    max_hint_tier: int,
    failed_attempts: int = 0,
    max_failed_tests_for_s: int | None = None,
) -> str:
    return DEFAULT_MASTERY.compute_mastery_rank(max_hint_tier, failed_attempts, max_failed_tests_for_s)


def apply_challenge_mastery(
    challenge_mastery: dict[str, dict[str, object]],
    challenge_id: str,
    max_hint_tier: int,
    failed_attempts: int = 0,
    max_failed_tests_for_s: int | None = None,
) -> tuple[str, int, dict[str, object]]:
    return DEFAULT_MASTERY.apply_challenge_mastery(
        challenge_mastery, challenge_id, max_hint_tier, failed_attempts, max_failed_tests_for_s
    )


def pass_feedback_key(rank: str) -> str:
    """Pass line a rank earns: the warm one for S/A, the "it works, but..." one for B."""
    return FEEDBACK_PASS_HIGH if rank in HIGH_RANKS else FEEDBACK_PASS_B


def combine_mastery_ranks(ranks: Iterable[str]) -> str:
    return DEFAULT_MASTERY.combine_mastery_ranks(ranks)
