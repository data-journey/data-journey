"""Gera as músicas de fundo (`game/audio/bgm/*.ogg`) por síntese, só com a biblioteca padrão.

São trilhas próprias e provisórias: servem ao playtest e podem ser trocadas por outro `.ogg` no mesmo caminho.
O fim de cada nota que passa do último compasso volta para o começo: por isso o loop não tem emenda.
Precisa do `ffmpeg` (com libvorbis) no PATH.

Uso:
    python tools/make_bgm.py                          # todas (cerca de 15 s)
    python tools/make_bgm.py --only challenge_focus   # só uma
"""

import argparse
import math
import random
import shutil
import subprocess
import sys
from array import array
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from functools import cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import REPO_ROOT

BGM_DIR = REPO_ROOT / "game" / "audio" / "bgm"
## Timbres macios quase não têm agudos: sintetizar em 22 kHz corta o tempo pela metade e o ffmpeg converte.
SYNTH_RATE = 22050
OUTPUT_RATE = "44100"
MAX_SAMPLE = 32767
VORBIS_QUALITY = "4"
ENCODE_TIMEOUT_SECONDS = 60
BEATS_PER_BAR = 4
CONCERT_A_MIDI = 69
CONCERT_A_HZ = 440.0
SEMITONES = 12
RELEASE_SECONDS = 0.08
NOISE_SEED = 7
EXIT_OK = 0
EXIT_FAILED = 1


@dataclass(frozen=True)
class Instrument:
    """Timbre: volume de cada harmônico, ataque, queda, volume e posição (-1 esquerda, 1 direita)."""

    harmonics: tuple[float, ...]
    attack: float
    decay: float
    gain: float
    pan: float = 0.0
    is_noise: bool = False


PIANO = Instrument((1.0, 0.45, 0.12, 0.06), attack=0.006, decay=2.2, gain=0.16, pan=-0.25)
BASS = Instrument((1.0, 0.30, 0.08), attack=0.012, decay=1.6, gain=0.42)
LEAD = Instrument((1.0, 0.12, 0.20), attack=0.010, decay=3.0, gain=0.24, pan=0.30)
PAD = Instrument((1.0, 0.20), attack=0.350, decay=0.35, gain=0.09, pan=0.15)
KICK = Instrument((1.0,), attack=0.003, decay=16.0, gain=0.42)
HAT = Instrument((), attack=0.001, decay=55.0, gain=0.05, pan=0.20, is_noise=True)
KICK_PITCH = 33
HAT_PITCH = 0

## Uma nota do arranjo: (tempo a partir do início, altura MIDI, duração em tempos, instrumento)
Event = tuple[float, int, float, Instrument]
## Um compasso de melodia: (tempo dentro do compasso, altura MIDI, duração em tempos)
MelodyBar = tuple[tuple[float, int, float], ...]


@dataclass(frozen=True)
class Track:
    """Uma música: andamento, acordes (baixo + vozes) por compasso, melodia, ritmo e pico de volume."""

    bpm: int
    chords: tuple[tuple[int, ...], ...]
    melody: tuple[MelodyBar, ...]
    comp_beats: tuple[tuple[float, float], ...]
    bass_beats: tuple[tuple[float, int, float], ...]
    kick_beats: tuple[float, ...]
    hat_beats: tuple[float, ...]
    peak: float

    @property
    def loop_beats(self) -> int:
        return len(self.melody) * BEATS_PER_BAR

    @property
    def loop_seconds(self) -> float:
        return self.loop_beats * 60 / self.bpm


REST: MelodyBar = ()

F_MAJ7, G_6 = (41, 57, 60, 64), (43, 59, 62, 64)
E_MIN7, A_MIN7 = (40, 59, 62, 67), (45, 60, 64, 67)
C_MAJ7, D_MIN7 = (36, 59, 64, 67), (38, 60, 65, 69)
A_MIN = (45, 57, 60, 64)

OFFICE_THEME: tuple[MelodyBar, ...] = (
    ((0, 69, 1), (1.5, 72, 0.5), (2, 76, 1.5)),
    ((0, 74, 1), (1.5, 71, 0.5), (2, 67, 1.5)),
    ((0, 71, 1), (1.5, 74, 0.5), (2, 79, 1), (3, 76, 1)),
    ((0, 72, 2), (3, 69, 0.5), (3.5, 71, 0.5)),
)
OFFICE_ANSWER: tuple[MelodyBar, ...] = (
    ((0, 72, 0.5), (0.5, 76, 0.5), (1.5, 77, 1), (3, 76, 0.5)),
    ((0, 74, 1.5), (2, 71, 0.5), (2.5, 74, 1)),
    ((0, 76, 1), (1.5, 79, 0.5), (2, 72, 1.5)),
    ((1, 67, 0.5), (1.5, 69, 0.5), (2, 72, 1.5)),
)
FOCUS_THEME: tuple[MelodyBar, ...] = (
    ((0.5, 77, 0.5), (1, 76, 1), (2.5, 72, 1)),
    ((1, 74, 1), (2.5, 71, 1.5)),
    ((0.5, 72, 0.5), (1, 76, 1.5)),
    ((2, 69, 0.5), (2.5, 72, 1.5)),
)
FOCUS_ANSWER: tuple[MelodyBar, ...] = (
    ((0, 69, 1.5), (2.5, 72, 1)),
    ((0.5, 71, 1), (2, 67, 1.5)),
    ((1, 67, 0.5), (1.5, 71, 0.5), (2, 72, 2)),
    REST,
)
FOUR_BARS_OF_REST = (REST,) * 4
NIGHT_THEME: tuple[MelodyBar, ...] = (
    ((1, 72, 2.5),),
    ((2, 71, 1.5),),
    ((0.5, 67, 3),),
    REST,
)
NIGHT_ANSWER: tuple[MelodyBar, ...] = (
    ((1, 76, 2.5),),
    ((1.5, 74, 1), (3, 72, 1)),
    ((0.5, 69, 3),),
    REST,
)
INCIDENT_THEME: tuple[MelodyBar, ...] = (
    ((0.5, 69, 0.5), (1.5, 72, 0.5), (2.5, 71, 1.5)),
    ((0.5, 69, 0.5), (1.5, 74, 0.5), (2.5, 72, 1.5)),
    ((0.5, 69, 0.5), (1.5, 72, 0.5), (2.5, 77, 1.5)),
    ((1, 76, 2.5),),
)
INCIDENT_ANSWER: tuple[MelodyBar, ...] = (
    ((2, 64, 1.5),),
    ((2, 65, 1.5),),
    ((1, 69, 0.5), (2, 72, 1.5)),
    ((0.5, 71, 1), (2, 67, 1.5)),
)

TRACKS: dict[str, Track] = {
    # Escritório e menu principal: leve, com balanço, para tocar atrás dos diálogos.
    "office_slice_of_life": Track(
        bpm=104,
        chords=(F_MAJ7, G_6, E_MIN7, A_MIN7, F_MAJ7, G_6, C_MAJ7, A_MIN7),
        melody=(
            *OFFICE_THEME,
            *OFFICE_ANSWER,
            *FOUR_BARS_OF_REST,
            *OFFICE_ANSWER,
            *OFFICE_THEME,
            *FOUR_BARS_OF_REST,
            *OFFICE_THEME,
            *OFFICE_ANSWER,
        ),
        comp_beats=((0, 0.9), (1.5, 0.45), (2.5, 0.9)),
        bass_beats=((0, 0, 1.2), (1.5, 0, 0.5), (2, 7, 1), (3.5, 0, 0.5)),
        kick_beats=(0, 2),
        hat_beats=(0.5, 1, 1.5, 2.5, 3, 3.5),
        peak=0.62,
    ),
    # Desafios: devagar e com poucas notas, para não disputar atenção com a leitura do código.
    "challenge_focus": Track(
        bpm=80,
        chords=(D_MIN7, G_6, C_MAJ7, A_MIN7),
        melody=(
            *FOCUS_THEME,
            *FOUR_BARS_OF_REST,
            *FOCUS_ANSWER,
            *FOCUS_THEME,
            *FOUR_BARS_OF_REST,
            *FOCUS_ANSWER,
            *FOUR_BARS_OF_REST,
        ),
        comp_beats=((0, 1.8), (2.5, 1.2)),
        bass_beats=((0, 0, 1.8), (2.5, 0, 1.2)),
        kick_beats=(0, 2.5),
        hat_beats=(1, 3),
        peak=0.78,
    ),
    # Madrugada: muito espaço entre as notas, morna, sem bateria.
    "quiet_night": Track(
        bpm=60,
        chords=(F_MAJ7, C_MAJ7, A_MIN7, G_6),
        melody=(
            *NIGHT_THEME,
            *FOUR_BARS_OF_REST,
            *NIGHT_ANSWER,
            *NIGHT_THEME,
            *FOUR_BARS_OF_REST,
            *NIGHT_ANSWER,
        ),
        comp_beats=((0, 3.5),),
        bass_beats=((0, 0, 3.5),),
        kick_beats=(),
        hat_beats=(),
        peak=0.5,
    ),
    # Incidente da sexta: pulso de relógio em tom menor, tenso e baixo, sem virar perigo.
    "friday_incident": Track(
        bpm=92,
        chords=(A_MIN, D_MIN7, F_MAJ7, E_MIN7),
        melody=(
            *INCIDENT_THEME,
            *FOUR_BARS_OF_REST,
            *INCIDENT_ANSWER,
            *INCIDENT_THEME,
            *FOUR_BARS_OF_REST,
            *INCIDENT_ANSWER,
        ),
        comp_beats=((0, 3.2),),
        bass_beats=((0, 0, 0.4), (1, 0, 0.4), (2, 0, 0.4), (3, 0, 0.4)),
        kick_beats=(0,),
        hat_beats=(0.5, 1.5, 2.5, 3.5),
        peak=0.6,
    ),
}


def arrange(track: Track) -> list[Event]:
    """Transforma acordes, melodia e ritmo na lista de notas do loop inteiro."""
    events: list[Event] = []
    for bar, melody_bar in enumerate(track.melody):
        start = bar * BEATS_PER_BAR
        root, *voices = track.chords[bar % len(track.chords)]
        events += [(start, voice, BEATS_PER_BAR, PAD) for voice in voices]
        events += [(start + beat, voice, length, PIANO) for beat, length in track.comp_beats for voice in voices]
        events += [(start + beat, root + interval, length, BASS) for beat, interval, length in track.bass_beats]
        events += [(start + beat, KICK_PITCH, 0.5, KICK) for beat in track.kick_beats]
        events += [(start + beat, HAT_PITCH, 0.25, HAT) for beat in track.hat_beats]
        events += [(start + beat, pitch, length, LEAD) for beat, pitch, length in melody_bar]
    return events


def midi_to_hz(pitch: int) -> float:
    return CONCERT_A_HZ * 2 ** ((pitch - CONCERT_A_MIDI) / SEMITONES)


@cache
def note_samples(pitch: int, seconds: float, instrument: Instrument) -> tuple[float, ...]:
    """Amostras de uma nota. Notas iguais se repetem muito no arranjo, por isso o cache."""
    count = round((seconds + RELEASE_SECONDS) * SYNTH_RATE)
    noise = random.Random(NOISE_SEED)
    step = math.tau * midi_to_hz(pitch) / SYNTH_RATE
    samples = []
    for index in range(count):
        elapsed = index / SYNTH_RATE
        attack = min(1.0, elapsed / instrument.attack)
        release = min(1.0, (count - 1 - index) / (RELEASE_SECONDS * SYNTH_RATE))
        volume = instrument.gain * attack * release * math.exp(-instrument.decay * elapsed)
        if instrument.is_noise:
            wave = noise.uniform(-1.0, 1.0)
        else:
            wave = sum(gain * math.sin(step * index * order) for order, gain in enumerate(instrument.harmonics, 1))
        samples.append(wave * volume)
    return tuple(samples)


def mix_loop(events: list[Event], bpm: int, loop_beats: int) -> tuple[list[float], list[float]]:
    """Soma as notas em dois canais; o que passa do fim do loop continua no começo dele."""
    beat_seconds = 60 / bpm
    total = round(loop_beats * beat_seconds * SYNTH_RATE)
    left, right = [0.0] * total, [0.0] * total
    for beat, pitch, length, instrument in events:
        first = round(beat * beat_seconds * SYNTH_RATE)
        left_gain, right_gain = 1 - max(0.0, instrument.pan), 1 + min(0.0, instrument.pan)
        for offset, sample in enumerate(note_samples(pitch, length * beat_seconds, instrument)):
            position = (first + offset) % total
            left[position] += sample * left_gain
            right[position] += sample * right_gain
    return left, right


def to_pcm(left: list[float], right: list[float], peak: float) -> bytes:
    """Intercala os canais em 16 bits, com o volume ajustado para o pico pedido."""
    loudest = max(abs(sample) for channel in (left, right) for sample in channel)
    scale = peak * MAX_SAMPLE / loudest
    pcm = array("h", bytes(4 * len(left)))
    pcm[0::2] = array("h", (round(sample * scale) for sample in left))
    pcm[1::2] = array("h", (round(sample * scale) for sample in right))
    if sys.byteorder == "big":
        pcm.byteswap()
    return pcm.tobytes()


def build(name: str, ffmpeg: str) -> Path:
    """Compõe e grava uma música."""
    track = TRACKS[name]
    pcm = to_pcm(*mix_loop(arrange(track), track.bpm, track.loop_beats), track.peak)
    output = BGM_DIR / f"{name}.ogg"
    source = ["-f", "s16le", "-ar", str(SYNTH_RATE), "-ac", "2", "-i", "pipe:0", "-ar", OUTPUT_RATE]
    target = ["-c:a", "libvorbis", "-q:a", VORBIS_QUALITY, "-fflags", "+bitexact", "-flags:a", "+bitexact"]
    command = [ffmpeg, "-y", "-loglevel", "error", *source, *target, str(output)]
    subprocess.run(command, input=pcm, check=True, timeout=ENCODE_TIMEOUT_SECONDS)
    return output


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Gera as músicas de fundo do jogo")
    parser.add_argument("--only", choices=TRACKS, action="append", help="só esta música (pode repetir)")
    names = parser.parse_args(arguments).only or list(TRACKS)
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        print("ffmpeg não encontrado no PATH", file=sys.stderr)
        return EXIT_FAILED
    BGM_DIR.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=len(names)) as pool:
        for output in pool.map(build, names, [ffmpeg] * len(names)):
            print(f"{output.relative_to(REPO_ROOT)}: {output.stat().st_size} bytes")
    return EXIT_OK


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
