"""Types of the Intern Notebook (Glossary) and the ids of its notes.

Pure Python (zero renpy.* dependencies). The entries of each chapter live in
`engines.data.glossary_<chapter>`; the catalog that serves them is `engines.data.glossary`.
"""

from dataclasses import dataclass

from engines.core.contracts import LocalizedText

NOTE_ALGO_IF_ELSE = "algo_if_else"
NOTE_LOOP_ACCUMULATOR = "loop_accumulator"
NOTE_TESTING = "testing_debugging"
NOTE_VARIABLE_TEXT = "variable_text"
NOTE_F_STRING = "f_string"
NOTE_TEXT_METHODS = "text_methods"
NOTE_READ_ERROR = "read_error"
NOTE_TYPES_INT = "types_int"
NOTE_COMPARISON = "comparison"
NOTE_AND_OR_NOT = "and_or_not"
NOTE_LIST_INDEX = "list_index"
NOTE_SLICE = "slice"
NOTE_APPEND = "append"
NOTE_DICT = "dict"
NOTE_LIST_OF_DICTS = "list_of_dicts"
NOTE_FUNCTION = "function"
NOTE_SCOPE = "scope"
NOTE_TRY_EXCEPT = "try_except"
NOTE_GET = "get_default"
NOTE_SORTED = "sorted"
NOTE_LAMBDA = "lambda"
NOTE_COMPREHENSION = "comprehension"
NOTE_SET = "set"
NOTE_COUNT_GROUP = "count_group"
NOTE_MATCH_BY_ID = "match_by_id"
NOTE_IMPORT = "import"
NOTE_DATES = "dates"
NOTE_CSV = "csv"
NOTE_JSON = "json"
NOTE_CLASS = "class"
NOTE_METHOD = "method"
NOTE_INHERITANCE = "inheritance"
NOTE_SUPER = "super"
NOTE_RAISE = "raise"


@dataclass(frozen=True)
class MangaPanelSlide:
    """One page of a Manga Guide lesson: art, the mentor who explains it and her words."""

    image_tag: str
    mentor_id: str
    mentor_expression: str
    heading: LocalizedText
    caption: LocalizedText
    # What the art shows, read by Self-Voicing. Slides inside saves older than this field have none.
    alt: LocalizedText | None = None


@dataclass(frozen=True)
class GlossaryEntry:
    """One Notebook note and the Manga Guide slides that teach it."""

    note_id: str
    arc: int
    title: LocalizedText
    summary: LocalizedText
    key_syntax: str
    slides: tuple[MangaPanelSlide, ...]


@dataclass(frozen=True)
class GlossaryEntryView:
    """A note resolved in one language, as the Notebook screen shows it."""

    note_id: str
    arc: int
    title: str
    summary: str
    key_syntax: str
    slide_count: int
