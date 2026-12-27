"""`FilterVariant`: the content one filter challenge plugs into the shared engine."""

from dataclasses import dataclass, field
from typing import Any

from engines.challenges.backpack_filter.rules import DEFAULT_FILTER_FILE_LABEL
from engines.core.contracts import ChallengeDefinition, LocalizedText, MentorPose
from engines.core.mentors import PASS_MENTORS_YARA
from engines.data.datasets import KEY_EXPECTED_ACTION, KEY_RARITY


@dataclass(frozen=True)
class FilterVariant:
    """Content of one IF/ELIF/ELSE filter challenge (the engine logic stays the same).

    `expected_by_rarity` overrides each item's canonical `expected_action` (None keeps it),
    so a variant can change the business rule without a parallel dataset.
    """

    definition: ChallengeDefinition
    items: tuple[dict[str, Any], ...]
    starter_rules: tuple[tuple[str, str], ...]
    feedback_messages: dict[str, LocalizedText]
    expected_by_rarity: dict[str, str] | None = None
    file_label: str = DEFAULT_FILTER_FILE_LABEL
    pass_mentors: dict[str, MentorPose] = field(default_factory=lambda: PASS_MENTORS_YARA)

    def expected_action(self, item: dict[str, Any]) -> str:
        if self.expected_by_rarity is None:
            return item[KEY_EXPECTED_ACTION]
        return self.expected_by_rarity[item[KEY_RARITY]]
