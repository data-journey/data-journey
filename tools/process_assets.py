"""Cross-platform (Windows / Linux / macOS) asset pipeline for Data Journey.

Pure Python 3 standard library for PNG decoding/encoding, chroma-key removal
(border flood-fill + interior pocket seeding + 2-pass anti-fringe despill),
and bilinear resizing. For JPEG inputs, uses Pillow if installed or falls back
to the host OS converter (`sips` on macOS, `ffmpeg`/`magick`/`convert` on Linux,
or `.NET System.Drawing` on Windows) before processing in pure Python.

Modes:
- `background`: resize to 1920x1080 RGBA PNG.
- `manga_panel`: resize to 1280x720 RGBA PNG.
- `sprite`: remove chroma-key green background and resize to target height (default 950px).
"""

import argparse
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib
from collections import deque
from pathlib import Path

try:
    from PIL import Image as PilImage  # type: ignore[import-not-found]
except ImportError:
    PilImage = None

sys.path.insert(0, str(Path(__file__).resolve().parent))

from verify_sprite_consistency import (
    ALPHA_FULLY_OPAQUE,
    COLOR_TYPE_RGBA,
    PNG_NO_INTERLACE,
    PNG_SIGNATURE,
    PNG_SUPPORTED_BIT_DEPTH,
    RGBA_CHANNELS,
    DecodedPng,
    decode_png_rgba,
)

MODE_BACKGROUND = "background"
MODE_MANGA_PANEL = "manga_panel"
MODE_SPRITE = "sprite"
VALID_MODES = (MODE_BACKGROUND, MODE_MANGA_PANEL, MODE_SPRITE)

BACKGROUND_SIZE = (1920, 1080)
MANGA_PANEL_SIZE = (1280, 720)
DEFAULT_SPRITE_HEIGHT = 950

PNG_CHUNK_IHDR = b"IHDR"
PNG_CHUNK_IDAT = b"IDAT"
PNG_CHUNK_IEND = b"IEND"
PNG_FILTER_NONE_BYTE = b"\x00"
PNG_COMPRESSION_DEFLATE = 0
PNG_FILTER_METHOD_STANDARD = 0
CRC32_MASK = 0xFFFFFFFF

CHROMA_MIN_G = 115
CHROMA_MIN_DIFF = 42
INTERIOR_CHROMA_MIN_G = 150
INTERIOR_CHROMA_MIN_DIFF = 70
HALO_MIN_G = 75
HALO_MIN_DIFF = 18
DESPILL_ALPHA_MULTIPLIER = 5
DESPILL_PASS_COUNT = 2
FRINGE_REACH = 3  # how far, in pixels, the green screen bleeds into the silhouette
MIN_ALPHA = 0
MIN_CHANNEL = 0
MAX_CHANNEL = 255
NEIGHBOR_OFFSETS = ((1, 0), (-1, 0), (0, 1), (0, -1))

MIN_DIMENSION = 1
INTERP_SCALE_OFFSET = 1


def _make_png_chunk(chunk_type: bytes, payload: bytes) -> bytes:
    """Wrap a PNG chunk with its big-endian length and CRC32."""
    crc = zlib.crc32(chunk_type + payload) & CRC32_MASK
    return struct.pack(">I", len(payload)) + chunk_type + payload + struct.pack(">I", crc)


def encode_png_rgba(image: DecodedPng) -> bytes:
    """Encode a 32-bit RGBA `DecodedPng` into valid PNG bytes using stdlib zlib."""
    ihdr = struct.pack(
        ">IIBBBBB",
        image.width,
        image.height,
        PNG_SUPPORTED_BIT_DEPTH,
        COLOR_TYPE_RGBA,
        PNG_COMPRESSION_DEFLATE,
        PNG_FILTER_METHOD_STANDARD,
        PNG_NO_INTERLACE,
    )
    stride = image.width * RGBA_CHANNELS
    raw_rows = bytearray()
    for row in range(image.height):
        start = row * stride
        raw_rows.extend(PNG_FILTER_NONE_BYTE)
        raw_rows.extend(image.rgba[start : start + stride])

    compressed = zlib.compress(bytes(raw_rows), level=6)
    return b"".join(
        (
            PNG_SIGNATURE,
            _make_png_chunk(PNG_CHUNK_IHDR, ihdr),
            _make_png_chunk(PNG_CHUNK_IDAT, compressed),
            _make_png_chunk(PNG_CHUNK_IEND, b""),
        )
    )


def _is_chroma_green(red: int, green: int, blue: int) -> bool:
    return green >= CHROMA_MIN_G and (green - max(red, blue)) >= CHROMA_MIN_DIFF


def _is_interior_chroma_green(red: int, green: int, blue: int) -> bool:
    return green >= INTERIOR_CHROMA_MIN_G and (green - max(red, blue)) >= INTERIOR_CHROMA_MIN_DIFF


def _is_green_halo(red: int, green: int, blue: int) -> bool:
    return green >= HALO_MIN_G and (green - max(red, blue)) >= HALO_MIN_DIFF


def _try_enqueue_chroma(
    image: DecodedPng,
    x: int,
    y: int,
    visited: bytearray,
    queue: deque[int],
) -> None:
    if not (0 <= x < image.width and 0 <= y < image.height):
        return
    idx = y * image.width + x
    if visited[idx]:
        return
    offset = idx * RGBA_CHANNELS
    if _is_chroma_green(image.rgba[offset], image.rgba[offset + 1], image.rgba[offset + 2]):
        visited[idx] = 1
        queue.append(idx)


def _seed_chroma_queue(image: DecodedPng, visited: bytearray) -> deque[int]:
    """Seed flood-fill from all 4 borders plus enclosed pure chroma-key pockets."""
    queue: deque[int] = deque()
    for x in range(image.width):
        _try_enqueue_chroma(image, x, 0, visited, queue)
        _try_enqueue_chroma(image, x, image.height - 1, visited, queue)
    for y in range(image.height):
        _try_enqueue_chroma(image, 0, y, visited, queue)
        _try_enqueue_chroma(image, image.width - 1, y, visited, queue)

    for y in range(1, image.height - 1):
        row_offset = y * image.width
        for x in range(1, image.width - 1):
            idx = row_offset + x
            if visited[idx]:
                continue
            offset = idx * RGBA_CHANNELS
            if _is_interior_chroma_green(image.rgba[offset], image.rgba[offset + 1], image.rgba[offset + 2]):
                visited[idx] = 1
                queue.append(idx)
    return queue


def _touches_background(visited: bytearray, width: int, x: int, y: int) -> bool:
    return bool(
        visited[(y - 1) * width + x]
        or visited[(y + 1) * width + x]
        or visited[y * width + (x - 1)]
        or visited[y * width + (x + 1)]
    )


def _apply_despill_pass(rgba: bytearray, visited: bytearray, width: int, height: int, pass_index: int) -> None:
    """Neutralize residual green halo along the silhouette boundary."""
    for y in range(1, height - 1):
        row_offset = y * width
        for x in range(1, width - 1):
            idx = row_offset + x
            if visited[idx]:
                continue
            touches_bg = _touches_background(visited, width, x, y)
            if pass_index == 0 and not touches_bg:
                continue
            offset = idx * RGBA_CHANNELS
            red, green, blue = rgba[offset], rgba[offset + 1], rgba[offset + 2]
            if not _is_green_halo(red, green, blue):
                continue
            max_rb = max(red, blue)
            excess = green - max_rb
            rgba[offset + 1] = max_rb
            if touches_bg:
                rgba[offset + 3] = max(MIN_ALPHA, ALPHA_FULLY_OPAQUE - excess * DESPILL_ALPHA_MULTIPLIER)


def remove_chroma_green(image: DecodedPng) -> DecodedPng:
    """Remove green chroma-key background and suppress silhouette green fringing."""
    rgba = bytearray(image.rgba)
    working = DecodedPng(width=image.width, height=image.height, rgba=rgba)
    visited = bytearray(image.width * image.height)
    queue = _seed_chroma_queue(working, visited)

    while queue:
        idx = queue.popleft()
        offset = idx * RGBA_CHANNELS
        rgba[offset : offset + RGBA_CHANNELS] = b"\x00\x00\x00\x00"
        x = idx % image.width
        y = idx // image.width
        for dx, dy in NEIGHBOR_OFFSETS:
            _try_enqueue_chroma(working, x + dx, y + dy, visited, queue)

    for pass_index in range(DESPILL_PASS_COUNT):
        _apply_despill_pass(rgba, visited, image.width, image.height, pass_index)

    return working


def clean_green_fringe(image: DecodedPng, reach: int = FRINGE_REACH) -> DecodedPng:
    """Take the leftover green out of the pixels up to `reach` steps from the transparent background."""
    rgba = bytearray(image.rgba)
    alpha = rgba[3::RGBA_CHANNELS]
    seen = bytearray(1 if value == MIN_ALPHA else 0 for value in alpha)
    edge = [index for index, value in enumerate(alpha) if value == MIN_ALPHA]
    for _step in range(reach):
        reached: list[int] = []
        for index in edge:
            x, y = index % image.width, index // image.width
            for dx, dy in NEIGHBOR_OFFSETS:
                near = (y + dy) * image.width + x + dx
                if 0 <= x + dx < image.width and 0 <= y + dy < image.height and not seen[near]:
                    seen[near] = 1
                    reached.append(near)
        for index in reached:
            offset = index * RGBA_CHANNELS
            red, green, blue = rgba[offset : offset + 3]
            rgba[offset + 1] = min(green, max(red, blue))
        edge = reached
    return DecodedPng(width=image.width, height=image.height, rgba=rgba)


def _sample_axis(dst_index: int, src_len: int, dst_len: int) -> tuple[int, int, float]:
    """Map destination coordinate to lower/upper source indices and interpolation weight."""
    if dst_len <= INTERP_SCALE_OFFSET or src_len <= INTERP_SCALE_OFFSET:
        return 0, 0, 0.0
    src_coord = dst_index * (src_len - INTERP_SCALE_OFFSET) / (dst_len - INTERP_SCALE_OFFSET)
    low = int(src_coord)
    high = min(src_len - INTERP_SCALE_OFFSET, low + 1)
    return low, high, src_coord - low


def _blend_pixel(
    rgba: bytearray,
    offsets: tuple[int, int, int, int],
    wx: float,
    wy: float,
) -> tuple[int, int, int, int]:
    o00, o10, o01, o11 = offsets
    inv_x = 1.0 - wx
    inv_y = 1.0 - wy
    w00 = inv_x * inv_y
    w10 = wx * inv_y
    w01 = inv_x * wy
    w11 = wx * wy

    channels: list[int] = []
    for channel in range(RGBA_CHANNELS):
        value = (
            rgba[o00 + channel] * w00
            + rgba[o10 + channel] * w10
            + rgba[o01 + channel] * w01
            + rgba[o11 + channel] * w11
        )
        channels.append(max(MIN_CHANNEL, min(MAX_CHANNEL, round(value))))
    return channels[0], channels[1], channels[2], channels[3]


def resize_rgba_bilinear(image: DecodedPng, target_width: int, target_height: int) -> DecodedPng:
    """Resize an RGBA image using bilinear interpolation in pure Python."""
    if target_width < MIN_DIMENSION or target_height < MIN_DIMENSION:
        raise ValueError("Target dimensions must be positive integers.")
    if image.width == target_width and image.height == target_height:
        return DecodedPng(width=image.width, height=image.height, rgba=bytearray(image.rgba))

    x_samples = [_sample_axis(x, image.width, target_width) for x in range(target_width)]
    out = bytearray(target_width * target_height * RGBA_CHANNELS)
    src_rgba = image.rgba
    src_width = image.width

    for dst_y in range(target_height):
        y0, y1, wy = _sample_axis(dst_y, image.height, target_height)
        row0 = y0 * src_width
        row1 = y1 * src_width
        dst_row = dst_y * target_width
        for dst_x, (x0, x1, wx) in enumerate(x_samples):
            offsets = (
                (row0 + x0) * RGBA_CHANNELS,
                (row0 + x1) * RGBA_CHANNELS,
                (row1 + x0) * RGBA_CHANNELS,
                (row1 + x1) * RGBA_CHANNELS,
            )
            dst_offset = (dst_row + dst_x) * RGBA_CHANNELS
            out[dst_offset : dst_offset + RGBA_CHANNELS] = bytes(_blend_pixel(src_rgba, offsets, wx, wy))

    return DecodedPng(width=target_width, height=target_height, rgba=out)


def _convert_non_png_to_temp_png(input_path: Path, temp_png: Path) -> None:
    """Convert JPEG/WebP input into a temporary PNG using Pillow or an OS-native CLI tool."""
    if PilImage is not None:
        with PilImage.open(input_path) as loaded:
            loaded.convert("RGBA").save(temp_png, format="PNG")
        return

    command = _resolve_os_converter_command(input_path, temp_png)
    if command is None:
        raise RuntimeError(
            "Non-PNG input requires Pillow (`pip install pillow`) or an OS converter "
            "(sips / ffmpeg / magick / convert)."
        )
    subprocess.run(command, check=True, capture_output=True)


def _resolve_os_converter_command(input_path: Path, temp_png: Path) -> list[str] | None:
    """Choose a zero-install OS image converter command for non-PNG inputs."""
    if os.name == "nt":
        escaped_in = str(input_path).replace("'", "''")
        escaped_out = str(temp_png).replace("'", "''")
        ps_script = (
            "Add-Type -AssemblyName System.Drawing; "
            f"$img = [System.Drawing.Image]::FromFile('{escaped_in}'); "
            f"try {{ $img.Save('{escaped_out}', [System.Drawing.Imaging.ImageFormat]::Png) }} "
            "finally { $img.Dispose() }"
        )
        return ["powershell", "-NoProfile", "-Command", ps_script]

    if shutil.which("sips"):
        return ["sips", "-s", "format", "png", str(input_path), "--out", str(temp_png)]
    if shutil.which("magick"):
        return ["magick", str(input_path), str(temp_png)]
    if shutil.which("convert"):
        return ["convert", str(input_path), str(temp_png)]
    if shutil.which("ffmpeg"):
        return ["ffmpeg", "-y", "-i", str(input_path), str(temp_png)]
    return None


def load_image_as_rgba(input_path: str | Path) -> DecodedPng:
    """Load a PNG directly in pure Python, or convert JPEG/WebP first via temp PNG."""
    path = Path(input_path)
    with path.open("rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header == PNG_SIGNATURE:
        return decode_png_rgba(str(path))

    with tempfile.TemporaryDirectory() as tmp_dir:
        temp_png = Path(tmp_dir) / "converted.png"
        _convert_non_png_to_temp_png(path, temp_png)
        return decode_png_rgba(str(temp_png))


def process_asset(
    mode: str,
    input_path: str | Path,
    output_path: str | Path,
    target_height: int = DEFAULT_SPRITE_HEIGHT,
) -> DecodedPng:
    """Run the requested asset conversion mode and write a 32-bit RGBA PNG."""
    if mode not in VALID_MODES:
        raise ValueError(f"Unsupported mode: {mode}")

    source = load_image_as_rgba(input_path)
    if mode == MODE_BACKGROUND:
        processed = resize_rgba_bilinear(source, *BACKGROUND_SIZE)
    elif mode == MODE_MANGA_PANEL:
        processed = resize_rgba_bilinear(source, *MANGA_PANEL_SIZE)
    else:
        keyed = remove_chroma_green(source)
        target_width = max(MIN_DIMENSION, round(keyed.width * target_height / keyed.height))
        processed = clean_green_fringe(resize_rgba_bilinear(keyed, target_width, target_height))

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(encode_png_rgba(processed))
    return processed


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cross-platform asset processor for Data Journey.")
    parser.add_argument("--mode", required=True, choices=VALID_MODES)
    parser.add_argument("--input", required=True, help="Path to source image (PNG or JPEG).")
    parser.add_argument("--output", required=True, help="Path to output RGBA PNG.")
    parser.add_argument(
        "--target-height",
        type=int,
        default=DEFAULT_SPRITE_HEIGHT,
        help="Target height in pixels for sprite mode (default: 950).",
    )
    args = parser.parse_args(arguments)

    result = process_asset(args.mode, args.input, args.output, target_height=args.target_height)
    print(f"[OK] {args.mode}: {args.output} ({result.width}x{result.height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
