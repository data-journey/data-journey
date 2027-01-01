"""Gera os efeitos sonoros do jogo (`game/audio/sfx/*.ogg`) por síntese, só com a biblioteca padrão.

Cada efeito é uma lista de notas em `SOUND_EFFECTS`: para mudar um som, ajuste as notas e rode de novo.
Precisa do `ffmpeg` (com libvorbis) no PATH para gravar em OGG; o resultado é conteúdo original do projeto.

Uso:
    python tools/make_sfx.py                 # todos
    python tools/make_sfx.py --only click    # só um
"""

import argparse
import math
import random
import shutil
import struct
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import REPO_ROOT

SFX_DIR = REPO_ROOT / "game" / "audio" / "sfx"
SAMPLE_RATE = 44100
MAX_SAMPLE = 32767
VORBIS_QUALITY = "4"
ENCODE_TIMEOUT_SECONDS = 30
## Subida e descida curtas em cada nota: sem elas o som começa ou termina com um estalo.
ATTACK_SECONDS = 0.004
RELEASE_SECONDS = 0.02
EXIT_OK = 0
EXIT_FAILED = 1

## Volume relativo de cada harmônico (1º = a própria nota): define o timbre.
PURE = (1.0,)
BELL = (1.0, 0.35, 0.18)
REED = (1.0, 0.0, 0.33, 0.0, 0.2)
MOTOR = (0.30, 0.18, 0.12, 0.08)

## Chuva: um chiado grave e contínuo, com gotas soltas por cima. Repete sem emenda.
RAIN_NAME = "soft_rain"
RAIN_SECONDS = 12
RAIN_PEAK = 0.30
RAIN_SEED = 7
## Quanto do chiado passa por amostra: menor é mais abafado, como chuva do outro lado do vidro.
RAIN_SMOOTHING = 0.12
RAIN_DROPS = 90
RAIN_DROP_GAIN = 0.25
RAIN_DROP_PITCHES = (1400.0, 2600.0)


@dataclass(frozen=True)
class Note:
    """Uma nota: quando começa, quanto dura, de que frequência a que frequência vai e como some."""

    start: float
    duration: float
    pitch: float
    end_pitch: float | None = None
    decay: float = 6.0
    timbre: tuple[float, ...] = BELL


@dataclass(frozen=True)
class SoundEffect:
    """As notas de um efeito e o pico de volume dele (0 a 1)."""

    notes: tuple[Note, ...]
    peak: float


SOUND_EFFECTS: dict[str, SoundEffect] = {
    # Toque seco e baixo: toca em todo botão, então não pode cansar.
    "click": SoundEffect((Note(0.0, 0.06, 1500.0, 1000.0, decay=70.0, timbre=PURE),), peak=0.22),
    # Dó, mi, sol, dó subindo: testes verdes.
    "pass": SoundEffect(
        (
            Note(0.00, 0.35, 523.25),
            Note(0.09, 0.35, 659.25),
            Note(0.18, 0.35, 783.99),
            Note(0.27, 0.60, 1046.50, decay=5.0),
        ),
        peak=0.45,
    ),
    # Duas notas que escorregam para baixo, de desenho animado: erro sem bronca.
    "fail": SoundEffect(
        (
            Note(0.00, 0.20, 311.13, 293.66, decay=3.0, timbre=REED),
            Note(0.20, 0.45, 277.18, 196.00, decay=4.0, timbre=REED),
        ),
        peak=0.25,
    ),
    # Dois bipes duplos, como notificação de monitoramento.
    "alert": SoundEffect(
        (
            Note(0.00, 0.12, 880.00, decay=4.0),
            Note(0.14, 0.12, 659.25, decay=4.0),
            Note(0.36, 0.12, 880.00, decay=4.0),
            Note(0.50, 0.20, 659.25, decay=6.0),
        ),
        peak=0.42,
    ),
    # Brilho agudo e curto: ganhou afinidade.
    "affinity": SoundEffect(
        (
            Note(0.00, 0.30, 1318.51, decay=9.0),
            Note(0.07, 0.30, 1661.22, decay=9.0),
            Note(0.14, 0.50, 1975.53, decay=7.0),
        ),
        peak=0.40,
    ),
    # Duas notas curtas e redondas, bem mais discretas que o alerta: chegou mensagem no NekoSlack.
    "chat_message": SoundEffect(
        (
            Note(0.00, 0.16, 698.46, decay=14.0, timbre=PURE),
            Note(0.09, 0.26, 1046.50, decay=12.0, timbre=PURE),
        ),
        peak=0.25,
    ),
    # Um sinal só e o motor da porta deslizando.
    "elevator_ding": SoundEffect(
        (
            Note(0.00, 0.90, 1174.66, decay=5.0),
            Note(0.70, 1.30, 62.0, 48.0, decay=1.5, timbre=MOTOR),
        ),
        peak=0.35,
    ),
}

EFFECT_NAMES = (*SOUND_EFFECTS, RAIN_NAME)


def envelope(elapsed: float, note: Note) -> float:
    """Volume da nota num instante: sobe rápido, cai aos poucos e fecha em zero."""
    attack = min(1.0, elapsed / ATTACK_SECONDS)
    release = min(1.0, (note.duration - elapsed) / RELEASE_SECONDS)
    return attack * release * math.exp(-note.decay * elapsed)


def note_samples(note: Note) -> list[float]:
    """Amostras de uma nota; a fase é acumulada para o escorregar de frequência não estalar."""
    end_pitch = note.pitch if note.end_pitch is None else note.end_pitch
    count = round(note.duration * SAMPLE_RATE)
    samples, phase = [], 0.0
    for index in range(count):
        wave = sum(gain * math.sin(phase * order) for order, gain in enumerate(note.timbre, 1))
        samples.append(wave * envelope(index / SAMPLE_RATE, note))
        phase += math.tau * (note.pitch + (end_pitch - note.pitch) * index / count) / SAMPLE_RATE
    return samples


def render(effect: SoundEffect) -> list[float]:
    """Soma as notas e ajusta o volume para o pico pedido."""
    mix = [0.0] * round(max(note.start + note.duration for note in effect.notes) * SAMPLE_RATE + 1)
    for note in effect.notes:
        first = round(note.start * SAMPLE_RATE)
        for offset, sample in enumerate(note_samples(note)):
            mix[first + offset] += sample
    loudest = max(abs(sample) for sample in mix)
    return [sample * effect.peak / loudest for sample in mix]


def render_rain() -> list[float]:
    """Chuva em loop: o chiado dá duas voltas no filtro e as gotas do fim continuam no começo."""
    source = random.Random(RAIN_SEED)
    noise = [source.uniform(-1.0, 1.0) for _ in range(RAIN_SECONDS * SAMPLE_RATE)]
    mix, level = [0.0] * len(noise), 0.0
    for index, sample in enumerate(noise * 2):
        level += RAIN_SMOOTHING * (sample - level)
        mix[index % len(mix)] = level
    for _ in range(RAIN_DROPS):
        first, gain = source.randrange(len(mix)), source.uniform(0.0, RAIN_DROP_GAIN)
        drop = Note(0.0, 0.05, source.uniform(*RAIN_DROP_PITCHES), decay=90.0, timbre=PURE)
        for offset, sample in enumerate(note_samples(drop)):
            mix[(first + offset) % len(mix)] += sample * gain
    loudest = max(abs(sample) for sample in mix)
    return [sample * RAIN_PEAK / loudest for sample in mix]


def render_by_name(name: str) -> list[float]:
    return render_rain() if name == RAIN_NAME else render(SOUND_EFFECTS[name])


def encode_ogg(samples: list[float], output: Path, ffmpeg: str) -> None:
    """Grava as amostras (mono, 16 bits) em OGG Vorbis."""
    pcm = struct.pack(f"<{len(samples)}h", *(round(sample * MAX_SAMPLE) for sample in samples))
    source = ["-f", "s16le", "-ar", str(SAMPLE_RATE), "-ac", "1", "-i", "pipe:0"]
    target = ["-c:a", "libvorbis", "-q:a", VORBIS_QUALITY, "-fflags", "+bitexact", "-flags:a", "+bitexact"]
    command = [ffmpeg, "-y", "-loglevel", "error", *source, *target, str(output)]
    subprocess.run(command, input=pcm, check=True, timeout=ENCODE_TIMEOUT_SECONDS)


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Gera os efeitos sonoros do jogo")
    parser.add_argument("--only", choices=EFFECT_NAMES, action="append", help="só este efeito (pode repetir)")
    options = parser.parse_args(arguments)
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        print("ffmpeg não encontrado no PATH", file=sys.stderr)
        return EXIT_FAILED
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    for name in options.only or EFFECT_NAMES:
        output = SFX_DIR / f"{name}.ogg"
        encode_ogg(render_by_name(name), output, ffmpeg)
        print(f"{output.relative_to(REPO_ROOT)}: {output.stat().st_size} bytes")
    return EXIT_OK


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
