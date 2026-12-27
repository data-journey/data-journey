"""Mission Card: everything the player needs before the first test, in one read-only view.

The fixed texts (situation, concept, example, controls) come from the screenplay through
`ChallengeDefinition.briefing`; the backpack table and the right answer come from the engine,
so the card can never disagree with what the tests check.
"""

from collections.abc import Collection, Iterable
from dataclasses import dataclass
from typing import TYPE_CHECKING

from engines.core.contracts import DEFAULT_LANGUAGE, LocalizedText, resolve_localized
from engines.data.datasets import KEY_ITEM_NAME, KEY_RARITY, KEY_SELL_GOLD
from engines.screenplay.ui_labels import RANK_RULE_NO_LIMIT, RANK_RULE_WITH_LIMIT

if TYPE_CHECKING:
    from engines.core.base import BaseChallengeEngine

NO_EXPECTED_COLUMN = ""


@dataclass(frozen=True)
class BriefingColumn:
    """The card's "expected" column: its header and one value per item, in `engine.items` order."""

    header: LocalizedText
    values: tuple[str, ...]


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
    # Default so that cards cached inside older saves still load.
    rank_rule: str = ""

    @property
    def has_expected_column(self) -> bool:
        return bool(self.expected_header)


def describe_rank_rule(max_failed_tests_for_s: int | None, language: str | None = DEFAULT_LANGUAGE) -> str:
    """How each Mastery rank is earned, in the player's words (same rule as `MasteryService`)."""
    if max_failed_tests_for_s is None:
        return resolve_localized(RANK_RULE_NO_LIMIT, language)
    return resolve_localized(RANK_RULE_WITH_LIMIT, language).format(limit=max_failed_tests_for_s)


def build_mission_briefing(engine: "BaseChallengeEngine", language: str | None = DEFAULT_LANGUAGE) -> MissionBriefing:
    """Mission Card of `engine`'s challenge. Raises ValueError when the challenge has no briefing."""
    definition = engine.definition
    briefing = definition.briefing
    if briefing is None:
        raise ValueError(f"Challenge without a Mission Card: {definition.challenge_id}")
    column = engine.briefing_column(language)
    if column is None:
        header = NO_EXPECTED_COLUMN
        expectations = (NO_EXPECTED_COLUMN,) * len(engine.items)
    else:
        header = resolve_localized(column.header, language)
        expectations = column.values
    rows = tuple(
        BriefingItemRow(
            item_name=item[KEY_ITEM_NAME],
            rarity=item[KEY_RARITY],
            sell_gold=item[KEY_SELL_GOLD],
            expected=expected,
        )
        for item, expected in zip(engine.items, expectations, strict=True)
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
        expected_header=header,
        rows=rows,
        expected_lines=engine.expected_lines(language),
        rank_rule=describe_rank_rule(definition.max_failed_tests_for_s, language),
    )


def should_auto_open(challenge_id: str, seen_challenge_ids: Collection[str]) -> bool:
    """The card opens by itself only the first time a challenge is entered."""
    return challenge_id not in seen_challenge_ids


def with_seen(seen_challenge_ids: Iterable[str], challenge_id: str) -> list[str]:
    """A new list with `challenge_id` added once.

    A new list (never an in-place append) so that Ren'Py notices the change, also on `persistent`.
    """
    seen = list(seen_challenge_ids)
    if challenge_id not in seen:
        seen.append(challenge_id)
    return seen
