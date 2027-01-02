"""O relógio da barra do NekoCode marca a hora da cena e nunca volta no mesmo dia."""

import os
import re
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.registry import DEFAULT_REGISTRY

CHAPTERS_DIR = os.path.join(GAME_DIR, "chapters")
CHALLENGE_CALL = re.compile(r'call dj_run_challenge\("(ch0[12]_\w+)"\)')
CLOCK = re.compile(r"([01]\d|2[0-3]):[0-5]\d")
# Dias que já têm episódio, da Semana 1 em diante
EPISODES_BY_DAY = (
    ("ch01_ep1", "ch01_ep2"),
    ("ch01_ep3", "ch01_ep4"),
    ("ch01_ep5", "ch01_ep6"),
    ("ch01_ep7", "ch01_ep8"),
    ("ch01_ep9",),
    ("ch02_ep1", "ch02_ep2"),
    ("ch02_ep3", "ch02_ep4"),
    ("ch02_ep5", "ch02_ep6"),
    ("ch02_ep7",),
    # O 2.8 atravessa a meia-noite: o relógio recomeça
    ("ch02_ep8",),
    ("ch02_ep9",),
)


def clocks_of(episode_id):
    with open(os.path.join(CHAPTERS_DIR, f"{episode_id}.rpy"), encoding="utf-8") as chapter:
        challenge_ids = CHALLENGE_CALL.findall(chapter.read())
    return [DEFAULT_REGISTRY.get(challenge_id).definition.clock for challenge_id in challenge_ids]


class TestSceneClock(unittest.TestCase):
    def test_time_only_moves_forward_in_a_day(self):
        for episodes in EPISODES_BY_DAY:
            clocks = [clock for episode_id in episodes for clock in clocks_of(episode_id)]
            with self.subTest(episodes=episodes):
                self.assertEqual(len(clocks), 2 * len(episodes))
                self.assertEqual(clocks, sorted(set(clocks)))
                self.assertTrue(all(CLOCK.fullmatch(clock) for clock in clocks))

    def test_first_hours_are_the_ones_the_scene_says(self):
        self.assertEqual(clocks_of("ch01_ep1"), ["08:52", "09:06"])

    def test_episode_1_7_starts_after_the_hour_of_the_scene(self):
        self.assertGreater(min(clocks_of("ch01_ep7")), "09:30")

    def test_episode_1_8_starts_after_the_hour_of_the_scene(self):
        self.assertGreater(min(clocks_of("ch01_ep8")), "17:40")

    def test_episode_1_9_happens_between_the_closed_week_and_the_party(self):
        first, last = clocks_of("ch01_ep9")
        self.assertGreater(first, "16:10")
        self.assertTrue("16:31" < last < "16:58")

    def test_episode_1_6_happens_after_hours(self):
        self.assertGreater(min(clocks_of("ch01_ep6")), "18:20")


if __name__ == "__main__":
    unittest.main()
