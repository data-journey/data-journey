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

CHAR_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game", "images", "characters"))


## Expressões disponíveis em game/images/characters/ (validadas contra o neutral de cada personagem)
SPRITE_SET = {
    "yara": ("smug", "blush", "shock", "explaining", "happy", "sad"),
    "lia": ("excited", "grin", "panic", "explaining", "blush", "sad"),
    "dalva": ("grin", "stern", "quiet"),
    "iris": ("explaining", "happy", "panic", "blush", "sad"),
    "maya": ("explaining", "happy", "shock", "blush", "sad"),
}

SINGLE_POSE_SPRITES = ("visitor_back.png",)


class CharacterPoseQa:
    """Lote de poses de uma personagem: 1 classe cada, para rodarem em processos separados."""

    character = ""

    def test_every_sprite_passes_pose_qa_against_neutral(self):
        """Poses dinâmicas: mesma tela do `neutral`, alpha válido e zero resíduo de chroma."""
        base = os.path.join(CHAR_DIR, f"{self.character}_neutral.png")
        for expression in SPRITE_SET[self.character]:
            cand = os.path.join(CHAR_DIR, f"{self.character}_{expression}.png")
            with self.subTest(sprite=f"{self.character} {expression}"):
                if not (os.path.exists(base) and os.path.exists(cand)):
                    self.skipTest(f"{self.character} sprite PNGs not present.")
                report = evaluate_sprite_consistency(base, cand, mode=MODE_POSE)
                self.assertTrue(report.passed, report.summary)
                self.assertEqual(report.chroma_residue_pixels, 0)


class TestYaraPoses(CharacterPoseQa, unittest.TestCase):
    character = "yara"


class TestLiaPoses(CharacterPoseQa, unittest.TestCase):
    character = "lia"


class TestDalvaPoses(CharacterPoseQa, unittest.TestCase):
    character = "dalva"


class TestIrisPoses(CharacterPoseQa, unittest.TestCase):
    character = "iris"


class TestMayaPoses(CharacterPoseQa, unittest.TestCase):
    character = "maya"


class TestSingleSprites(unittest.TestCase):
    def test_standalone_sprites_have_valid_alpha_and_zero_chroma(self):
        for filename in SINGLE_POSE_SPRITES:
            path = os.path.join(CHAR_DIR, filename)
            with self.subTest(sprite=filename):
                if not os.path.exists(path):
                    self.skipTest(f"{filename} not present.")
                report = evaluate_sprite_consistency(path, path, mode=MODE_POSE)
                self.assertTrue(report.passed, report.summary)
                self.assertEqual(report.chroma_residue_pixels, 0)


class TestSpriteConsistencyQa(unittest.TestCase):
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
