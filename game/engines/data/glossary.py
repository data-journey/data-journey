"""Intern Notebook (Glossary) catalog: serves the Manga Guide lessons of every chapter.

Pure Python (zero renpy.* dependencies), localized in PT-BR, EN, and JA.
Types and note ids: `engines.data.glossary_model`; entries: `engines.data.glossary_ch<NN>`.
The slide-by-slide controller of the `manga_panel` screen is `engines.manga_guide.deck_session`.
"""

from collections.abc import Iterable

from engines.core.contracts import DEFAULT_LANGUAGE, resolve_localized
from engines.data.glossary_ch00 import CH00_ENTRIES
from engines.data.glossary_ch01 import CH01_ENTRIES
from engines.data.glossary_ch02 import CH02_ENTRIES
from engines.data.glossary_model import GlossaryEntry, GlossaryEntryView


class GlossaryCatalog:
    """Central catalog for Manga Guide lessons and Intern Notebook entries."""

    def __init__(self, entries: Iterable[GlossaryEntry] | None = None) -> None:
        catalog_entries = list(entries) if entries is not None else [*CH00_ENTRIES, *CH01_ENTRIES, *CH02_ENTRIES]
        self._entries: dict[str, GlossaryEntry] = {entry.note_id: entry for entry in catalog_entries}

    def get(self, note_id: str) -> GlossaryEntry:
        if note_id not in self._entries:
            raise KeyError(f"Unknown glossary note_id: {note_id}")
        return self._entries[note_id]

    def has(self, note_id: str) -> bool:
        return note_id in self._entries

    def list_unlocked(self, unlocked_ids: Iterable[str]) -> list[GlossaryEntry]:
        unlocked_set = set(unlocked_ids)
        return [entry for note_id, entry in self._entries.items() if note_id in unlocked_set]

    def render_entry(self, note_id: str, language: str | None = DEFAULT_LANGUAGE) -> GlossaryEntryView:
        entry = self.get(note_id)
        return GlossaryEntryView(
            note_id=entry.note_id,
            arc=entry.arc,
            title=resolve_localized(entry.title, language),
            summary=resolve_localized(entry.summary, language),
            key_syntax=entry.key_syntax,
            slide_count=len(entry.slides),
        )


DEFAULT_GLOSSARY = GlossaryCatalog()
