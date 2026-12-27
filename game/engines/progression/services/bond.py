"""Bond Ranks (0-5): affinity points -> rank, titles, progress bar and Bond Events unlocked.

Stateless; works on the save-safe `affinity_points` ints. Matches `openspec/specs/progression-and-affinity/spec.md`.
"""

from bisect import bisect_right
from collections.abc import Iterable

from engines.core.contracts import DEFAULT_LANGUAGE, LANG_EN, LANG_JA, LANG_PT_BR, LocalizedText, resolve_localized

MIN_BOND_RANK = 0
FIRST_UNLOCKABLE_BOND_RANK = 1
MAX_BOND_RANK = 5
MIN_AFFINITY_POINTS = 0

# Bond Event ids match the `.rpy` labels: "<char_id>_bond_<rank>" (e.g. "yara_bond_1").
BOND_EVENT_ID_TEMPLATE = "{char_id}_bond_{rank}"

# Index = Bond Rank (0..5): points needed to reach it and its title.
BOND_RANK_REQUIRED_POINTS: tuple[int, ...] = (0, 2, 6, 11, 17, 24)
BOND_RANK_TITLES: tuple[LocalizedText, ...] = (
    {LANG_PT_BR: "Desconhecido / Novato", LANG_EN: "Stranger / Newcomer", LANG_JA: "初対面 / 新人"},
    {LANG_PT_BR: "Colega de Escritório", LANG_EN: "Office Teammate", LANG_JA: "オフィスの同僚"},
    {LANG_PT_BR: "Parceiro de Bugs", LANG_EN: "Bug-Hunting Partner", LANG_JA: "バグ退治の相棒"},
    {LANG_PT_BR: "Confiança em Produção", LANG_EN: "Trusted in Production", LANG_JA: "本番を任せられる仲"},
    {LANG_PT_BR: "Quase Mais que Colegas", LANG_EN: "More Than Coworkers", LANG_JA: "同僚以上、恋人未満"},
    {LANG_PT_BR: "Vínculo Máximo (SSR Bond)", LANG_EN: "Max Bond (SSR Bond)", LANG_JA: "最大絆 (SSR Bond)"},
)

FULL_PROGRESS_BAR: tuple[int, int] = (1, 1)


def _safe_points(points: int) -> int:
    return max(MIN_AFFINITY_POINTS, int(points))


class BondService:
    """Everything about the relationship rank with one mentor (no challenge or reward rules here)."""

    def get_bond_rank(self, points: int) -> int:
        """Compute the Bond Rank [0..5] corresponding to accumulated affinity points."""
        return bisect_right(BOND_RANK_REQUIRED_POINTS, _safe_points(points)) - 1

    def get_bond_rank_title(self, rank: int, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Return the localized display title for a Bond Rank [0..5] (unknown ranks show rank 0)."""
        is_known_rank = MIN_BOND_RANK <= rank <= MAX_BOND_RANK
        return resolve_localized(BOND_RANK_TITLES[rank if is_known_rank else MIN_BOND_RANK], language)

    def add_points(self, points: int, delta: int) -> int:
        """Affinity after a gain or loss; it never drops below zero."""
        return _safe_points(points + delta)

    def points_to_next_rank(self, points: int) -> int | None:
        """Return points remaining to the next Bond Rank, or None if already at MAX_BOND_RANK."""
        safe_points = _safe_points(points)
        current_rank = self.get_bond_rank(safe_points)
        if current_rank >= MAX_BOND_RANK:
            return None
        return BOND_RANK_REQUIRED_POINTS[current_rank + 1] - safe_points

    def rank_progress(self, points: int) -> tuple[int, int]:
        """Return (points earned inside the current rank, points the rank spans) for a progress bar.

        At MAX_BOND_RANK the bar is full: both values are equal and greater than zero.
        """
        safe_points = _safe_points(points)
        current_rank = self.get_bond_rank(safe_points)
        if current_rank >= MAX_BOND_RANK:
            return FULL_PROGRESS_BAR
        floor_points = BOND_RANK_REQUIRED_POINTS[current_rank]
        ceiling_points = BOND_RANK_REQUIRED_POINTS[current_rank + 1]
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
        unlocked_ranks = range(first_rank, new_rank + 1)
        event_ids = (BOND_EVENT_ID_TEMPLATE.format(char_id=char_id, rank=rank) for rank in unlocked_ranks)
        return [event_id for event_id in event_ids if event_id not in already_known]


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
    return DEFAULT_BOND.newly_unlocked_bond_events(char_id, old_points, new_points, completed_events, available_events)
