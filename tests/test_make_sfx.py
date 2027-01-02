"""Efeitos sonoros: o gerador, os arquivos no repositório e os caminhos que o jogo usa."""

import re
import sys
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import make_sfx
from qa_common import REPO_ROOT

MAX_EFFECT_SECONDS = 2.1
MAX_SEAM = 0.1
SILENCE = 0.001
OGG_MAGIC = b"OggS"


class TestMakeSfx(unittest.TestCase):
    def test_effects_are_short_and_keep_the_asked_peak(self):
        for name, effect in make_sfx.SOUND_EFFECTS.items():
            with self.subTest(effect=name):
                samples = make_sfx.render(effect)
                self.assertLessEqual(len(samples) / make_sfx.SAMPLE_RATE, MAX_EFFECT_SECONDS)
                self.assertAlmostEqual(max(abs(sample) for sample in samples), effect.peak)

    def test_effects_start_and_end_in_silence(self):
        """Sem isso, o som estala."""
        for name, effect in make_sfx.SOUND_EFFECTS.items():
            with self.subTest(effect=name):
                samples = make_sfx.render(effect)
                self.assertLess(abs(samples[0]), SILENCE)
                self.assertLess(abs(samples[-1]), SILENCE)

    def test_rain_repeats_without_a_seam(self):
        rain = make_sfx.render_rain()
        self.assertAlmostEqual(max(abs(sample) for sample in rain), make_sfx.RAIN_PEAK)
        self.assertLess(abs(rain[-1] - rain[0]), MAX_SEAM)

    def test_game_paths_match_the_generated_files(self):
        script = (REPO_ROOT / "game" / "sound.rpy").read_text(encoding="utf-8")
        used = set(re.findall(r'"audio/sfx/(\w+)\.ogg"', script))
        self.assertEqual(used, set(make_sfx.EFFECT_NAMES))
        for name in used:
            with self.subTest(effect=name):
                self.assertEqual((make_sfx.SFX_DIR / f"{name}.ogg").read_bytes()[:4], OGG_MAGIC)


if __name__ == "__main__":
    unittest.main()
