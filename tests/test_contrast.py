"""Contraste WCAG AA dos pares texto/fundo usados nas telas (G3A-U6).

Os tokens vêm de `game/gui.rpy`. Tela nova com um par que não está aqui: some o par à lista.
Botão desabilitado fica de fora (a WCAG isenta controles inativos).
"""

import re
import unittest
from pathlib import Path

GUI_FILE = Path(__file__).resolve().parent.parent / "game" / "gui.rpy"
COLOR_TOKEN_PATTERN = re.compile(r'^define (DJ_\w+) = "#([0-9A-Fa-f]{6})"', re.M)

MIN_CONTRAST_TEXT = 4.5
MIN_CONTRAST_LARGE_TEXT = 3.0
MIN_CONTRAST_EDGE = 3.0

ON_DARK_ACCENTS = (
    "DJ_LIGHT_TEXT",
    "DJ_SOFT_ON_DARK",
    "DJ_MUTED_ON_DARK",
    "DJ_CYAN",
    "DJ_PINK",
    "DJ_GOLD",
    "DJ_PASS",
    "DJ_FAIL",
)

# Tema One Dark do NekoCode: texto e cores de sintaxe
IDE_TEXTS = ("DJ_IDE_TEXT", "DJ_IDE_SOFT", "DJ_IDE_MUTED", "DJ_IDE_ACCENT", "DJ_IDE_WARNING", "DJ_IDE_ERROR")
# Contorno de campo e de botão: a WCAG pede 3:1 contra o fundo em volta
EDGE_PAIRS = {"DJ_IDE_BG": ("DJ_IDE_MUTED", "DJ_IDE_ACCENT"), "DJ_IDE_PANEL": ("DJ_IDE_MUTED", "DJ_IDE_ACCENT")}
IDE_SYNTAX = ("DJ_IDE_KEYWORD", "DJ_IDE_STRING", "DJ_IDE_FUNCTION", "DJ_IDE_NUMBER")

# fundo -> textos usados sobre ele
TEXT_PAIRS = {
    # Modo Editorial Claro
    "DJ_PAPER": ("DJ_INK", "DJ_INK_MUTED", "DJ_CYAN_DEEP", "DJ_PINK_DEEP"),
    "DJ_PAPER_SHADE": ("DJ_INK", "DJ_INK_MUTED", "DJ_CYAN_DEEP", "DJ_PINK_DEEP"),
    "DJ_CARD": ("DJ_INK", "DJ_INK_MUTED", "DJ_CYAN_DEEP", "DJ_PINK_DEEP", "DJ_GOLD_DEEP"),
    "DJ_GOLD_PALE": ("DJ_INK", "DJ_GOLD_DEEP"),
    "DJ_CYAN_PALE": ("DJ_INK", "DJ_CYAN_DEEP", "DJ_PINK_DEEP"),
    "DJ_CYAN_DEEP": ("DJ_PAPER",),
    # Modo IDE Escuro
    # As duas cores do NekoCode pintam nomes no NekoSlack
    "DJ_DARK_BG": (*ON_DARK_ACCENTS, "DJ_IDE_KEYWORD", "DJ_IDE_NUMBER"),
    "DJ_DARK_SURFACE": ON_DARK_ACCENTS,
    "DJ_INK": (*ON_DARK_ACCENTS, "DJ_PAPER"),
    "DJ_DARK_ELEVATED": ("DJ_LIGHT_TEXT", "DJ_SOFT_ON_DARK", "DJ_MUTED_ON_DARK", "DJ_CYAN", "DJ_PINK", "DJ_GOLD"),
    "DJ_DARK_HOVER": ("DJ_LIGHT_TEXT", "DJ_MUTED_ON_DARK", "DJ_CYAN", "DJ_PINK", "DJ_GOLD"),
    "DJ_DARK_SELECTED": ("DJ_LIGHT_TEXT", "DJ_MUTED_ON_DARK", "DJ_CYAN", "DJ_PINK", "DJ_GOLD"),
    "DJ_DANGER_BG": ("DJ_LIGHT_TEXT",),
    "DJ_DANGER_HOVER": ("DJ_LIGHT_TEXT",),
    # Janela do NekoCode
    "DJ_IDE_BG": (*IDE_TEXTS, *IDE_SYNTAX, "DJ_IDE_SUCCESS"),
    "DJ_IDE_PANEL": (*IDE_TEXTS, *IDE_SYNTAX, "DJ_IDE_SUCCESS", "DJ_PINK", "DJ_GOLD", "DJ_PASS", "DJ_CYAN"),
    "DJ_IDE_HOVER": (*IDE_TEXTS, *IDE_SYNTAX),
    "DJ_IDE_SELECTED": (*IDE_TEXTS, *IDE_SYNTAX),
    "DJ_IDE_ERROR_BG": (*IDE_TEXTS, *IDE_SYNTAX),
    "DJ_IDE_ACCENT": ("DJ_IDE_BG",),
    "DJ_IDE_ACCENT_HOVER": ("DJ_IDE_BG",),
    "DJ_IDE_SUCCESS": ("DJ_IDE_BG",),
    "DJ_IDE_SUCCESS_HOVER": ("DJ_IDE_BG",),
    # Botões cheios (Testar, Entregar)
    "DJ_CYAN": ("DJ_INK",),
    "DJ_PASS": ("DJ_INK",),
}

# Só para texto >= 24 px em negrito: `selected_color` do `dj_btn_primary` (26 px)
LARGE_BOLD_TEXT_PAIRS = {
    "DJ_CYAN_DEEP": ("DJ_GOLD",),
}

SRGB_LINEAR_LIMIT = 0.03928


def relative_luminance(hex_color):
    """Luminância relativa da WCAG 2.x para uma cor `RRGGBB`."""
    linear = []
    for start in (0, 2, 4):
        channel = int(hex_color[start : start + 2], 16) / 255
        linear.append(channel / 12.92 if channel <= SRGB_LINEAR_LIMIT else ((channel + 0.055) / 1.055) ** 2.4)
    red, green, blue = linear
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast_ratio(first, second):
    """Razão de contraste da WCAG (1 a 21), em qualquer ordem."""
    lighter, darker = sorted((relative_luminance(first), relative_luminance(second)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


class TestTextContrast(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.colors = dict(COLOR_TOKEN_PATTERN.findall(GUI_FILE.read_text(encoding="utf-8")))

    def _assert_pairs(self, pairs, minimum):
        for background, texts in pairs.items():
            for text in texts:
                with self.subTest(text=text, background=background):
                    ratio = contrast_ratio(self.colors[text], self.colors[background])
                    self.assertGreaterEqual(ratio, minimum, f"{text} sobre {background}: {ratio:.2f}:1")

    def test_formula_matches_the_wcag_extremes(self):
        self.assertAlmostEqual(contrast_ratio("000000", "FFFFFF"), 21.0)
        self.assertAlmostEqual(contrast_ratio("FFFFFF", "FFFFFF"), 1.0)

    def test_running_text_is_aa(self):
        self._assert_pairs(TEXT_PAIRS, MIN_CONTRAST_TEXT)

    def test_edges_are_visible(self):
        self._assert_pairs(EDGE_PAIRS, MIN_CONTRAST_EDGE)

    def test_large_bold_text_is_aa(self):
        self._assert_pairs(LARGE_BOLD_TEXT_PAIRS, MIN_CONTRAST_LARGE_TEXT)


if __name__ == "__main__":
    unittest.main()
