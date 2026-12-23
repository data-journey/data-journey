"""Unit tests for failed-attempt tracking and defensive completion payload readers (GAP-A1)."""

import os
import sys
import unittest

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.challenges.backpack_filter.session import BackpackFilterSession
from engines.core.contracts import (
    PAYLOAD_FAILED_ATTEMPTS,
    PAYLOAD_MAX_HINT_TIER,
    read_failed_attempts,
    read_max_hint_tier,
)

VALID_RULES = (
    {"condition": 'rarity == "SSR"', "action": "LOCK_SSR"},
    {"condition": 'rarity in ("R", "SR")', "action": "KEEP"},
    {"condition": "ELSE", "action": "SELL"},
)


def apply_valid_rules(session):
    """Overwrite the starter draft with the known-correct three-rule solution."""
    session.rules = [dict(rule) for rule in VALID_RULES]


class TestFailedAttempts(unittest.TestCase):
    def test_first_try_success_has_zero_failed_attempts(self):
        session = BackpackFilterSession()
        apply_valid_rules(session)
        session.run_tests("pt_br")

        payload = session.build_completion_payload()
        self.assertEqual(payload[PAYLOAD_FAILED_ATTEMPTS], 0)
        self.assertEqual(read_failed_attempts(payload), 0)

    def test_failed_draft_then_success_counts_only_failures(self):
        session = BackpackFilterSession()
        session.run_tests("pt_br")  # starter draft sells the SSR
        session.run_tests("pt_br")  # still broken
        apply_valid_rules(session)
        session.run_tests("pt_br")

        payload = session.build_completion_payload()
        self.assertEqual(payload["attempts"], 3)
        self.assertEqual(read_failed_attempts(payload), 2)


class TestPayloadReaders(unittest.TestCase):
    def test_reads_valid_values(self):
        payload = {PAYLOAD_MAX_HINT_TIER: 2, PAYLOAD_FAILED_ATTEMPTS: 1}
        self.assertEqual(read_max_hint_tier(payload), 2)
        self.assertEqual(read_failed_attempts(payload), 1)

    def test_invalid_payloads_fall_back_to_zero(self):
        for payload in (None, True, "done", [], {}, {PAYLOAD_MAX_HINT_TIER: "x"}):
            self.assertEqual(read_max_hint_tier(payload), 0)
            self.assertEqual(read_failed_attempts(payload), 0)

    def test_negative_values_are_clamped(self):
        payload = {PAYLOAD_MAX_HINT_TIER: -3, PAYLOAD_FAILED_ATTEMPTS: -1}
        self.assertEqual(read_max_hint_tier(payload), 0)
        self.assertEqual(read_failed_attempts(payload), 0)


if __name__ == "__main__":
    unittest.main()
