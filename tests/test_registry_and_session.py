"""Unit tests for ChallengeRegistry and BackpackFilterSession (UI ViewModel)."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.backpack_filter.engine import BackpackFilterEngine
from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.core.base import ChallengeRegistry
from engines.core.contracts import ROW_ANIM_FAIL, ROW_ANIM_NONE, ROW_ANIM_PASS, ROW_ANIM_SSR_TRASH
from engines.core.mentor_panel import (
    PANEL_TONE_ERROR,
    PANEL_TONE_HINT,
    PANEL_TONE_NEUTRAL,
    PANEL_TONE_PASS,
    PANEL_TONE_STALE,
)
from engines.registry import DEFAULT_REGISTRY


class TestRegistryAndSession(unittest.TestCase):
    def test_default_registry_resolves_ch00(self):
        self.assertTrue(DEFAULT_REGISTRY.has("ch00_backpack_filter"))
        engine = DEFAULT_REGISTRY.get("ch00_backpack_filter")
        self.assertIsInstance(engine, BackpackFilterEngine)
        self.assertEqual(engine.definition.challenge_id, "ch00_backpack_filter")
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
        self.assertEqual(len(session.results.rows()), 5)
        self.assertTrue(all(r.status == "PENDING" for r in session.results.rows()))
        with self.assertRaises(ValueError):
            session.build_completion_payload()

        # The starter opens with the ELSE in the middle; moved down, it still sells the SSR and the SR (Twist!)
        self.assertEqual(session.run_tests("pt_br").error_code, "ELSE_BEFORE_IF")
        session.move_down(1)
        res = session.run_tests("pt_br")
        self.assertFalse(res.passed)
        self.assertEqual(res.error_code, "SSR_SOLD")
        self.assertEqual(session.attempts, 2)
        self.assertTrue(session.mentor_panel.should_shake)
        sr_row = next(r for r in res.rows_preview if r.rarity == "SR")
        self.assertEqual(sr_row.status, "FAIL")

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
        self.assertEqual(session.results.passed_count, 5)
        self.assertTrue(session.can_complete)

        payload = session.build_completion_payload()
        self.assertEqual(payload["challenge_id"], "ch00_backpack_filter")
        self.assertEqual(payload["mastery_rank"], "S")
        self.assertEqual(payload["max_hint_tier"], 0)
        self.assertFalse(payload["is_replay"])

        # Editing a slot after passing marks session dirty so player cannot cheat
        session.choose_line_option("action_0", "KEEP")
        self.assertFalse(session.can_complete)

    def test_session_reorder_and_bounds(self):
        session = BackpackFilterSession()
        starter_rules = [dict(rule) for rule in session.rules]
        session.move_up(0)
        session.move_down(len(session.rules) - 1)
        self.assertEqual(session.rules, starter_rules)
        self.assertFalse(session.has_untested_edits)

        first_before = session.rules[0]["condition"]
        second_before = session.rules[1]["condition"]
        session.move_down(0)
        self.assertEqual(session.rules[0]["condition"], second_before)
        self.assertEqual(session.rules[1]["condition"], first_before)

        session.move_up(1)
        self.assertEqual(session.rules[0]["condition"], first_before)

    def test_session_hints_and_reset_never_clears_hint_tier(self):
        session = BackpackFilterSession(is_replay=True)
        self.assertFalse(session.showing_hint)

        h1 = session.request_hint("pt_br")
        self.assertEqual(session.max_hint_tier, 1)
        self.assertTrue(session.showing_hint)
        self.assertIn("`else`", h1)
        self.assertEqual(session.mentor_panel.content("pt_br")[:2], ("lia", "explaining"))

        session.request_hint("en")
        self.assertEqual(session.mentor_panel.content("en")[:2], ("yara", "explaining"))
        session.request_hint("ja")
        self.assertEqual(session.mentor_panel.content("ja")[:2], ("lia", "grin"))
        session.request_hint("ja")  # capped at tier 3
        self.assertEqual(session.max_hint_tier, 3)

        # Resetting rules must NOT wipe max_hint_tier
        session.reset_draft()
        self.assertEqual(session.max_hint_tier, 3)
        self.assertFalse(session.showing_hint)
        self.assertEqual(session.mentor_panel.content("pt_br")[:2], ("lia", "explaining"))

        session.rules = [
            {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
            {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
            {"condition": "ELSE", "action": "SELL"},
        ]
        res = session.run_tests("pt_br")
        self.assertTrue(res.passed)
        self.assertEqual(res.mastery_rank, "B")
        self.assertTrue(session.build_completion_payload()["is_replay"])

    def test_all_mentor_expressions_match_mvp_inventory(self):
        valid_expressions = {
            "yara": {"neutral", "smug", "blush", "shock", "explaining", "happy"},
            "lia": {"neutral", "excited", "grin", "panic", "explaining"},
        }
        session = BackpackFilterSession()

        # Pretest state
        mentor, expr, _ = session.mentor_panel.content("pt_br")
        self.assertIn(expr, valid_expressions[mentor])

        # All 3 hint tiers
        for _ in range(3):
            session.request_hint("pt_br")
            mentor, expr, _ = session.mentor_panel.content("pt_br")
            self.assertIn(expr, valid_expressions[mentor])

        # Failure + Pass states
        sample_rule_sets = (
            [],
            [{"condition": "BAD", "action": "BAD"}],
            [{"condition": "ELSE", "action": "SELL"}, {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"}],
            session.engine.default_submission(),
            [{"condition": 'rarity == "SSR"', "action": "KEEP"}, {"condition": "ELSE", "action": "SELL"}],
            [{"condition": 'rarity == "SSR"', "action": "LOCK_SSR"}],
            [{"condition": 'rarity == "SSR"', "action": "LOCK_SSR"}, {"condition": "ELSE", "action": "KEEP"}],
            [
                {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
                {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
                {"condition": "ELSE", "action": "SELL"},
            ],
        )
        for rules in sample_rule_sets:
            for tier in (0, 3):
                result = session.engine.evaluate(rules, language="pt_br", max_hint_tier=tier)
                self.assertIn(result.mentor_expression, valid_expressions[result.mentor_id])

    def test_row_feedback_anim_classifies_pass_fail_ssr_trash_and_dirty_guard(self):
        session = BackpackFilterSession()
        # Before running tests, every row stays static
        for row in session.results.rows():
            self.assertEqual(session.results.row_anim(row), ROW_ANIM_NONE)

        # With the ELSE last, the starter sells SSR (ssr_trash), fails SR (fail), and passes C/R (pass)
        session.move_down(1)
        session.run_tests("pt_br")
        anims_by_rarity = {row.rarity: session.results.row_anim(row) for row in session.results.rows()}
        self.assertEqual(anims_by_rarity["SSR"], ROW_ANIM_SSR_TRASH)
        self.assertEqual(anims_by_rarity["SR"], ROW_ANIM_FAIL)
        self.assertEqual(anims_by_rarity["R"], ROW_ANIM_PASS)
        self.assertEqual(anims_by_rarity["C"], ROW_ANIM_PASS)

        # Editing a rule marks session dirty and pauses row animations until retested
        session.choose_line_option("action_0", "KEEP")
        for row in session.results.rows():
            self.assertEqual(session.results.row_anim(row), ROW_ANIM_NONE)

    def test_dirty_state_misplaced_else_and_mentor_panel_tones(self):
        session = BackpackFilterSession()
        self.assertFalse(session.has_untested_edits)
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_NEUTRAL)

        # With the ELSE last, the starter rules trigger SSR_SOLD -> error tone
        session.move_down(1)
        session.run_tests("pt_br")
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_ERROR)
        self.assertFalse(session.has_structural_order_error)

        # Requesting hint switches tone to hint
        session.request_hint("pt_br")
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_HINT)

        # Placing ELSE at slot 0 triggers structural order error and flags slot 0 only
        session.rules[0] = {"condition": "ELSE", "action": "SELL"}
        session.rules[1] = {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"}
        session.rules[2] = {"condition": 'rarity in ("R", "SR")', "action": "KEEP"}
        session.run_tests("pt_br")
        self.assertTrue(session.has_structural_order_error)
        self.assertTrue(session.is_misplaced_else_slot(0))
        self.assertFalse(session.is_misplaced_else_slot(1))
        self.assertFalse(session.is_misplaced_else_slot(2))

        # Solving properly switches tone to pass; editing after pass switches to stale
        session.rules[0] = {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"}
        session.rules[1] = {"condition": 'rarity in ("R", "SR")', "action": "KEEP"}
        session.rules[2] = {"condition": "ELSE", "action": "SELL"}
        session.run_tests("pt_br")
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_PASS)
        self.assertFalse(session.has_untested_edits)

        session.choose_line_option("action_0", "KEEP")
        self.assertTrue(session.has_untested_edits)
        self.assertEqual(session.mentor_panel.tone, PANEL_TONE_STALE)
        self.assertFalse(session.mentor_panel.should_shake)


if __name__ == "__main__":
    unittest.main()
