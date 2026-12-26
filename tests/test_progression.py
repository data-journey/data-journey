"""Unit tests for Bond Ranks (0-5), Mastery Ranks (S/A/B), and Anti-Farm rules."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.core.contracts import normalize_language
from engines.progression.roles import get_role_title
from engines.progression.services.bond import (
    DEFAULT_BOND,
    get_bond_rank,
    get_bond_rank_title,
    newly_unlocked_bond_events,
    points_to_next_rank,
)
from engines.progression.services.mastery import (
    DEFAULT_MASTERY,
    MASTERY_AFFINITY_CAP,
    apply_challenge_mastery,
    compute_mastery_rank,
)
from engines.progression.services.rewards import DEFAULT_REWARDS


class TestProgression(unittest.TestCase):
    def test_bond_rank_thresholds(self):
        self.assertEqual(get_bond_rank(-5), 0)
        self.assertEqual(get_bond_rank(0), 0)
        self.assertEqual(get_bond_rank(1), 0)
        self.assertEqual(get_bond_rank(2), 1)
        self.assertEqual(get_bond_rank(5), 1)
        self.assertEqual(get_bond_rank(6), 2)
        self.assertEqual(get_bond_rank(11), 3)
        self.assertEqual(get_bond_rank(17), 4)
        self.assertEqual(get_bond_rank(24), 5)
        self.assertEqual(get_bond_rank(99), 5)

    def test_points_to_next_rank(self):
        self.assertEqual(points_to_next_rank(0), 2)
        self.assertEqual(points_to_next_rank(2), 4)
        self.assertEqual(points_to_next_rank(23), 1)
        self.assertIsNone(points_to_next_rank(24))

    def test_newly_unlocked_bond_events_does_not_duplicate(self):
        unlocked = newly_unlocked_bond_events("yara", old_points=0, new_points=6)
        self.assertEqual(unlocked, ["yara_bond_1", "yara_bond_2"])

        unlocked_again = newly_unlocked_bond_events(
            "yara",
            old_points=0,
            new_points=6,
            completed_events=["yara_bond_1"],
            available_events=["yara_bond_2"],
        )
        self.assertEqual(unlocked_again, [])

    def test_mastery_rank_and_anti_farm_rules(self):
        self.assertEqual(compute_mastery_rank(0), "S")
        self.assertEqual(compute_mastery_rank(1), "A")
        self.assertEqual(compute_mastery_rank(2), "A")
        self.assertEqual(compute_mastery_rank(3), "B")

        mastery = {}

        # First completion with Tier 3 hint -> Rank B (+1)
        rank, delta, record = apply_challenge_mastery(mastery, "ch00_backpack_filter", 3)
        mastery["ch00_backpack_filter"] = record
        self.assertEqual((rank, delta), ("B", 1))

        # Replay with Tier 3 hint again -> Rank B (+0, no farming!)
        rank, delta, record = apply_challenge_mastery(mastery, "ch00_backpack_filter", 3)
        mastery["ch00_backpack_filter"] = record
        self.assertEqual((rank, delta), ("B", 0))

        # Replay cleanly with 0 hints -> upgrades B -> S, grants only remaining +1 (total cap 2)
        rank, delta, record = apply_challenge_mastery(mastery, "ch00_backpack_filter", 0)
        mastery["ch00_backpack_filter"] = record
        self.assertEqual((rank, delta), ("S", 1))
        self.assertEqual(record["affinity_awarded"], 2)

        # Replay again with S or worse -> keeps S, grants 0
        rank, delta, record = apply_challenge_mastery(mastery, "ch00_backpack_filter", 3)
        self.assertEqual((rank, delta), ("S", 0))
        self.assertEqual(record["affinity_awarded"], 2)

    def test_normalize_language(self):
        self.assertEqual(normalize_language(None), "pt_br")
        self.assertEqual(normalize_language("english"), "en")
        self.assertEqual(normalize_language("japanese"), "ja")
        self.assertEqual(normalize_language("unknown"), "pt_br")

    def test_localized_rank_and_role_titles(self):
        self.assertEqual(get_bond_rank_title(1, "pt_br"), "Colega de Escritório")
        self.assertEqual(get_bond_rank_title(1, "english"), "Office Teammate")
        self.assertEqual(get_bond_rank_title(5, "japanese"), "最大絆 (SSR Bond)")
        self.assertEqual(get_role_title("aspirante_zero", "pt_br"), "Aspirante Zero")
        self.assertEqual(get_role_title("pre_selecionado", "en"), "Shortlisted (Logic Passed)")
        self.assertEqual(get_role_title("efetivado_junior", "ja"), "ジュニアデータエンジニア（正社員）")
        self.assertEqual(get_role_title("unknown_role", "en"), "Zero-Exp Applicant")


class TestProgressBarAndCaps(unittest.TestCase):
    """GAP-B4 / GAP-B7 / GAP-D1: progression helpers consumed by screens and chapter bridges."""

    def test_rank_progress_inside_first_rank(self):
        self.assertEqual(DEFAULT_BOND.rank_progress(0), (0, 2))
        self.assertEqual(DEFAULT_BOND.rank_progress(1), (1, 2))

    def test_rank_progress_resets_at_each_threshold(self):
        self.assertEqual(DEFAULT_BOND.rank_progress(2), (0, 4))
        self.assertEqual(DEFAULT_BOND.rank_progress(5), (3, 4))

    def test_rank_progress_full_at_max_rank_and_safe_for_bad_input(self):
        value, span = DEFAULT_BOND.rank_progress(10_000)
        self.assertEqual(value, span)
        self.assertGreater(span, 0)
        self.assertEqual(DEFAULT_BOND.rank_progress(-5), (0, 2))

    def test_max_challenge_affinity_matches_cap_table(self):
        self.assertEqual(DEFAULT_MASTERY.max_challenge_affinity(), max(MASTERY_AFFINITY_CAP.values()))

    def test_next_replay_target_picks_weakest_challenge_in_chapter_order(self):
        trio = ("ch00_backpack_filter", "ch00_loop_sum", "ch00_fix_functions")
        mastery = {
            "ch00_backpack_filter": {"rank": "S", "affinity_awarded": 2},
            "ch00_loop_sum": {"rank": "A", "affinity_awarded": 0},
            "ch00_fix_functions": {"rank": "B", "affinity_awarded": 0},
        }
        self.assertEqual(DEFAULT_MASTERY.next_replay_target(mastery, trio), "ch00_fix_functions")

        self.assertEqual(DEFAULT_MASTERY.next_replay_target({}, trio), "ch00_backpack_filter")
        self.assertIsNone(DEFAULT_MASTERY.next_replay_target(mastery, ()))

    def test_next_replay_target_is_none_when_nothing_holds_back_rank_s(self):
        trio = ("ch00_backpack_filter", "ch00_loop_sum", "ch00_fix_functions")
        all_s = {cid: {"rank": "S", "affinity_awarded": 0} for cid in trio}
        self.assertIsNone(DEFAULT_MASTERY.next_replay_target(all_s, trio))

    def test_next_replay_target_counts_missing_or_unknown_rank_as_b(self):
        mastery = {"done": {"rank": "S"}, "almost": {"rank": "A"}, "odd": {"rank": "Z"}}
        self.assertEqual(DEFAULT_MASTERY.next_replay_target(mastery, ("done", "almost", "odd")), "odd")
        self.assertEqual(DEFAULT_MASTERY.next_replay_target(mastery, ("done", "almost", "ghost")), "ghost")

    def test_remaining_chapter_affinity_of_unknown_challenge_is_the_full_cap(self):
        cap = DEFAULT_MASTERY.max_challenge_affinity()
        self.assertEqual(DEFAULT_MASTERY.remaining_chapter_affinity({}, ("ghost",)), cap)

    def test_remaining_chapter_affinity_counts_only_affinity_challenges(self):
        mastery = {
            "ch00_backpack_filter": {"rank": "B", "affinity_awarded": 1},
            "ch00_loop_sum": {"rank": "B", "affinity_awarded": 0},
        }
        self.assertEqual(DEFAULT_MASTERY.remaining_chapter_affinity(mastery, ("ch00_backpack_filter",)), 1)
        self.assertEqual(DEFAULT_MASTERY.remaining_chapter_affinity(mastery, ()), 0)
        full = {"ch00_backpack_filter": {"rank": "S", "affinity_awarded": 2}}
        self.assertEqual(DEFAULT_MASTERY.remaining_chapter_affinity(full, ("ch00_backpack_filter",)), 0)

    def test_distribute_challenge_affinity_splits_fairly_and_matches_replay_upgrade(self):
        first_try_s = DEFAULT_REWARDS.distribute_challenge_affinity(("yara", "lia"), 2, previous_awarded=0)
        self.assertEqual(first_try_s, {"yara": 1, "lia": 1})

        rank_b_grant = DEFAULT_REWARDS.distribute_challenge_affinity(("yara", "lia"), 1, previous_awarded=0)
        replay_upgrade_grant = DEFAULT_REWARDS.distribute_challenge_affinity(("yara", "lia"), 1, previous_awarded=1)
        self.assertEqual(rank_b_grant, {"yara": 1})
        self.assertEqual(replay_upgrade_grant, {"lia": 1})

        combined = {
            mentor: rank_b_grant.get(mentor, 0) + replay_upgrade_grant.get(mentor, 0) for mentor in ("yara", "lia")
        }
        self.assertEqual(combined, first_try_s)

    def test_distribute_challenge_affinity_handles_single_mentor_and_zero_delta(self):
        self.assertEqual(DEFAULT_REWARDS.distribute_challenge_affinity(("yara",), 2, 0), {"yara": 2})
        self.assertEqual(DEFAULT_REWARDS.distribute_challenge_affinity(("yara", "lia"), 0, 0), {})
        self.assertEqual(DEFAULT_REWARDS.distribute_challenge_affinity((), 2, 0), {})


if __name__ == "__main__":
    unittest.main()
