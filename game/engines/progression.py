"""Pure-Python ProgressionService for Bond Ranks (0-5), Roles, and Mastery (S/A/B).

Matches `openspec/specs/progression-and-affinity/spec.md`.
"""

from collections.abc import Iterable

from engines.contracts import (
    DEFAULT_LANGUAGE,
    LANG_EN,
    LANG_JA,
    LANG_PT_BR,
    resolve_localized,
)

MIN_BOND_RANK = 0
FIRST_UNLOCKABLE_BOND_RANK = 1
MAX_BOND_RANK = 5
MIN_AFFINITY_POINTS = 0

RANK_S = "S"
RANK_A = "A"
RANK_B = "B"
NO_HINT_TIER = 0
MEDIUM_HINT_TIERS: tuple[int, ...] = (1, 2)

ROLE_ASPIRANTE_ZERO = "aspirante_zero"
ROLE_PRE_SELECIONADO = "pre_selecionado"
ROLE_CANDIDATO_PREPARADO = "candidato_preparado"
ROLE_ESTAGIARIO_SOBREVIVENTE = "estagiario_sobrevivente"
ROLE_ESTAGIARIO_DESTAQUE = "estagiario_destaque"
ROLE_EFETIVADO_JUNIOR = "efetivado_junior"

KEY_RANK = "rank"
KEY_AFFINITY_AWARDED = "affinity_awarded"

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

PLAYER_ROLES: dict[str, dict[str, str]] = {
    ROLE_ASPIRANTE_ZERO: {
        LANG_PT_BR: "Aspirante Zero",
        LANG_EN: "Zero-Exp Applicant",
        LANG_JA: "未経験チャレンジャー",
    },
    ROLE_PRE_SELECIONADO: {
        LANG_PT_BR: "Pré-Selecionado (Lógica Aprovada)",
        LANG_EN: "Shortlisted (Logic Passed)",
        LANG_JA: "一次選考突破（ロジック合格）",
    },
    ROLE_CANDIDATO_PREPARADO: {
        LANG_PT_BR: "Candidato Preparado",
        LANG_EN: "Ready Candidate",
        LANG_JA: "準備万端の候補生",
    },
    ROLE_ESTAGIARIO_SOBREVIVENTE: {
        LANG_PT_BR: "Estagiário Sobrevivente",
        LANG_EN: "Surviving Intern",
        LANG_JA: "生き残りインターン",
    },
    ROLE_ESTAGIARIO_DESTAQUE: {
        LANG_PT_BR: "Estagiário Destaque",
        LANG_EN: "Standout Intern",
        LANG_JA: "エースインターン",
    },
    ROLE_EFETIVADO_JUNIOR: {
        LANG_PT_BR: "Efetivado Júnior",
        LANG_EN: "Junior Data Engineer",
        LANG_JA: "ジュニアデータエンジニア（正社員）",
    },
}

MASTERY_ORDER: dict[str, int] = {RANK_B: 1, RANK_A: 2, RANK_S: 3}
MASTERY_AFFINITY_CAP: dict[str, int] = {RANK_B: 1, RANK_A: 2, RANK_S: 2}
FULL_PROGRESS_BAR: tuple[int, int] = (1, 1)


class ProgressionService:
    """Stateless domain service operating on simple save-safe Ren'Py dicts/lists."""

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

    def get_role_title(self, role_id: str, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Return the localized display title for a player career role ID."""
        localized_titles = PLAYER_ROLES.get(role_id, PLAYER_ROLES[ROLE_ASPIRANTE_ZERO])
        return resolve_localized(localized_titles, language)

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

    def max_challenge_affinity(self) -> int:
        """Highest affinity a single challenge can ever award (anti-farm cap shown in the UI)."""
        return max(MASTERY_AFFINITY_CAP.values())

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
        mentors = [m for m in mentor_ids if m]
        safe_delta = max(0, int(affinity_delta))
        if not mentors or safe_delta == 0:
            return {}

        start_index = max(0, int(previous_awarded))
        grants: dict[str, int] = {}
        for step in range(safe_delta):
            target = mentors[(start_index + step) % len(mentors)]
            grants[target] = grants.get(target, 0) + 1
        return grants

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
        safe_tier = max(NO_HINT_TIER, int(max_hint_tier))
        if safe_tier == NO_HINT_TIER:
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


DEFAULT_PROGRESSION = ProgressionService()


def get_bond_rank(points: int) -> int:
    return DEFAULT_PROGRESSION.get_bond_rank(points)


def get_bond_rank_title(rank: int, language: str | None = DEFAULT_LANGUAGE) -> str:
    return DEFAULT_PROGRESSION.get_bond_rank_title(rank, language)


def get_role_title(role_id: str, language: str | None = DEFAULT_LANGUAGE) -> str:
    return DEFAULT_PROGRESSION.get_role_title(role_id, language)


def points_to_next_rank(points: int) -> int | None:
    return DEFAULT_PROGRESSION.points_to_next_rank(points)


def newly_unlocked_bond_events(
    char_id: str,
    old_points: int,
    new_points: int,
    completed_events: Iterable[str] = (),
    available_events: Iterable[str] = (),
) -> list[str]:
    return DEFAULT_PROGRESSION.newly_unlocked_bond_events(
        char_id, old_points, new_points, completed_events, available_events
    )


def compute_mastery_rank(
    max_hint_tier: int,
    failed_attempts: int = 0,
    max_failed_tests_for_s: int | None = None,
) -> str:
    return DEFAULT_PROGRESSION.compute_mastery_rank(max_hint_tier, failed_attempts, max_failed_tests_for_s)


def apply_challenge_mastery(
    challenge_mastery: dict[str, dict[str, object]],
    challenge_id: str,
    max_hint_tier: int,
    failed_attempts: int = 0,
    max_failed_tests_for_s: int | None = None,
) -> tuple[str, int, dict[str, object]]:
    return DEFAULT_PROGRESSION.apply_challenge_mastery(
        challenge_mastery, challenge_id, max_hint_tier, failed_attempts, max_failed_tests_for_s
    )


def combine_mastery_ranks(ranks: Iterable[str]) -> str:
    return DEFAULT_PROGRESSION.combine_mastery_ranks(ranks)
