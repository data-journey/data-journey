"""Building blocks of the screenplay: one line = one text in PT-BR, EN and JA.

- `say(MENTOR_LIA, ...)` is a spoken line: it names the speaker for whoever reads the script. The chat
  panel already shows the mentor's name, so the text never repeats it.
- `line(...)` is a text with no speaker (titles, prompts, feedback whose mentor comes from the
  challenge's ERROR_MENTOR_DISPATCH).
- `walkthrough(step(...), ...)` keeps Lia's steps in order; the panel shows "PASSO N/M" by position.

They all return the plain `{lang: text}` dicts (and `(focus, text)` tuples) the engines already use.
"""

from dataclasses import dataclass, field

from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, ChallengeBriefing, LocalizedText, WalkthroughSteps
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA

SPEAKER_NAMES: dict[str, LocalizedText] = {
    MENTOR_LIA: {LANG_PT_BR: "Lia", LANG_EN: "Lia", LANG_JA: "リア"},
    MENTOR_YARA: {LANG_PT_BR: "Yara", LANG_EN: "Yara", LANG_JA: "ヤラ"},
}


def line(*, pt_br: str, en: str, ja: str) -> LocalizedText:
    """A text with no speaker tag, in the 3 game languages."""
    return {LANG_PT_BR: pt_br, LANG_EN: en, LANG_JA: ja}


def say(speaker: str, *, pt_br: str, en: str, ja: str) -> LocalizedText:
    """A spoken line. The speaker is checked, not written in the text: unknown speakers raise KeyError."""
    if speaker not in SPEAKER_NAMES:
        raise KeyError(speaker)
    return line(pt_br=pt_br, en=en, ja=ja)


@dataclass(frozen=True)
class Step:
    """One step of Lia's walkthrough: the highlighted slot/line id (or None) and the idea."""

    focus: str | None
    text: LocalizedText


def step(focus: str | None = None, *, pt_br: str, en: str, ja: str) -> Step:
    """Write one walkthrough step: only the idea, with no speaker or number."""
    return Step(focus=focus, text=line(pt_br=pt_br, en=en, ja=ja))


def walkthrough(*steps: Step) -> WalkthroughSteps:
    """The steps in reading order, as the `(focus, text)` tuples the engines use."""
    return tuple((current.focus, current.text) for current in steps)


def briefing(
    *, situation: LocalizedText, concept: LocalizedText, example: str, controls: LocalizedText, note_id: str | None
) -> ChallengeBriefing:
    """The fixed texts of a challenge's Mission Card (the engine adds the backpack table and the answer)."""
    return ChallengeBriefing(situation=situation, concept=concept, example=example, controls=controls, note_id=note_id)


@dataclass(frozen=True)
class ChallengeLines:
    """Every text of one challenge, in screen order: the challenge's `content.py` only plugs these in."""

    title: LocalizedText
    prompt: LocalizedText
    pretest: LocalizedText
    hints: dict[int, LocalizedText]
    walkthrough: WalkthroughSteps
    feedback: dict[str, LocalizedText] = field(default_factory=dict)
    briefing: ChallengeBriefing | None = None
