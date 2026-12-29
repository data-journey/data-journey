"""Shared contracts and language constants for all interactive challenges.

Matches `openspec/specs/in-game-tech-engines/spec.md`.
"""

from dataclasses import dataclass, field
from typing import Any

LocalizedText = dict[str, str]
"""Text in every UI language: {LANG_PT_BR: ..., LANG_EN: ..., LANG_JA: ...}."""

MentorPose = tuple[str, str]
"""(mentor_id, sprite expression) shown in the mentor card."""

WalkthroughSteps = tuple[tuple[str | None, LocalizedText], ...]
"""Lia's walkthrough: (slot/line id to highlight or None, localized text) per step."""

LANG_PT_BR = "pt_br"
LANG_EN = "en"
LANG_JA = "ja"
DEFAULT_LANGUAGE = LANG_PT_BR
SUPPORTED_LANGUAGES: tuple[str, ...] = (LANG_PT_BR, LANG_EN, LANG_JA)

# Challenge modes: each mode has exactly one Notebook screen (see `engines.registry`).
MODE_LOGIC_BLOCKS = "logic_blocks"
MODE_LOOP_BLOCKS = "loop_blocks"
MODE_CODE_FIX = "code_fix"
MODE_TYPED_PIECE = "typed_piece"

# Result row status and row feedback animation tags shared by every challenge screen.
STATUS_PASS = "PASS"
STATUS_FAIL = "FAIL"
STATUS_PENDING = "PENDING"
STATUS_SKIPPED = "SKIPPED"

ROW_ANIM_NONE = "none"
ROW_ANIM_PASS = "pass"
ROW_ANIM_FAIL = "fail"
ROW_ANIM_SSR_TRASH = "ssr_trash"

# Shown in a result cell before the first test.
PENDING_MARK = "—"

NOT_IN_SEQUENCE = 0

# Progressive hint tiers: 0 = no hint seen, 1 = concept, 2 = scaffold, 3 = cheat sheet.
NO_HINT = 0
MIN_HINT_TIER = 1
MAX_HINT_TIER = 3

LANGUAGE_ALIASES: dict[str, str] = {
    "": LANG_PT_BR,
    "pt": LANG_PT_BR,
    "pt-br": LANG_PT_BR,
    LANG_PT_BR: LANG_PT_BR,
    "portuguese": LANG_PT_BR,
    LANG_EN: LANG_EN,
    "en-us": LANG_EN,
    "en_us": LANG_EN,
    "english": LANG_EN,
    LANG_JA: LANG_JA,
    "jp": LANG_JA,
    "ja-jp": LANG_JA,
    "japanese": LANG_JA,
}


def normalize_language(language: str | None) -> str:
    """Normalize Ren'Py `_preferences.language` or locale tags into pt_br/en/ja."""
    if language is None:
        return DEFAULT_LANGUAGE
    cleaned = str(language).strip().lower()
    return LANGUAGE_ALIASES.get(cleaned, DEFAULT_LANGUAGE)


def resolve_localized(localized: LocalizedText, language: str | None) -> str:
    """Resolve a localized dictionary to the active language with safe fallback."""
    active_language = normalize_language(language)
    for candidate in (active_language, DEFAULT_LANGUAGE, LANG_EN):
        if candidate in localized:
            return localized[candidate]
    return next(iter(localized.values()), "")


@dataclass(frozen=True)
class ChallengeBriefing:
    """Fixed texts of a challenge's Mission Card (the data and the expected result come from the engine).

    `situation` is said by the challenge's mentor; `example` is code, the same in every language;
    `note_id` is the Notebook note that teaches the concept (required; None only when there is none yet).
    """

    situation: LocalizedText
    concept: LocalizedText
    example: str
    controls: LocalizedText
    note_id: str | None


# Hour on the taskbar when the scene does not name one
DEFAULT_CLOCK = "14:20"


@dataclass(frozen=True)
class ChallengeDefinition:
    """Immutable specification for an interactive challenge across all 3 languages.

    `pretest_mentor` + `pretest_message` fill the mentor card before the first test.
    `clock` is the hour of the scene, shown stopped on the taskbar.
    """

    challenge_id: str
    arc: int
    mentor_id: str
    mode: str
    title: LocalizedText
    prompt: LocalizedText
    hints: dict[int, LocalizedText]
    pretest_mentor: MentorPose
    pretest_message: LocalizedText
    dataset_refs: list[str] = field(default_factory=list)
    reward_mentors: tuple[str, ...] = ()
    awards_affinity: bool = True
    sequence_index: int = NOT_IN_SEQUENCE
    sequence_total: int = NOT_IN_SEQUENCE
    max_failed_tests_for_s: int | None = None
    walkthrough: WalkthroughSteps = ()
    briefing: ChallengeBriefing | None = None
    clock: str = DEFAULT_CLOCK

    @property
    def effective_reward_mentors(self) -> tuple[str, ...]:
        """Mentors who share the challenge's affinity reward (defaults to primary mentor; none if no affinity)."""
        if not self.awards_affinity:
            return ()
        if self.reward_mentors:
            return self.reward_mentors
        return (self.mentor_id,)


@dataclass(frozen=True, kw_only=True)
class ResultRow:
    """One row of a challenge's result table; every challenge extends it with its own columns.

    `fail_anim` is the ATL tag played when the row fails (a sold SSR plays the trash animation).
    Rows go into saves inside `ChallengeResult`: keep fields primitive.
    """

    status: str
    fail_anim: str = ROW_ANIM_FAIL


@dataclass
class ChallengeResult:
    """Structured evaluation outcome returned by every `BaseChallengeEngine`."""

    passed: bool
    rows_preview: list[ResultRow]
    error_code: str | None
    mentor_id: str
    mentor_expression: str
    feedback_message: str
    mastery_rank: str | None = None
    # Every language of the reaction: the card resolves it on display, so switching language
    # (or loading the save in another one) never leaves the line in the old language.
    feedback_texts: LocalizedText | None = None


PAYLOAD_CHALLENGE_ID = "challenge_id"
PAYLOAD_PASSED = "passed"
PAYLOAD_MASTERY_RANK = "mastery_rank"
PAYLOAD_MAX_HINT_TIER = "max_hint_tier"
PAYLOAD_ATTEMPTS = "attempts"
PAYLOAD_FAILED_ATTEMPTS = "failed_attempts"
PAYLOAD_IS_REPLAY = "is_replay"


def _read_non_negative_int(payload: Any, key: str) -> int:
    """Read `payload[key]` as an int >= 0, tolerating missing keys and bad types."""
    if not isinstance(payload, dict):
        return 0
    try:
        return max(0, int(payload.get(key, 0)))
    except (TypeError, ValueError):
        return 0


def read_max_hint_tier(payload: Any) -> int:
    """Highest hint tier used, read defensively from a challenge completion payload."""
    return _read_non_negative_int(payload, PAYLOAD_MAX_HINT_TIER)


def read_failed_attempts(payload: Any) -> int:
    """Number of test runs that failed before success, read defensively from a payload."""
    return _read_non_negative_int(payload, PAYLOAD_FAILED_ATTEMPTS)
