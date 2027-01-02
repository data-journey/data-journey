"""Tempo livre: qual Bond Event convida, em que episódio e em que ordem."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "game"))

from engines.screenplay.episodes import EPISODES
from engines.story.free_time import (
    BOND_INVITE_EPISODES,
    NO_INVITE_EPISODES,
    BondEventStatus,
    bond_event_status,
    bond_invite,
    has_reached,
    next_bond_event,
)

LIA, YARA = "lia", "yara"
LIA_1, LIA_2, YARA_1 = "lia_bond_1", "lia_bond_2", "yara_bond_1"


class TestNextBondEvent(unittest.TestCase):
    def test_each_mentor_has_her_own_queue(self):
        self.assertEqual(next_bond_event(LIA, [YARA_1, LIA_1], []), LIA_1)
        self.assertIsNone(next_bond_event(LIA, [YARA_1], []))

    def test_order_is_never_skipped(self):
        self.assertEqual(next_bond_event(LIA, [LIA_2, LIA_1], []), LIA_1)
        self.assertEqual(next_bond_event(LIA, [LIA_2, LIA_1], [LIA_1]), LIA_2)

    def test_nothing_waiting(self):
        self.assertIsNone(next_bond_event(LIA, [], []))
        self.assertIsNone(next_bond_event(LIA, [LIA_1], [LIA_1]))


class TestBondInvite(unittest.TestCase):
    def test_invite_waits_for_its_episode_and_stays_in_the_queue(self):
        self.assertIsNone(bond_invite(LIA_1, "ch01_ep3", EPISODES))
        self.assertEqual(bond_invite(LIA_1, "ch01_ep4", EPISODES), LIA_1)
        self.assertEqual(bond_invite(LIA_1, "ch01_ep9", EPISODES), LIA_1)

    def test_yara_waits_for_the_last_episode_of_the_week(self):
        self.assertIsNone(bond_invite(YARA_1, "ch01_ep8", EPISODES))
        self.assertEqual(bond_invite(YARA_1, "ch01_ep9", EPISODES), YARA_1)

    def test_nobody_invites_when_the_scene_does_not_fit_the_episode(self):
        self.assertLessEqual(NO_INVITE_EPISODES, set(EPISODES))
        for episode_id in NO_INVITE_EPISODES:
            with self.subTest(episode_id=episode_id):
                self.assertIsNone(bond_invite(LIA_1, episode_id, EPISODES))

    def test_second_events_start_at_the_end_of_week_two(self):
        self.assertIsNone(bond_invite(LIA_2, "ch02_ep8", EPISODES))
        self.assertEqual(bond_invite(LIA_2, "ch02_ep9", EPISODES), LIA_2)
        self.assertIsNone(bond_invite("yara_bond_2", "ch02_ep8", EPISODES))
        self.assertEqual(bond_invite("yara_bond_2", "ch02_ep9", EPISODES), "yara_bond_2")

    def test_the_pizza_night_has_no_room_for_another_one(self):
        self.assertIsNone(bond_invite(LIA_1, "ch02_ep8", EPISODES))
        self.assertEqual(bond_invite(LIA_1, "ch02_ep9", EPISODES), LIA_1)

    def test_no_event_unknown_event_or_unknown_episode(self):
        self.assertIsNone(bond_invite(None, "ch01_ep4", EPISODES))
        self.assertIsNone(bond_invite("lia_bond_5", "ch01_ep4", EPISODES))
        self.assertIsNone(bond_invite(LIA_1, "ch99_ep1", EPISODES))

    def test_every_invite_points_to_a_real_episode(self):
        self.assertLessEqual(set(BOND_INVITE_EPISODES.values()), set(EPISODES))


class TestBondEventStatus(unittest.TestCase):
    def status(self, available, completed, episode_id="ch02_ep9"):
        return bond_event_status(LIA, available, completed, episode_id, EPISODES)

    def test_the_notebook_tells_what_comes_next(self):
        self.assertIs(self.status([], []), BondEventStatus.LOCKED)
        self.assertIs(self.status([LIA_1], [], "ch01_ep2"), BondEventStatus.LATER)
        self.assertIs(self.status([LIA_1], []), BondEventStatus.INVITING)
        self.assertIs(self.status([], [LIA_1]), BondEventStatus.LOCKED)
        self.assertIs(self.status(["lia_bond_3"], [LIA_1, LIA_2]), BondEventStatus.LATER)
        self.assertIs(self.status([], [f"lia_bond_{rank}" for rank in range(1, 6)]), BondEventStatus.ALL_SEEN)

    def test_an_episode_without_invites_does_not_promise_one(self):
        self.assertIs(self.status([LIA_1], [], "ch02_ep8"), BondEventStatus.LATER)

    def test_reaching_an_episode(self):
        self.assertTrue(has_reached("ch02_ep7", "ch02_ep7", EPISODES))
        self.assertTrue(has_reached("ch02_ep7", "ch02_ep9", EPISODES))
        self.assertFalse(has_reached("ch02_ep7", "ch02_ep6", EPISODES))
        self.assertFalse(has_reached("ch02_ep7", "", EPISODES))


if __name__ == "__main__":
    unittest.main()
