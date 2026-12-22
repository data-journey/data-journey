"""Shared contracts and language constants for all interactive challenges.

Matches `openspec/specs/in-game-tech-engines/spec.md`.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

LANG_PT_BR = "pt_br"
LANG_EN = "en"
LANG_JA = "ja"
DEFAULT_LANGUAGE = LANG_PT_BR
SUPPORTED_LANGUAGES: Tuple[str, ...] = (LANG_PT_BR, LANG_EN, LANG_JA)

LANGUAGE_ALIASES: Dict[str, str] = {
    "": LANG_PT_BR,
    "pt": LANG_PT_BR,
    "pt-br": LANG_PT_BR,
    "pt_br": LANG_PT_BR,
    "portuguese": LANG_PT_BR,
    "en": LANG_EN,
    "en-us": LANG_EN,
    "en_us": LANG_EN,
    "english": LANG_EN,
    "ja": LANG_JA,
    "jp": LANG_JA,
    "ja-jp": LANG_JA,
    "japanese": LANG_JA,
}


def normalize_language(language: Optional[str]) -> str:
    """Normalize Ren'Py `_preferences.language` or locale tags into pt_br/en/ja."""
    if language is None:
        return DEFAULT_LANGUAGE
    cleaned = str(language).strip().lower()
    return LANGUAGE_ALIASES.get(cleaned, DEFAULT_LANGUAGE)


def resolve_localized(localized: Dict[str, str], language: Optional[str]) -> str:
    """Resolve a localized dictionary to the active language with safe fallback."""
    active_language = normalize_language(language)
    for candidate in (active_language, DEFAULT_LANGUAGE, LANG_EN):
        if candidate in localized:
            return localized[candidate]
    return next(iter(localized.values()), "")


@dataclass(frozen=True)
class ChallengeDefinition:
    """Immutable specification for an interactive challenge across all 3 languages."""

    challenge_id: str
    arc: int
    mentor_id: str
    mode: str
    title: Dict[str, str]
    prompt: Dict[str, str]
    hints: Dict[int, Dict[str, str]]
    dataset_refs: List[str] = field(default_factory=list)


@dataclass
class ChallengeResult:
    """Structured evaluation outcome returned by every `BaseChallengeEngine`."""

    passed: bool
    rows_preview: List[Dict[str, Any]]
    error_code: Optional[str]
    mentor_id: str
    mentor_expression: str
    feedback_message: str
    mastery_rank: Optional[str] = None
