"""Músicas de fundo: arranjo, loop sem emenda e os caminhos que o jogo usa."""

import re
import sys
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import make_bgm
from qa_common import REPO_ROOT

MIN_LOOP_SECONDS = 60
OGG_MAGIC = b"OggS"
C_MAJOR = {0, 2, 4, 5, 7, 9, 11}


class TestMakeBgm(unittest.TestCase):
    def test_tracks_are_long_enough_and_stay_in_key(self):
        for name, track in make_bgm.TRACKS.items():
            with self.subTest(track=name):
                self.assertGreaterEqual(track.loop_seconds, MIN_LOOP_SECONDS)
                self.assertEqual(len(track.melody) % len(track.chords), 0)
                pitches = [note[1] for bar in track.melody for note in bar] + [p for c in track.chords for p in c]
                self.assertLessEqual({pitch % 12 for pitch in pitches}, C_MAJOR)

    def test_note_past_the_end_continues_at_the_start(self):
        """É o que deixa o loop sem emenda."""
        beats = 2
        left, _right = make_bgm.mix_loop([(beats - 0.1, 69, 1, make_bgm.BASS)], 120, beats)
        self.assertEqual(len(left), make_bgm.SYNTH_RATE)
        self.assertGreater(max(map(abs, left[: make_bgm.SYNTH_RATE // 10])), 0.1)

    def test_pcm_keeps_the_asked_peak(self):
        pcm = make_bgm.array("h", make_bgm.to_pcm([0.0, 2.0], [0.5, -1.0], 0.5))
        self.assertEqual(max(pcm), round(0.5 * make_bgm.MAX_SAMPLE))

    def test_game_paths_match_the_generated_files(self):
        script = (REPO_ROOT / "game" / "sound.rpy").read_text(encoding="utf-8")
        used = set(re.findall(r'"audio/bgm/(\w+)\.ogg"', script))
        self.assertEqual(used, set(make_bgm.TRACKS))
        for name in used:
            with self.subTest(track=name):
                self.assertEqual((make_bgm.BGM_DIR / f"{name}.ogg").read_bytes()[:4], OGG_MAGIC)


if __name__ == "__main__":
    unittest.main()
