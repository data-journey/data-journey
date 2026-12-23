"""Bond Ranks (0-5): affinity points -> rank, titles, progress bar and Bond Events unlocked.

Stateless; works on the save-safe `affinity_points` ints. Matches `openspec/specs/progression-and-affinity/spec.md`.
"""

from collections.abc import Iterable

from engines.core.contracts import DEFAULT_LANGUAGE, LANG_EN, LANG_JA, LANG_PT_BR, resolve_localized

MIN_BOND_RANK = 0
FIRST_UNLOCKABLE_BOND_RANK = 1
MAX_BOND_RANK = 5
MIN_AFFINITY_POINTS = 0

BOND_RANK_THRESHOLDS: tuple[tuple[int, int, dict[str, str]], ...] = (
    (
        0,
        0,
        {
            LANG_PT_BR: "Desconhecido / Novato",
            LANG_EN: "Stranger / Newcomer",
            LANG_JA: "初対面 / 新人",
        },
    ),
    (
        1,
        2,
        {
            LANG_PT_BR: "Colega de Escritório",
            LANG_EN: "Office Teammate",
            LANG_JA: "オフィスの同僚",
        },
    ),
    (
        2,
        6,
        {
            LANG_PT_BR: "Parceiro de Bugs",
            LANG_EN: "Bug-Hunting Partner",
            LANG_JA: "バグ退治の相棒",
        },
    ),
    (
        3,
        11,
        {
            LANG_PT_BR: "Confiança em Produção",
            LANG_EN: "Trusted in Production",
            LANG_JA: "本番を任せられる仲",
        },
    ),
    (
        4,
        17,
        {
            LANG_PT_BR: "Quase Mais que Colegas",
            LANG_EN: "More Than Coworkers",
            LANG_JA: "同僚以上、恋人未満",
        },
    ),
    (
        5,
        24,
        {
            LANG_PT_BR: "Vínculo Máximo (SSR Bond)",
            LANG_EN: "Max Bond (SSR Bond)",
            LANG_JA: "最大絆 (SSR Bond)",
        },
    ),
)


FULL_PROGRESS_BAR: tuple[int, int] = (1, 1)


class BondService:
    """Everything about the relationship rank with one mentor (no challenge or reward rules here)."""

    def get_bond_rank(self, points: int) -> int:
        """Compute the Bond Rank [0..5] corresponding to accumulated affinity points."""
        safe_points = max(MIN_AFFINITY_POINTS, int(points))
        achieved_rank = MIN_BOND_RANK
        for rank_level, required_points, _ in BOND_RANK_THRESHOLDS:
            if safe_points >= required_points:
                achieved_rank = rank_level
        return achieved_rank

    def get_bond_rank_title(self, rank: int, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Return the localized display title for a Bond Rank [0..5]."""
        for rank_level, _, localized_titles in BOND_RANK_THRESHOLDS:
            if rank_level == rank:
                return resolve_localized(localized_titles, language)
        return resolve_localized(BOND_RANK_THRESHOLDS[MIN_BOND_RANK][2], language)

    def points_to_next_rank(self, points: int) -> int | None:
        """Return points remaining to the next Bond Rank, or None if already at MAX_BOND_RANK."""
        safe_points = max(MIN_AFFINITY_POINTS, int(points))
        current_rank = self.get_bond_rank(safe_points)
        if current_rank >= MAX_BOND_RANK:
            return None

        next_rank = current_rank + 1
        for rank_level, required_points, _ in BOND_RANK_THRESHOLDS:
            if rank_level == next_rank:
                return max(MIN_AFFINITY_POINTS, required_points - safe_points)
        return None

    def _required_points(self, rank_level: int) -> int:
        """Points needed to reach `rank_level` according to BOND_RANK_THRESHOLDS."""
        for level, required_points, _ in BOND_RANK_THRESHOLDS:
            if level == rank_level:
                return required_points
        return MIN_AFFINITY_POINTS

    def rank_progress(self, points: int) -> tuple[int, int]:
        """Return (points earned inside the current rank, points the rank spans) for a progress bar.

        At MAX_BOND_RANK the bar is full: both values are equal and greater than zero.
        """
        safe_points = max(MIN_AFFINITY_POINTS, int(points))
        current_rank = self.get_bond_rank(safe_points)
        if current_rank >= MAX_BOND_RANK:
            return FULL_PROGRESS_BAR
        floor_points = self._required_points(current_rank)
        ceiling_points = self._required_points(current_rank + 1)
        return safe_points - floor_points, ceiling_points - floor_points

    def newly_unlocked_bond_events(
        self,
        char_id: str,
        old_points: int,
        new_points: int,
        completed_events: Iterable[str] = (),
        available_events: Iterable[str] = (),
    ) -> list[str]:
        """Return Bond Event IDs newly unlocked when crossing rank thresholds."""
        old_rank = self.get_bond_rank(old_points)
        new_rank = self.get_bond_rank(new_points)
        if new_rank <= old_rank:
            return []

        already_known = set(completed_events) | set(available_events)
        first_rank = max(FIRST_UNLOCKABLE_BOND_RANK, old_rank + 1)
        unlocked_events: list[str] = []

        for rank_level in range(first_rank, new_rank + 1):
            event_id = f"{char_id}_bond_{rank_level}"
            if event_id not in already_known:
                unlocked_events.append(event_id)
        return unlocked_events


DEFAULT_BOND = BondService()


def get_bond_rank(points: int) -> int:
    return DEFAULT_BOND.get_bond_rank(points)


def get_bond_rank_title(rank: int, language: str | None = DEFAULT_LANGUAGE) -> str:
    return DEFAULT_BOND.get_bond_rank_title(rank, language)


def points_to_next_rank(points: int) -> int | None:
    return DEFAULT_BOND.points_to_next_rank(points)


def newly_unlocked_bond_events(
    char_id: str,
    old_points: int,
    new_points: int,
    completed_events: Iterable[str] = (),
    available_events: Iterable[str] = (),
) -> list[str]:
    return DEFAULT_BOND.newly_unlocked_bond_events(
        char_id, old_points, new_points, completed_events, available_events
    )
