"""Abstract base interface and central registry for all Data Journey engines.

Every technical arc (Arc 0 Logic Blocks -> Arc 6 PySpark) implements
`BaseChallengeEngine` and registers itself in `ChallengeRegistry`, keeping UI
screens thin and avoiding monolithic if/elif dispatch scripts.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any

from engines.core.contracts import (
    DEFAULT_LANGUAGE,
    MAX_HINT_TIER,
    MIN_HINT_TIER,
    NO_HINT,
    ChallengeDefinition,
    ChallengeResult,
    LocalizedText,
    MentorPose,
    ResultRow,
    resolve_localized,
)
from engines.progression.services.mastery import compute_mastery_rank, pass_feedback_key

if TYPE_CHECKING:
    from engines.core.mission_briefing import BriefingColumn


class BaseChallengeEngine(ABC):
    """Common interface implemented by every in-game technical challenge engine.

    Plain attributes (fixed for the engine's life), set in `__init__` or as class attributes:
    - `definition`: the challenge's immutable specification;
    - `feedback_messages`: error code / pass key -> localized line (from the screenplay);
    - `error_mentors`: error code -> pose of the mentor who reacts (every error needs one);
    - `pass_mentors`: pass key -> pose of the mentor who celebrates.

    Properties are only for values derived from state that changes.
    """

    definition: ChallengeDefinition
    feedback_messages: dict[str, LocalizedText]
    error_mentors: dict[str, MentorPose]
    pass_mentors: dict[str, MentorPose]

    @abstractmethod
    def default_submission(self) -> Any:
        """Return the initial player workspace draft for this challenge."""

    @abstractmethod
    def evaluate(
        self,
        submission: Any,
        language: str | None = DEFAULT_LANGUAGE,
        max_hint_tier: int = NO_HINT,
    ) -> ChallengeResult:
        """Validate a player submission and return structured localized feedback."""

    def pending_rows(self) -> list[ResultRow]:
        """Rows shown before the first test (expected values, no result yet); default: none."""
        return []

    def get_title(self, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Return the localized challenge title."""
        return resolve_localized(self.definition.title, language)

    def get_prompt(self, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Return the localized challenge instructions."""
        return resolve_localized(self.definition.prompt, language)

    # Mission Card hooks: what the backpack table shows before the first test ------------
    def briefing_column(self, language: str | None = DEFAULT_LANGUAGE) -> "BriefingColumn | None":
        """The card's "expected" column (header + one value per item), or None when it has none."""
        return None

    def expected_lines(self, language: str | None = DEFAULT_LANGUAGE) -> tuple[str, ...]:
        """Right answer in words, one line each (ex.: "sell_total(items) → 35")."""
        return ()

    def get_hint(self, tier: int, language: str | None = DEFAULT_LANGUAGE) -> str:
        """Return the localized progressive hint clamped to [MIN_HINT_TIER, MAX_HINT_TIER]."""
        clamped_tier = min(MAX_HINT_TIER, max(MIN_HINT_TIER, int(tier)))
        return resolve_localized(self.definition.hints[clamped_tier], language)

    # Result builders shared by every engine -------------------------------------------
    def _failure(self, error_code: str, rows: list[ResultRow], language: str) -> ChallengeResult:
        """Failed test: the mentor of `error_code` reacts with its line (KeyError if a table misses it)."""
        mentor_id, expression = self.error_mentors[error_code]
        return ChallengeResult(
            passed=False,
            rows_preview=rows,
            error_code=error_code,
            mentor_id=mentor_id,
            mentor_expression=expression,
            feedback_message=resolve_localized(self.feedback_messages[error_code], language),
            feedback_texts=self.feedback_messages[error_code],
        )

    def _success(self, rows: list[ResultRow], max_hint_tier: int, language: str) -> ChallengeResult:
        """Passed test: the hint-based rank picks the pass line and who celebrates.

        The Session refines the rank with the failed tests (`max_failed_tests_for_s`).
        """
        mastery_rank = compute_mastery_rank(max_hint_tier)
        feedback_key = pass_feedback_key(mastery_rank)
        mentor_id, expression = self.pass_mentors[feedback_key]
        return ChallengeResult(
            passed=True,
            rows_preview=rows,
            error_code=None,
            mentor_id=mentor_id,
            mentor_expression=expression,
            feedback_message=resolve_localized(self.feedback_messages[feedback_key], language),
            mastery_rank=mastery_rank,
            feedback_texts=self.feedback_messages[feedback_key],
        )


class ChallengeRegistry:
    """Registry mapping stable `challenge_id` keys to engine instances."""

    def __init__(self) -> None:
        self._engines: dict[str, BaseChallengeEngine] = {}

    def register(self, engine: BaseChallengeEngine) -> None:
        """Register a new challenge engine, rejecting duplicate challenge IDs."""
        challenge_id = engine.definition.challenge_id
        if challenge_id in self._engines:
            raise ValueError(f"Challenge already registered: {challenge_id}")
        self._engines[challenge_id] = engine

    def get(self, challenge_id: str) -> BaseChallengeEngine:
        """Look up a registered challenge engine by its stable ID."""
        if challenge_id not in self._engines:
            raise KeyError(f"Unknown challenge_id: {challenge_id}")
        return self._engines[challenge_id]

    def has(self, challenge_id: str) -> bool:
        return challenge_id in self._engines

    def awards_affinity(self, challenge_id: str) -> bool:
        """Whether the story pays affinity for this challenge (unknown ids, e.g. from old saves, count as paying)."""
        return not self.has(challenge_id) or self.get(challenge_id).definition.awards_affinity

    def list_ids(self) -> list[str]:
        return list(self._engines.keys())

    def list_all(self) -> list[BaseChallengeEngine]:
        return list(self._engines.values())
