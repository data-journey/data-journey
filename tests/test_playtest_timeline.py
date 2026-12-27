"""Unit tests for the developer-only playtest time log (G3A-Q3)."""

import os
import re
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.playtest.timeline import NOT_FINISHED, RESUMED_BEAT, PlaytestTimeline, format_duration

LOBBY = "1 Lobby"
TRIO = "3 Trio"
FILTER_ID = "ch00_backpack_filter"


class FakeClock:
    """Clock moved by hand."""

    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


class TestPlaytestTimeline(unittest.TestCase):
    def setUp(self):
        self.clock = FakeClock()
        self.published = []
        self.timeline = PlaytestTimeline(self.clock, lambda started_at, report: self.published.append(report))

    def _wait(self, seconds):
        self.clock.now += seconds

    def test_time_per_beat_and_total(self):
        self.timeline.start_chapter(LOBBY)
        self._wait(90)
        self.timeline.start_beat(TRIO)
        self._wait(300)
        self.timeline.finish_chapter()
        self._wait(999)  # reading the end card is not part of any beat
        self.assertEqual(self.timeline.beat_seconds, {LOBBY: 90, TRIO: 300})
        self.assertIn("| **Total** | 06:30 |", self.timeline.report())

    def test_coming_back_to_a_beat_adds_up(self):
        self.timeline.start_chapter(LOBBY)
        self._wait(10)
        self.timeline.start_beat(TRIO)
        self._wait(5)
        self.timeline.start_beat(LOBBY)
        self._wait(10)
        self.timeline.finish_chapter()
        self.assertEqual(self.timeline.beat_seconds, {LOBBY: 20, TRIO: 5})

    def test_challenge_time_hints_and_failures(self):
        self.timeline.start_chapter(TRIO)
        self.timeline.start_challenge(FILTER_ID)
        self._wait(125)
        self.timeline.finish_challenge(FILTER_ID, max_hint_tier=2, failed_attempts=4)
        self.assertIn(f"| {FILTER_ID} | 02:05 | 2 | 4 |", self.timeline.report())

    def test_abandoned_challenge_is_already_in_the_published_report(self):
        self.timeline.start_chapter(TRIO)
        self.timeline.start_challenge(FILTER_ID)
        self.assertIn(f"| {FILTER_ID} | {NOT_FINISHED} |", self.published[-1])

    def test_events_out_of_a_session_are_ignored(self):
        self.timeline.start_beat(LOBBY)
        self.timeline.start_challenge(FILTER_ID)
        self.timeline.finish_challenge(FILTER_ID, 0, 0)
        self.timeline.finish_chapter()
        self.assertEqual(self.published, [])

    def test_save_opened_in_a_new_process_keeps_counting(self):
        self.timeline.resume_session(FILTER_ID)
        self._wait(60)
        self.timeline.finish_challenge(FILTER_ID, 1, 2)
        self.timeline.finish_chapter()
        self.assertEqual(self.timeline.beat_seconds, {RESUMED_BEAT: 60})
        self.assertIn(f"| {FILTER_ID} | 01:00 | 1 | 2 |", self.timeline.report())

    def test_load_during_a_session_changes_nothing(self):
        self.timeline.start_chapter(LOBBY)
        self.timeline.resume_session(FILTER_ID)
        self.assertEqual(self.timeline.beat_seconds, {LOBBY: 0.0})
        self.assertEqual(self.timeline.challenge_runs, [])

    def test_new_game_starts_from_zero(self):
        self.timeline.start_chapter(LOBBY)
        self.timeline.start_challenge(FILTER_ID)
        self._wait(50)
        self.timeline.start_chapter(LOBBY)
        self.assertEqual(self.timeline.challenge_runs, [])
        self.assertEqual(self.timeline.beat_seconds, {LOBBY: 0.0})

    def test_duration_rounds_to_the_second(self):
        self.assertEqual(format_duration(59.6), "01:00")
        self.assertEqual(format_duration(0), "00:00")


class TestGameUsesTheRealInterface(unittest.TestCase):
    """The bundle runs with `DJNoPlaytestLog`: it must answer every call the scripts make."""

    def test_silent_log_covers_every_call(self):
        sources = {}
        for relative_path in ("screens/dj_screen_bridge.rpy", "chapters/ch00_prologue.rpy"):
            with open(os.path.join(GAME_DIR, relative_path), encoding="utf-8") as script:
                sources[relative_path] = script.read()
        calls = set(re.findall(r"dj_playtest\.(\w+)\(", "\n".join(sources.values())))
        bridge = sources["screens/dj_screen_bridge.rpy"]
        silent_class = bridge.split("class DJNoPlaytestLog")[1].split("dj_playtest =")[0]
        self.assertTrue(calls)
        for method in calls:
            with self.subTest(method=method):
                self.assertTrue(callable(getattr(PlaytestTimeline, method, None)))
                self.assertIn(f"def {method}(", silent_class)


if __name__ == "__main__":
    unittest.main()
