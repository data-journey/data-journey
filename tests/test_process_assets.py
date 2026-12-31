"""Unit tests for the cross-platform asset processor (`tools/process_assets.py`)."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS_DIR))

import process_assets
from process_assets import (
    BACKGROUND_SIZE,
    MANGA_PANEL_SIZE,
    MODE_BACKGROUND,
    MODE_MANGA_PANEL,
    MODE_SPRITE,
    clean_green_fringe,
    encode_png_rgba,
    process_asset,
    remove_chroma_green,
    resize_rgba_bilinear,
)
from verify_sprite_consistency import RGBA_CHANNELS, DecodedPng, decode_png_rgba

CHROMA_GREEN = (0, 255, 0, 255)
HALO_GREEN = (80, 140, 80, 255)
INK_DARK = (26, 35, 58, 255)
SKIN_TONE = (245, 215, 195, 255)


def _make_solid_image(width: int, height: int, color: tuple[int, int, int, int]) -> DecodedPng:
    return DecodedPng(width=width, height=height, rgba=bytearray(bytes(color) * (width * height)))


def _set_pixel(image: DecodedPng, x: int, y: int, color: tuple[int, int, int, int]) -> None:
    offset = (y * image.width + x) * RGBA_CHANNELS
    image.rgba[offset : offset + RGBA_CHANNELS] = bytes(color)


def _get_pixel(image: DecodedPng, x: int, y: int) -> tuple[int, int, int, int]:
    offset = (y * image.width + x) * RGBA_CHANNELS
    return tuple(image.rgba[offset : offset + RGBA_CHANNELS])  # type: ignore[return-value]


class TestProcessAssets(unittest.TestCase):
    def test_encode_and_decode_roundtrip_preserves_rgba(self):
        image = _make_solid_image(4, 3, INK_DARK)
        _set_pixel(image, 2, 1, SKIN_TONE)

        with tempfile.TemporaryDirectory() as tmp_dir:
            png_path = Path(tmp_dir) / "sample.png"
            png_path.write_bytes(encode_png_rgba(image))
            decoded = decode_png_rgba(str(png_path))

        self.assertEqual((decoded.width, decoded.height), (4, 3))
        self.assertEqual(_get_pixel(decoded, 0, 0), INK_DARK)
        self.assertEqual(_get_pixel(decoded, 2, 1), SKIN_TONE)

    def test_clean_green_fringe_only_touches_the_edge(self):
        dark_green = (20, 60, 25, 255)
        image = _make_solid_image(12, 12, dark_green)
        _set_pixel(image, 0, 0, (0, 0, 0, 0))
        _set_pixel(image, 1, 0, SKIN_TONE)

        cleaned = clean_green_fringe(image)

        self.assertEqual(_get_pixel(cleaned, 0, 1), (20, 25, 25, 255))
        self.assertEqual(_get_pixel(cleaned, 1, 0), SKIN_TONE)
        self.assertEqual(_get_pixel(cleaned, 6, 6), dark_green)

    def test_remove_chroma_green_clears_border_interior_pocket_and_despills_halo(self):
        image = _make_solid_image(12, 12, CHROMA_GREEN)
        # Draw a solid dark ring (x=2..9, y=2..9) enclosing an interior green pocket (x=5..6, y=5..6)
        for y in range(2, 10):
            for x in range(2, 10):
                _set_pixel(image, x, y, INK_DARK)
        for y in range(5, 7):
            for x in range(5, 7):
                _set_pixel(image, x, y, CHROMA_GREEN)
        # Place a greenish halo pixel on the silhouette edge
        _set_pixel(image, 2, 4, HALO_GREEN)

        keyed = remove_chroma_green(image)

        # Outer chroma and enclosed chroma pocket must become fully transparent
        self.assertEqual(_get_pixel(keyed, 0, 0)[3], 0)
        self.assertEqual(_get_pixel(keyed, 5, 5)[3], 0)
        # Foreground body remains fully opaque
        self.assertEqual(_get_pixel(keyed, 3, 3), INK_DARK)
        # Halo edge pixel must have green neutralized to <= max(R, B)
        halo_r, halo_g, halo_b, _ = _get_pixel(keyed, 2, 4)
        self.assertLessEqual(halo_g, max(halo_r, halo_b))

    def test_resize_rgba_bilinear_scales_dimensions_cleanly(self):
        image = _make_solid_image(8, 4, SKIN_TONE)
        resized = resize_rgba_bilinear(image, 16, 8)
        self.assertEqual((resized.width, resized.height), (16, 8))
        self.assertEqual(_get_pixel(resized, 10, 5), SKIN_TONE)

    def test_process_asset_modes_write_expected_dimensions(self):
        sprite_src = _make_solid_image(20, 40, CHROMA_GREEN)
        for y in range(6, 34):
            for x in range(6, 14):
                _set_pixel(sprite_src, x, y, INK_DARK)

        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            src_path = root / "in.png"
            src_path.write_bytes(encode_png_rgba(sprite_src))

            sprite_out = root / "out_sprite.png"
            sprite_result = process_asset(MODE_SPRITE, src_path, sprite_out, target_height=80)
            self.assertEqual((sprite_result.width, sprite_result.height), (40, 80))
            self.assertEqual(_get_pixel(decode_png_rgba(str(sprite_out)), 0, 0)[3], 0)

            self.assertEqual(BACKGROUND_SIZE, (1920, 1080))
            self.assertEqual(MANGA_PANEL_SIZE, (1280, 720))

            panel_out = root / "out_panel.png"
            small_src = root / "small.png"
            small_src.write_bytes(encode_png_rgba(_make_solid_image(16, 9, INK_DARK)))
            with (
                mock.patch.object(process_assets, "MANGA_PANEL_SIZE", (32, 18)),
                mock.patch.object(process_assets, "BACKGROUND_SIZE", (48, 27)),
            ):
                panel_result = process_asset(MODE_MANGA_PANEL, small_src, panel_out)
                self.assertEqual((panel_result.width, panel_result.height), (32, 18))

                bg_out = root / "out_bg.png"
                bg_result = process_asset(MODE_BACKGROUND, small_src, bg_out)
                self.assertEqual((bg_result.width, bg_result.height), (48, 27))


if __name__ == "__main__":
    unittest.main()
