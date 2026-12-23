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


## Expressões usadas pelo roteiro (game/images/placeholders.rpy)
SPRITE_SET = {
    "yara": ("smug", "blush", "shock", "explaining", "happy"),
    "lia": ("excited", "grin", "panic", "explaining"),
}


class TestSpriteConsistencyQa(unittest.TestCase):
    def test_every_character_sprite_passes_pose_qa_against_neutral(self):
        """Lote de poses dinâmicas: mesma tela do `neutral`, alpha válido e zero resíduo de chroma."""
        for character, expressions in SPRITE_SET.items():
            base = os.path.join(CHAR_DIR, f"{character}_neutral.png")
            for expression in expressions:
                cand = os.path.join(CHAR_DIR, f"{character}_{expression}.png")
                with self.subTest(sprite=f"{character} {expression}"):
                    if not (os.path.exists(base) and os.path.exists(cand)):
                        self.skipTest(f"{character} sprite PNGs not present.")
                    report = evaluate_sprite_consistency(base, cand, mode=MODE_POSE)
                    self.assertTrue(report.passed, report.summary)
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
