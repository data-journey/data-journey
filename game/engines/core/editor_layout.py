"""Measures of the NekoCode editor that depend on the file: line size and where the picker opens."""

from dataclasses import dataclass

SHORT_FILE_MAX_LINES = 8


@dataclass(frozen=True)
class EditorMetrics:
    """Height of a code line and size of its letters, in pixels."""

    line_height: int
    code_size: int


SHORT_FILE_METRICS = EditorMetrics(line_height=48, code_size=23)
# 13 lines have to fit without scrolling.
LONG_FILE_METRICS = EditorMetrics(line_height=36, code_size=20)


def resolve_editor_metrics(line_count: int) -> EditorMetrics:
    """Short files get taller lines and bigger letters."""
    return SHORT_FILE_METRICS if line_count <= SHORT_FILE_MAX_LINES else LONG_FILE_METRICS


def resolve_picker_top(line_top: int, line_height: int, picker_height: int, area_height: int) -> int:
    """Top of the picker: right below its line; above it when it would not fit; never outside the area."""
    below = line_top + line_height
    if below + picker_height <= area_height:
        return below
    return max(line_top - picker_height, 0)
