"""`MangaDeckSession`: ViewModel of the `manga_panel` screen (one lesson, slide by slide).

Stays in saves while the screen is open: keep this module path and the stored fields stable.
"""

from dataclasses import dataclass

from engines.core.contracts import DEFAULT_LANGUAGE, resolve_localized
from engines.data.glossary_model import GlossaryEntry

FIRST_PAGE_INDEX = 0


@dataclass(frozen=True)
class SlideView:
    """The current slide resolved in one language."""

    image_tag: str
    mentor_id: str
    mentor_expression: str
    heading: str
    caption: str
    entry_title: str
    alt_text: str = ""


class MangaDeckSession:
    """Testable ViewModel/Controller for the `manga_panel` slide screen."""

    def __init__(self, entry: GlossaryEntry) -> None:
        if not entry.slides:
            raise ValueError("GlossaryEntry must have at least 1 slide.")
        self.entry = entry
        self.total_pages: int = len(entry.slides)
        self.index: int = FIRST_PAGE_INDEX

    @property
    def page_number(self) -> int:
        return self.index + 1

    @property
    def is_first(self) -> bool:
        return self.index == FIRST_PAGE_INDEX

    @property
    def is_last(self) -> bool:
        return self.index >= self.total_pages - 1

    def next_page(self) -> None:
        """Turn to the next slide (ignored on the last one)."""
        if not self.is_last:
            self.index += 1

    def prev_page(self) -> None:
        """Turn back one slide (ignored on the first one)."""
        if not self.is_first:
            self.index -= 1

    def current_slide_view(self, language: str | None = DEFAULT_LANGUAGE) -> SlideView:
        slide = self.entry.slides[self.index]
        return SlideView(
            image_tag=slide.image_tag,
            mentor_id=slide.mentor_id,
            mentor_expression=slide.mentor_expression,
            heading=resolve_localized(slide.heading, language),
            caption=resolve_localized(slide.caption, language),
            entry_title=resolve_localized(self.entry.title, language),
            alt_text=resolve_localized(slide.alt or slide.heading, language),
        )
