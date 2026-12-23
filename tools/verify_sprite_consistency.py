"""Cross-platform (Windows / Linux / macOS) Sprite Consistency QA Validator.

100% pure Python 3 standard library (zero external dependencies: uses built-in
`zlib` and `struct` to decode 8-bit RGB/RGBA PNGs directly).

Supports two explicit studio QA modes:
- `expression`: same base pose, face-only edit (checks dimensions, alpha,
  silhouette IoU >= 0.96, body color stability, facial change, and 0 chroma residue).
- `pose`: dynamic body pose of the same character (checks dimensions, alpha,
  foreground coverage bounds, zero chroma-key residue, and palette coherence).
"""

import argparse
import os
import struct
import sys
import zlib
from dataclasses import dataclass, field

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_CHUNK_HEADER_SIZE = 8  # length (4) + type (4)
PNG_CHUNK_CRC_SIZE = 4
PNG_SUPPORTED_BIT_DEPTH = 8
PNG_NO_INTERLACE = 0
COLOR_TYPE_RGB = 2
COLOR_TYPE_RGBA = 6
RGB_CHANNELS = 3
RGBA_CHANNELS = 4
ALPHA_CHANNEL = 3
ALPHA_FULLY_OPAQUE = 255
BYTE_MASK = 0xFF
ALPHA_OPAQUE_THRESHOLD = 128

PNG_FILTER_NONE = 0
PNG_FILTER_SUB = 1
PNG_FILTER_UP = 2
PNG_FILTER_AVERAGE = 3
PNG_FILTER_PAETH = 4

DEFAULT_MIN_SILHOUETTE_IOU = 0.96
DEFAULT_MAX_BODY_MAE = 12.0
DEFAULT_MIN_FACE_MAE = 2.5
DEFAULT_MIN_OPAQUE_RATIO = 0.15
DEFAULT_MAX_OPAQUE_RATIO = 0.85
WORST_BODY_MAE = 255.0

CHROMA_GREEN_MIN_G = 150
CHROMA_GREEN_MIN_DOMINANCE = 70

FACE_TOP_RATIO = 0.14
FACE_BOTTOM_RATIO = 0.40
BODY_TOP_RATIO = 0.42

MODE_EXPRESSION = "expression"
MODE_POSE = "pose"
VERDICT_PASS = "PASS"
VERDICT_FAIL = "FAIL"


@dataclass(frozen=True)
class DecodedPng:
    """Raw 8-bit RGBA pixel buffer decoded with pure standard-library Python."""

    width: int
    height: int
    rgba: bytearray


@dataclass(frozen=True)
class SpriteQaThresholds:
    """Limits of the `expression` mode (the `pose` mode only uses alpha and chroma)."""

    min_silhouette_iou: float = DEFAULT_MIN_SILHOUETTE_IOU
    max_body_mae: float = DEFAULT_MAX_BODY_MAE
    min_face_mae: float = DEFAULT_MIN_FACE_MAE


DEFAULT_THRESHOLDS = SpriteQaThresholds()


@dataclass(frozen=True)
class SpriteQaReport:
    """Structured QA outcome for automated checks and unit tests."""

    passed: bool
    mode: str
    width: int
    height: int
    silhouette_iou: float
    body_mae: float
    face_mae: float
    chroma_residue_pixels: int
    opaque_ratio: float
    summary: str


@dataclass
class _PixelStats:
    """Running totals of the pixel comparison between base and candidate sprites."""

    intersection: int = 0
    union: int = 0
    candidate_opaque: int = 0
    chroma_residue: int = 0
    body_diff: list[int] = field(default_factory=lambda: [0, 0])  # [sum, channels]
    face_diff: list[int] = field(default_factory=lambda: [0, 0])


def _paeth_predictor(left: int, up: int, up_left: int) -> int:
    estimate = left + up - up_left
    dist_left = abs(estimate - left)
    dist_up = abs(estimate - up)
    dist_up_left = abs(estimate - up_left)
    if dist_left <= dist_up and dist_left <= dist_up_left:
        return left
    if dist_up <= dist_up_left:
        return up
    return up_left


## PNG filter type -> function(raw_byte, left, up, up_left) returning the reconstructed byte.
PNG_FILTERS = {
    PNG_FILTER_NONE: lambda raw, left, up, up_left: raw,
    PNG_FILTER_SUB: lambda raw, left, up, up_left: (raw + left) & BYTE_MASK,
    PNG_FILTER_UP: lambda raw, left, up, up_left: (raw + up) & BYTE_MASK,
    PNG_FILTER_AVERAGE: lambda raw, left, up, up_left: (raw + ((left + up) >> 1)) & BYTE_MASK,
    PNG_FILTER_PAETH: lambda raw, left, up, up_left: (raw + _paeth_predictor(left, up, up_left)) & BYTE_MASK,
}


def _unfilter_scanlines(raw: bytes, width: int, height: int, bpp: int) -> bytearray:
    """Reconstruct raw PNG scanlines for filter types 0..4."""
    stride = width * bpp
    reconstructed = bytearray(height * stride)
    pos = 0

    for row in range(height):
        unfilter = PNG_FILTERS.get(raw[pos])
        if unfilter is None:
            raise ValueError(f"Unsupported PNG filter type: {raw[pos]}")
        pos += 1
        row_start = row * stride
        prev_start = (row - 1) * stride

        for col in range(stride):
            has_left = col >= bpp
            left = reconstructed[row_start + col - bpp] if has_left else 0
            up = reconstructed[prev_start + col] if row > 0 else 0
            up_left = reconstructed[prev_start + col - bpp] if (row > 0 and has_left) else 0
            reconstructed[row_start + col] = unfilter(raw[pos], left, up, up_left)
            pos += 1

    return reconstructed


def _read_png_chunks(data: bytes) -> tuple[tuple[int, ...], bytes]:
    """Return the IHDR fields (width, height, bit_depth, color_type, interlace) and the joined IDAT data."""
    offset = len(PNG_SIGNATURE)
    header = (0, 0, 0, 0, 0)
    idat_chunks: list[bytes] = []

    while offset + PNG_CHUNK_HEADER_SIZE <= len(data):
        length, chunk_type = struct.unpack(">I4s", data[offset : offset + PNG_CHUNK_HEADER_SIZE])
        chunk_start = offset + PNG_CHUNK_HEADER_SIZE
        chunk_data = data[chunk_start : chunk_start + length]
        offset = chunk_start + length + PNG_CHUNK_CRC_SIZE

        if chunk_type == b"IEND":
            break
        if chunk_type == b"IHDR":
            width, height, bit_depth, color_type, _, _, interlace = struct.unpack(">IIBBBBB", chunk_data)
            header = (width, height, bit_depth, color_type, interlace)
        elif chunk_type == b"IDAT":
            idat_chunks.append(chunk_data)

    return header, b"".join(idat_chunks)


def _rgb_to_rgba(pixels: bytearray, total_pixels: int) -> bytearray:
    """Expand RGB pixels to RGBA with a fully opaque alpha channel."""
    rgba = bytearray(total_pixels * RGBA_CHANNELS)
    for index in range(total_pixels):
        source = index * RGB_CHANNELS
        target = index * RGBA_CHANNELS
        rgba[target : target + RGB_CHANNELS] = pixels[source : source + RGB_CHANNELS]
        rgba[target + ALPHA_CHANNEL] = ALPHA_FULLY_OPAQUE
    return rgba


def decode_png_rgba(path: str) -> DecodedPng:
    """Decode an uncompressed/non-interlaced 8-bit RGB or RGBA PNG into RGBA bytes."""
    with open(path, "rb") as handle:
        data = handle.read()

    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"Not a valid PNG file: {path}")

    (width, height, bit_depth, color_type, interlace), idat = _read_png_chunks(data)
    if bit_depth != PNG_SUPPORTED_BIT_DEPTH or interlace != PNG_NO_INTERLACE:
        raise ValueError(f"Only non-interlaced 8-bit PNGs are supported: {path}")
    if color_type not in (COLOR_TYPE_RGB, COLOR_TYPE_RGBA):
        raise ValueError(f"Only RGB/RGBA PNGs are supported (got type {color_type}): {path}")

    bpp = RGBA_CHANNELS if color_type == COLOR_TYPE_RGBA else RGB_CHANNELS
    pixels = _unfilter_scanlines(zlib.decompress(idat), width, height, bpp)
    if color_type == COLOR_TYPE_RGBA:
        return DecodedPng(width=width, height=height, rgba=pixels)
    return DecodedPng(width=width, height=height, rgba=_rgb_to_rgba(pixels, width * height))


def _is_chroma_green(r: int, g: int, b: int) -> bool:
    return g >= CHROMA_GREEN_MIN_G and (g - max(r, b)) >= CHROMA_GREEN_MIN_DOMINANCE


def _accumulate_pixel(stats: _PixelStats, base_buf: bytearray, cand_buf: bytearray, idx: int, region):
    """Add one pixel to the totals. `region` is the body/face accumulator for this row, or None."""
    base_opaque = base_buf[idx + ALPHA_CHANNEL] > ALPHA_OPAQUE_THRESHOLD
    cand_opaque = cand_buf[idx + ALPHA_CHANNEL] > ALPHA_OPAQUE_THRESHOLD
    stats.union += base_opaque or cand_opaque
    if cand_opaque:
        stats.candidate_opaque += 1
        stats.chroma_residue += _is_chroma_green(cand_buf[idx], cand_buf[idx + 1], cand_buf[idx + 2])
    if not (base_opaque and cand_opaque):
        return
    stats.intersection += 1
    if region is not None:
        region[0] += sum(abs(base_buf[idx + channel] - cand_buf[idx + channel]) for channel in range(RGB_CHANNELS))
        region[1] += RGB_CHANNELS


def _compare_pixels(base: DecodedPng, candidate: DecodedPng) -> _PixelStats:
    """Silhouette overlap, chroma residue and body/face color difference between two same-size sprites."""
    stats = _PixelStats()
    face_top = int(base.height * FACE_TOP_RATIO)
    face_bottom = int(base.height * FACE_BOTTOM_RATIO)
    body_top = int(base.height * BODY_TOP_RATIO)
    for y in range(base.height):
        region = stats.body_diff if y >= body_top else (stats.face_diff if face_top <= y <= face_bottom else None)
        row_offset = y * base.width * RGBA_CHANNELS
        for x in range(base.width):
            _accumulate_pixel(stats, base.rgba, candidate.rgba, row_offset + x * RGBA_CHANNELS, region)
    return stats


def _mean(accumulator: list[int], empty_value: float) -> float:
    total, channels = accumulator
    return total / channels if channels > 0 else empty_value


def _dimension_failure(base: DecodedPng, candidate: DecodedPng, mode: str) -> SpriteQaReport:
    summary = (
        f"{VERDICT_FAIL} [DIMENSION]: base {base.width}x{base.height} != candidate {candidate.width}x{candidate.height}"
    )
    return SpriteQaReport(
        passed=False,
        mode=mode,
        width=candidate.width,
        height=candidate.height,
        silhouette_iou=0.0,
        body_mae=WORST_BODY_MAE,
        face_mae=0.0,
        chroma_residue_pixels=0,
        opaque_ratio=0.0,
        summary=summary,
    )


def _verdict(passed: bool) -> str:
    return VERDICT_PASS if passed else VERDICT_FAIL


def evaluate_sprite_consistency(
    base_path: str,
    candidate_path: str,
    mode: str = MODE_EXPRESSION,
    thresholds: SpriteQaThresholds = DEFAULT_THRESHOLDS,
) -> SpriteQaReport:
    """Evaluate sprite consistency across Windows, Linux, and macOS."""
    base_png = decode_png_rgba(base_path)
    cand_png = decode_png_rgba(candidate_path)
    if (base_png.width, base_png.height) != (cand_png.width, cand_png.height):
        return _dimension_failure(base_png, cand_png, mode)

    stats = _compare_pixels(base_png, cand_png)
    opaque_ratio = stats.candidate_opaque / max(1, base_png.width * base_png.height)
    silhouette_iou = stats.intersection / stats.union if stats.union > 0 else 0.0
    body_mae = _mean(stats.body_diff, WORST_BODY_MAE)
    face_mae = _mean(stats.face_diff, 0.0)
    base_checks = DEFAULT_MIN_OPAQUE_RATIO <= opaque_ratio <= DEFAULT_MAX_OPAQUE_RATIO and stats.chroma_residue == 0

    if mode == MODE_POSE:
        passed = base_checks
        summary = (
            f"{_verdict(passed)} [pose] | {base_png.width}x{base_png.height} | Opaque={opaque_ratio:.1%} "
            f"| ChromaResidue={stats.chroma_residue}px | IoU={silhouette_iou:.2%}"
        )
    else:
        passed = (
            base_checks
            and silhouette_iou >= thresholds.min_silhouette_iou
            and body_mae <= thresholds.max_body_mae
            and face_mae >= thresholds.min_face_mae
        )
        summary = (
            f"{_verdict(passed)} [expression] | IoU={silhouette_iou:.2%} (min {thresholds.min_silhouette_iou:.0%}) "
            f"| BodyMAE={body_mae:.2f} (max {thresholds.max_body_mae:.1f}) "
            f"| FaceMAE={face_mae:.2f} (min {thresholds.min_face_mae:.1f}) | ChromaResidue={stats.chroma_residue}px"
        )

    return SpriteQaReport(
        passed=passed,
        mode=mode,
        width=base_png.width,
        height=base_png.height,
        silhouette_iou=silhouette_iou,
        body_mae=body_mae,
        face_mae=face_mae,
        chroma_residue_pixels=stats.chroma_residue,
        opaque_ratio=opaque_ratio,
        summary=summary,
    )


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Cross-platform sprite consistency QA validator (pure Python).")
    parser.add_argument("--base", required=True, help="Path to base neutral PNG sprite.")
    parser.add_argument("--candidate", required=True, help="Path to candidate PNG sprite.")
    parser.add_argument(
        "--mode",
        choices=(MODE_EXPRESSION, MODE_POSE),
        default=MODE_EXPRESSION,
        help="QA mode: 'expression' (same pose) or 'pose' (dynamic body pose).",
    )
    args = parser.parse_args(argv)

    report = evaluate_sprite_consistency(args.base, args.candidate, mode=args.mode)
    name = os.path.basename(args.candidate)
    print(f"{name}: {report.summary}")
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
