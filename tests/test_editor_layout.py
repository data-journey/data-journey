"""Medidas do editor do NekoCode: altura das linhas e posição do seletor de versões."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "game"))

from engines.core.editor_layout import (
    LONG_FILE_METRICS,
    SHORT_FILE_MAX_LINES,
    SHORT_FILE_METRICS,
    resolve_editor_metrics,
    resolve_picker_top,
)

AREA_HEIGHT = 900
LINE_HEIGHT = 40
PICKER_HEIGHT = 300


class TestEditorMetrics(unittest.TestCase):
    def test_line_size_follows_the_file_length(self):
        self.assertEqual(resolve_editor_metrics(SHORT_FILE_MAX_LINES), SHORT_FILE_METRICS)
        self.assertEqual(resolve_editor_metrics(SHORT_FILE_MAX_LINES + 1), LONG_FILE_METRICS)


class TestPickerTop(unittest.TestCase):
    def test_first_line_opens_below(self):
        self.assertEqual(resolve_picker_top(100, LINE_HEIGHT, PICKER_HEIGHT, AREA_HEIGHT), 140)

    def test_exact_fit_still_opens_below(self):
        self.assertEqual(resolve_picker_top(560, LINE_HEIGHT, PICKER_HEIGHT, AREA_HEIGHT), 600)

    def test_last_line_opens_above(self):
        self.assertEqual(resolve_picker_top(800, LINE_HEIGHT, PICKER_HEIGHT, AREA_HEIGHT), 500)

    def test_picker_taller_than_the_area_stays_inside(self):
        self.assertEqual(resolve_picker_top(100, LINE_HEIGHT, AREA_HEIGHT * 2, AREA_HEIGHT), 0)


if __name__ == "__main__":
    unittest.main()
