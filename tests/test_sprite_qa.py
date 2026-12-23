"""Unit tests for the cross-platform pure-Python sprite consistency QA tool."""

import os
import sys
import unittest

TOOLS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "tools"))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from verify_sprite_consistency import (
    MODE_EXPRESSION,
    MODE_POSE,
    evaluate_sprite_consistency,
)

CHAR_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "game", "images", "characters")
)


class TestSpriteConsistencyQa(unittest.TestCase):
    def test_yara_expression_passes_strict_consistency(self):
        base = os.path.join(CHAR_DIR, "yara_neutral.png")
        cand = os.path.join(CHAR_DIR, "yara_blush.png")
        if not (os.path.exists(base) and os.path.exists(cand)):
            self.skipTest("Yara sprite PNGs not present.")

        report = evaluate_sprite_consistency(base, cand, mode=MODE_EXPRESSION)
        self.assertTrue(report.passed, report.summary)
        self.assertGreaterEqual(report.silhouette_iou, 0.96)
        self.assertLessEqual(report.body_mae, 12.0)
        self.assertGreaterEqual(report.face_mae, 2.5)
        self.assertEqual(report.chroma_residue_pixels, 0)

    def test_identical_image_fails_expression_mode_because_face_did_not_change(self):
        base = os.path.join(CHAR_DIR, "yara_neutral.png")
        if not os.path.exists(base):
            self.skipTest("Yara base sprite not present.")

        report = evaluate_sprite_consistency(base, base, mode=MODE_EXPRESSION)
        self.assertFalse(report.passed)
        self.assertEqual(report.face_mae, 0.0)

    def test_pose_mode_validates_alpha_and_zero_chroma_without_requiring_same_pose(self):
        base = os.path.join(CHAR_DIR, "lia_neutral.png")
        cand = os.path.join(CHAR_DIR, "lia_panic.png")
        if not (os.path.exists(base) and os.path.exists(cand)):
            self.skipTest("Lia sprite PNGs not present.")

        report = evaluate_sprite_consistency(base, cand, mode=MODE_POSE)
        self.assertTrue(report.passed, report.summary)
        self.assertEqual(report.chroma_residue_pixels, 0)


if __name__ == "__main__":
    unittest.main()
