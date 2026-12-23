"""Mission Card: everything the player needs before the first test, in one read-only view.

The fixed texts (situation, concept, example, controls) come from the screenplay through
`ChallengeDefinition.briefing`; the backpack table and the right answer come from the engine,
so the card can never disagree with what the tests check.
"""

from collections.abc import Iterable
from dataclasses import dataclass
from typing import TYPE_CHECKING

from engines.core.contracts import DEFAULT_LANGUAGE, resolve_localized
from engines.data.datasets import KEY_ITEM_NAME, KEY_RARITY, KEY_SELL_GOLD

if TYPE_CHECKING:
    from engines.core.base import BaseChallengeEngine

NO_EXPECTED_COLUMN = ""


@dataclass(frozen=True)
class BriefingItemRow:
    """One backpack item as the card's table shows it (`expected` is "" when there is no column)."""

    item_name: str
    rarity: str
    sell_gold: int
    expected: str


@dataclass(frozen=True)
class MissionBriefing:
    """The Mission Card resolved in one language."""

    challenge_id: str
    mentor_id: str
    title: str
    situation: str
    concept: str
    example: str
    controls: str
    note_id: str | None
    expected_header: str
    rows: tuple[BriefingItemRow, ...]
    expected_lines: tuple[str, ...]

    @property
    def has_expected_column(self) -> bool:
        return bool(self.expected_header)


def build_mission_briefing(engine: "BaseChallengeEngine", language: str | None = DEFAULT_LANGUAGE) -> MissionBriefing:
    """Mission Card of `engine`'s challenge. Raises ValueError when the challenge has no briefing."""
    definition = engine.definition
    briefing = definition.briefing
    if briefing is None:
        raise ValueError(f"Challenge without a Mission Card: {definition.challenge_id}")
    header = engine.briefing_expected_header
    expectations = engine.briefing_expectations(language)
    rows = tuple(
        BriefingItemRow(
            item_name=item[KEY_ITEM_NAME],
            rarity=item[KEY_RARITY],
            sell_gold=item[KEY_SELL_GOLD],
            expected=expectations[index] if expectations else NO_EXPECTED_COLUMN,
        )
        for index, item in enumerate(engine.items)
    )
    return MissionBriefing(
        challenge_id=definition.challenge_id,
        mentor_id=definition.mentor_id,
        title=resolve_localized(definition.title, language),
        situation=resolve_localized(briefing.situation, language),
        concept=resolve_localized(briefing.concept, language),
        example=briefing.example,
        controls=resolve_localized(briefing.controls, language),
        note_id=briefing.note_id,
        expected_header=resolve_localized(header, language) if header is not None else NO_EXPECTED_COLUMN,
        rows=rows,
        expected_lines=engine.expected_lines(language),
    )


def should_auto_open(challenge_id: str, seen_challenge_ids: Iterable[str]) -> bool:
    """The card opens by itself only the first time a challenge is entered."""
    return challenge_id not in set(seen_challenge_ids)
