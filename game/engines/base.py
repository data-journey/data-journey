"""Abstract base interface and central registry for all Data Journey engines.

Every technical arc (Arc 0 Logic Blocks -> Arc 6 PySpark) implements
`BaseChallengeEngine` and registers itself in `ChallengeRegistry`, keeping UI
screens thin and avoiding monolithic if/elif dispatch scripts.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from engines.contracts import (
    DEFAULT_LANGUAGE,
    ChallengeDefinition,
    ChallengeResult,
    resolve_localized,
)

MIN_HINT_TIER = 1
MAX_HINT_TIER = 3


class BaseChallengeEngine(ABC):
    """Common interface implemented by every in-game technical challenge engine."""

    @property
    @abstractmethod
    def definition(self) -> ChallengeDefinition:
        """Return immutable challenge metadata, prompt, hints, and dataset refs."""

    @property
    def challenge_id(self) -> str:
        return self.definition.challenge_id

    @abstractmethod
    def default_submission(self) -> Any:
        """Return the initial player workspace draft for this challenge."""

    @abstractmethod
    def evaluate(
        self,
        submission: Any,
        language: Optional[str] = DEFAULT_LANGUAGE,
        max_hint_tier: int = 0,
    ) -> ChallengeResult:
        """Validate a player submission and return structured localized feedback."""

    def get_title(self, language: Optional[str] = DEFAULT_LANGUAGE) -> str:
        """Return the localized challenge title."""
        return resolve_localized(self.definition.title, language)

    def get_prompt(self, language: Optional[str] = DEFAULT_LANGUAGE) -> str:
        """Return the localized challenge instructions."""
        return resolve_localized(self.definition.prompt, language)

    def get_hint(self, tier: int, language: Optional[str] = DEFAULT_LANGUAGE) -> str:
        """Return the localized progressive hint clamped to [MIN_HINT_TIER, MAX_HINT_TIER]."""
        clamped_tier = min(MAX_HINT_TIER, max(MIN_HINT_TIER, int(tier)))
        return resolve_localized(self.definition.hints[clamped_tier], language)


class ChallengeRegistry:
    """Registry mapping stable `challenge_id` keys to engine instances."""

    def __init__(self) -> None:
        self._engines: Dict[str, BaseChallengeEngine] = {}

    def register(self, engine: BaseChallengeEngine) -> None:
        """Register a new challenge engine, rejecting duplicate challenge IDs."""
        challenge_id = engine.challenge_id
        if challenge_id in self._engines:
            raise ValueError("Challenge already registered: {}".format(challenge_id))
        self._engines[challenge_id] = engine

    def get(self, challenge_id: str) -> BaseChallengeEngine:
        """Look up a registered challenge engine by its stable ID."""
        if challenge_id not in self._engines:
            raise KeyError("Unknown challenge_id: {}".format(challenge_id))
        return self._engines[challenge_id]

    def has(self, challenge_id: str) -> bool:
        return challenge_id in self._engines

    def list_ids(self) -> List[str]:
        return list(self._engines.keys())

    def list_all(self) -> List[BaseChallengeEngine]:
        return list(self._engines.values())
