"""What the chapter end card shows about Mastery: one line per challenge, replay target and tip.

The screen rebuilds the summary on every render from the live `challenge_mastery`, so a replay
opened from the card updates it. Everything here is primitive and frozen: it may be pickled in
a save made from the card.
"""

from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any

from engines.core.base import ChallengeRegistry
from engines.core.contracts import DEFAULT_LANGUAGE, resolve_localized
from engines.progression.services.mastery import DEFAULT_MASTERY, KEY_RANK, MASTERY_ORDER, RANK_A, RANK_B, RANK_S
from engines.screenplay.ui_labels import (
    CHALLENGE_SHORT_NAMES,
    CHAPTER_TIP_ALL_S,
    CHAPTER_TIP_ALMOST_S,
    CHAPTER_TIP_RANK_ONLY,
    CHAPTER_TIP_WITH_AFFINITY,
    REPLAY_CHALLENGE,
)

NO_POINTS = 0


@dataclass(frozen=True)
class ChallengeLine:
    """One challenge of the chapter and the best rank the save has in it."""

    challenge_id: str
    name: str
    rank: str


@dataclass(frozen=True)
class ChapterSummary:
    """Mastery of one chapter, ready to display in one language.

    `replay_target` and `replay_label` are None when every challenge is Rank S: nothing to replay for.
    """

    lines: tuple[ChallengeLine, ...]
    rank: str
    affinity_challenge_ids: tuple[str, ...]
    replay_target: str | None
    replay_label: str | None
    tip: str


def _challenge_name(registry: ChallengeRegistry, challenge_id: str, language: str | None) -> str:
    if challenge_id in CHALLENGE_SHORT_NAMES:
        return resolve_localized(CHALLENGE_SHORT_NAMES[challenge_id], language)
    if registry.has(challenge_id):
        return registry.get(challenge_id).get_title(language)
    return challenge_id


def _saved_rank(challenge_mastery: dict[str, dict[str, Any]], challenge_id: str) -> str:
    """Best rank in the save; no record or an unknown rank counts as B."""
    rank = challenge_mastery.get(challenge_id, {}).get(KEY_RANK)
    return rank if rank in MASTERY_ORDER else RANK_B


def _chapter_tip(rank: str, remaining_affinity: int, language: str | None) -> str:
    if rank == RANK_S:
        return resolve_localized(CHAPTER_TIP_ALL_S, language)
    if rank == RANK_A:
        return resolve_localized(CHAPTER_TIP_ALMOST_S, language)
    if remaining_affinity > NO_POINTS:
        return resolve_localized(CHAPTER_TIP_WITH_AFFINITY, language).format(points=remaining_affinity)
    return resolve_localized(CHAPTER_TIP_RANK_ONLY, language)


def build_chapter_summary(
    registry: ChallengeRegistry,
    challenge_ids: Iterable[str],
    challenge_mastery: dict[str, dict[str, Any]],
    language: str | None = DEFAULT_LANGUAGE,
) -> ChapterSummary:
    """Summarize `challenge_ids` (in chapter order) from the save's `challenge_mastery`."""
    ids = tuple(challenge_ids)
    lines = tuple(
        ChallengeLine(
            challenge_id=challenge_id,
            name=_challenge_name(registry, challenge_id, language),
            rank=_saved_rank(challenge_mastery, challenge_id),
        )
        for challenge_id in ids
    )
    rank = DEFAULT_MASTERY.combine_mastery_ranks(entry.rank for entry in lines)
    affinity_ids = tuple(challenge_id for challenge_id in ids if registry.awards_affinity(challenge_id))
    replay_target = DEFAULT_MASTERY.next_replay_target(challenge_mastery, ids)
    replay_label = None
    if replay_target is not None:
        replay_name = _challenge_name(registry, replay_target, language)
        replay_label = resolve_localized(REPLAY_CHALLENGE, language).format(name=replay_name)
    remaining_affinity = DEFAULT_MASTERY.remaining_chapter_affinity(challenge_mastery, affinity_ids)
    return ChapterSummary(
        lines=lines,
        rank=rank,
        affinity_challenge_ids=affinity_ids,
        replay_target=replay_target,
        replay_label=replay_label,
        tip=_chapter_tip(rank, remaining_affinity, language),
    )
