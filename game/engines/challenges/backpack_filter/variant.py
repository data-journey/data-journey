"""`FilterVariant`: the content one filter challenge plugs into the shared engine."""

from dataclasses import dataclass
from typing import Any

from engines.core.contracts import (
    ChallengeDefinition,
)


@dataclass(frozen=True)
class FilterVariant:
    """Content of one IF/ELIF/ELSE filter challenge (the engine logic stays the same).

    `expected_by_rarity` overrides each item's canonical `expected_action` (None keeps it),
    so a variant can change the business rule without a parallel dataset.
    """

    definition: ChallengeDefinition
    items: tuple[dict[str, Any], ...]
    starter_rules: tuple[tuple[str, str], ...]
    feedback_messages: dict[str, dict[str, str]]
    pretest_message: dict[str, str]
    expected_by_rarity: dict[str, str] | None = None

    def expected_action(self, item: dict[str, Any]) -> str:
        if self.expected_by_rarity is None:
            return item["expected_action"]
        return self.expected_by_rarity[item["rarity"]]
