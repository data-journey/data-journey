"""Mapa da cidade: o caminho do boneco e o que dá para visitar na mesma manhã."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "game"))

from engines.story.city_map import (
    PLACE_CAFE,
    PLACE_HOME,
    PLACE_WORK,
    STREET_Y,
    WALK_PIXELS_PER_SECOND,
    can_visit,
    walk_legs,
    walk_seconds,
)

HOME_DOOR, WORK_DOOR = (300, 600), (1500, 500)


class TestWalk(unittest.TestCase):
    def test_walks_by_the_street_and_stops_at_the_door(self):
        targets = [leg.target for leg in walk_legs(HOME_DOOR, WORK_DOOR)]
        self.assertEqual(targets, [(300, STREET_Y), (1500, STREET_Y), WORK_DOOR])

    def test_speed_is_the_same_in_every_leg(self):
        pixels = (STREET_Y - 600) + (1500 - 300) + (STREET_Y - 500)
        self.assertAlmostEqual(walk_seconds(walk_legs(HOME_DOOR, WORK_DOOR)), pixels / WALK_PIXELS_PER_SECOND)

    def test_going_back_takes_the_same_time(self):
        there, back = walk_legs(HOME_DOOR, WORK_DOOR), walk_legs(WORK_DOOR, HOME_DOOR)
        self.assertAlmostEqual(walk_seconds(there), walk_seconds(back))
        self.assertEqual(back[-1].target, HOME_DOOR)


class TestVisits(unittest.TestCase):
    def test_everything_is_open_in_the_morning(self):
        self.assertTrue(all(can_visit(place, ()) for place in (PLACE_HOME, PLACE_CAFE, PLACE_WORK)))

    def test_only_the_cafe_closes_after_the_visit(self):
        visited = (PLACE_HOME, PLACE_CAFE)
        self.assertFalse(can_visit(PLACE_CAFE, visited))
        self.assertTrue(can_visit(PLACE_HOME, visited))
        self.assertTrue(can_visit(PLACE_WORK, visited))


if __name__ == "__main__":
    unittest.main()
