"""Unit tests for ChallengeRegistry and BackpackFilterSession (UI ViewModel)."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.backpack_filter_engine import (
    BackpackFilterEngine,
    BackpackFilterSession,
)
from engines.base import ChallengeRegistry
from engines.registry import DEFAULT_REGISTRY


class TestRegistryAndSession(unittest.TestCase):
    def test_default_registry_resolves_ch00(self):
        self.assertTrue(DEFAULT_REGISTRY.has("ch00_backpack_filter"))
        engine = DEFAULT_REGISTRY.get("ch00_backpack_filter")
        self.assertIsInstance(engine, BackpackFilterEngine)
        self.assertEqual(engine.challenge_id, "ch00_backpack_filter")
        self.assertIn("ch00_backpack_filter", DEFAULT_REGISTRY.list_ids())

    def test_registry_rejects_duplicate_and_unknown_ids(self):
        registry = ChallengeRegistry()
        registry.register(BackpackFilterEngine())
        with self.assertRaises(ValueError):
            registry.register(BackpackFilterEngine())
        with self.assertRaises(KeyError):
            registry.get("nonexistent_challenge")

    def test_session_full_interaction_and_dirty_guard(self):
        session = BackpackFilterSession()

        # Before running tests, preview rows are PENDING and cannot complete
        self.assertFalse(session.can_complete)
        self.assertEqual(len(session.preview_rows()), 5)
        self.assertTrue(all(r["status"] == "PENDING" for r in session.preview_rows()))
        with self.assertRaises(ValueError):
            session.build_completion_payload()

        # Initial starter rules fail with SSR_SOLD
        res = session.run_tests("pt_br")
        self.assertFalse(res.passed)
        self.assertEqual(res.error_code, "SSR_SOLD")
        self.assertEqual(session.attempts, 1)

        # Configure valid rules via session UI helpers
        session.rules[0] = {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"}
        session.rules[1] = {"condition": 'rarity in ("R", "SR")', "action": "KEEP"}
        session.rules[2] = {"condition": "ELSE", "action": "SELL"}
        self.assertEqual(session.rule_keyword(0), "IF")
        self.assertEqual(session.rule_keyword(1), "ELIF")
        self.assertEqual(session.rule_keyword(2), "ELSE")

        # Run tests -> PASS with Rank S
        res_ok = session.run_tests("en")
        self.assertTrue(res_ok.passed)
        self.assertEqual(session.passed_count, 5)
        self.assertTrue(session.can_complete)

        payload = session.build_completion_payload()
        self.assertEqual(payload["challenge_id"], "ch00_backpack_filter")
        self.assertEqual(payload["mastery_rank"], "S")
        self.assertEqual(payload["max_hint_tier"], 0)
        self.assertFalse(payload["is_replay"])

        # Editing a slot after passing marks session dirty so player cannot cheat
        session.cycle_action(0)
        self.assertFalse(session.can_complete)

    def test_session_reorder_and_bounds(self):
        session = BackpackFilterSession()
        self.assertFalse(session.move_up(0))
        self.assertFalse(session.move_down(2))

        first_before = session.rules[0]["condition"]
        second_before = session.rules[1]["condition"]
        self.assertTrue(session.move_down(0))
        self.assertEqual(session.rules[0]["condition"], second_before)
        self.assertEqual(session.rules[1]["condition"], first_before)

        self.assertTrue(session.move_up(1))
        self.assertEqual(session.rules[0]["condition"], first_before)

    def test_session_hints_and_reset_never_clears_hint_tier(self):
        session = BackpackFilterSession(is_replay=True)
        self.assertIsNone(session.get_active_hint("pt_br"))

        h1 = session.request_hint("pt_br")
        self.assertEqual(session.max_hint_tier, 1)
        self.assertTrue(session.showing_hint)
        self.assertIn("SSR", h1)

        session.request_hint("en")
        session.request_hint("ja")
        session.request_hint("ja")  # capped at tier 3
        self.assertEqual(session.max_hint_tier, 3)

        # Resetting rules must NOT wipe max_hint_tier
        session.reset_rules()
        self.assertEqual(session.max_hint_tier, 3)
        self.assertFalse(session.showing_hint)

        session.rules = [
            {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
            {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
            {"condition": "ELSE", "action": "SELL"},
        ]
        res = session.run_tests("pt_br")
        self.assertTrue(res.passed)
        self.assertEqual(res.mastery_rank, "B")
        self.assertTrue(session.build_completion_payload()["is_replay"])


if __name__ == "__main__":
    unittest.main()
