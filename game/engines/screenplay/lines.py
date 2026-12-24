"""Building blocks of the screenplay: one line = one text in PT-BR, EN and JA.

- `say(MENTOR_LIA, ...)` writes who speaks once and prepends the speaker tag ("Lia: " / "リア：")
  in every language, so the script files never repeat the name in 3 places.
- `line(...)` is a text with no speaker (titles, prompts, feedback whose mentor comes from the
  challenge's ERROR_MENTOR_DISPATCH).
- `walkthrough(step(...), ...)` numbers Lia's steps by position and adds "Lia: Passo N — ",
  so a step only holds what the screen highlights and the idea of that step.

They all return the plain `{lang: text}` dicts (and `(focus, text)` tuples) the engines already use.
"""

from dataclasses import dataclass, field

from engines.core.contracts import LANG_EN, LANG_JA, LANG_PT_BR, ChallengeBriefing, LocalizedText, WalkthroughSteps
from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
from engines.core.walkthrough import WALKTHROUGH_MENTOR

SPEAKER_TAGS: dict[str, LocalizedText] = {
    MENTOR_LIA: {LANG_PT_BR: "Lia: ", LANG_EN: "Lia: ", LANG_JA: "リア："},
    MENTOR_YARA: {LANG_PT_BR: "Yara: ", LANG_EN: "Yara: ", LANG_JA: "ヤラ："},
}

STEP_LABELS: LocalizedText = {
    LANG_PT_BR: "Passo {number} — ",
    LANG_EN: "Step {number} — ",
    LANG_JA: "ステップ{number}、",
}
FIRST_STEP_NUMBER = 1


def line(*, pt_br: str, en: str, ja: str) -> LocalizedText:
    """A text with no speaker tag, in the 3 game languages."""
    return {LANG_PT_BR: pt_br, LANG_EN: en, LANG_JA: ja}


def say(speaker: str, *, pt_br: str, en: str, ja: str) -> LocalizedText:
    """A spoken line: the speaker's tag is prepended in each language. Unknown speakers raise KeyError."""
    tags = SPEAKER_TAGS[speaker]
    return {lang: tags[lang] + text for lang, text in line(pt_br=pt_br, en=en, ja=ja).items()}


@dataclass(frozen=True)
class Step:
    """One step of Lia's walkthrough before numbering: the highlighted slot/line id (or None) and the idea."""

    focus: str | None
    text: LocalizedText


def step(focus: str | None = None, *, pt_br: str, en: str, ja: str) -> Step:
    """Write one walkthrough step without its "Lia: Passo N —" label (`walkthrough` adds it)."""
    return Step(focus=focus, text=line(pt_br=pt_br, en=en, ja=ja))


def walkthrough(*steps: Step) -> WalkthroughSteps:
    """Number the steps in order and voice them as the walkthrough mentor, in every language."""
    speaker, _expression = WALKTHROUGH_MENTOR
    tags = SPEAKER_TAGS[speaker]
    return tuple(
        (
            current.focus,
            {lang: tags[lang] + STEP_LABELS[lang].format(number=number) + text for lang, text in current.text.items()},
        )
        for number, current in enumerate(steps, start=FIRST_STEP_NUMBER)
    )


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
