"""Resumo de "onde eu parei": quando aparece e se todo episódio tem as 2 linhas."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "game"))

from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.screenplay.episodes import EPISODES
from engines.screenplay.recaps import RECAPS
from engines.story.recap import DAYS_AWAY, SECONDS_PER_DAY, is_back_after_days

NOW = 1_800_000_000.0
LIMIT = DAYS_AWAY * SECONDS_PER_DAY
MAX_LINE_CHARS = 100


class TestWhenItShows(unittest.TestCase):
    def test_shows_from_the_third_day_on(self):
        self.assertTrue(is_back_after_days(NOW - LIMIT, NOW))
        self.assertTrue(is_back_after_days(NOW - 7 * SECONDS_PER_DAY, NOW))

    def test_never_shows_before(self):
        self.assertFalse(is_back_after_days(NOW - LIMIT + 1, NOW))
        self.assertFalse(is_back_after_days(NOW, NOW))

    def test_no_record_or_clock_set_back(self):
        self.assertFalse(is_back_after_days(None, NOW))
        self.assertFalse(is_back_after_days(NOW + LIMIT, NOW))


class TestRecapLines(unittest.TestCase):
    def test_every_episode_has_a_recap(self):
        self.assertEqual(set(RECAPS), set(EPISODES))

    def test_lines_are_short_in_the_three_languages(self):
        for episode_id, recap in RECAPS.items():
            for text in (recap.happened, recap.wants):
                for language in SUPPORTED_LANGUAGES:
                    with self.subTest(episode_id=episode_id, language=language):
                        self.assertTrue(text[language])
                        self.assertLessEqual(len(text[language]), MAX_LINE_CHARS)


if __name__ == "__main__":
    unittest.main()
