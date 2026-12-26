## Identidade Visual Oficial — Mangá Moderno Colorido (1920x1080)
## Refino Quente + WCAG AA+ (Modo Editorial Claro vs. Modo IDE Escuro):
##   Papel Mangá:   #FAF6EE / Sombreado #EFE7D8 / Borda #D4C7B2
##   Tinta Marinho: #1A233A / Muted #525B70
##   Acentos Escuro: Ciano #38BDF8 | Rosa #F472B6 | Ouro Âmbar #F5B82E
##   Acentos Claro:  Ciano #0369A1 | Rosa #C51D66 | Ouro #A16207 (WCAG AA+)
##   Notebook Dark: #161B26 / #1E2636 / Botões #273247 / Borda #3B4A66
##   Texto Claro:   #F1F5F9 | PASS #4ADE80 | FAIL #F87171

init offset = -2

init python:
    gui.init(1920, 1080)

    def dj_font(*candidates):
        """Retorna a primeira fonte carregável na lista, garantindo fallback seguro para DejaVuSans.ttf."""
        for candidate in candidates:
            if renpy.loadable(candidate):
                return candidate
        return "DejaVuSans.ttf"

    def dj_bordered_box(fill_color, border_color, border=2):
        """Cria um 9-slice Frame com contorno nítido e preenchimento sólido (zero PNGs extras)."""
        inner = 16
        total = inner + (border * 2)
        return Frame(
            Composite(
                (total, total),
                (0, 0), Solid(border_color, xsize=total, ysize=total),
                (border, border), Solid(fill_color, xsize=inner, ysize=inner),
            ),
            border + 1,
            border + 1,
        )

    def dj_accent_box(fill_color, border_color, accent_color, border=2, accent_width=8):
        """Cria um 9-slice Frame com contorno e faixa lateral esquerda de acento semântico."""
        inner = 16
        total_w = (border * 2) + accent_width + inner
        total_h = (border * 2) + inner
        return Frame(
            Composite(
                (total_w, total_h),
                (0, 0), Solid(border_color, xsize=total_w, ysize=total_h),
                (border, border), Solid(accent_color, xsize=accent_width, ysize=inner),
                (border + accent_width, border), Solid(fill_color, xsize=inner, ysize=inner),
            ),
            border + accent_width + 1,
            border + 1,
            border + 1,
            border + 1,
        )

## Paleta Base — Modo Editorial Claro (Mangá Moderno Colorido)
define DJ_PAPER = "#FAF6EE"
define DJ_PAPER_SHADE = "#EFE7D8"
define DJ_PAPER_BORDER = "#D4C7B2"
define DJ_CARD = "#FFFFFF"
define DJ_INK = "#1A233A"
define DJ_INK_MUTED = "#525B70"

## Acentos sobre Fundo Escuro (Notebook IDE / Badges Escuros / Menus de Sistema)
define DJ_CYAN = "#38BDF8"
define DJ_CYAN_HOVER = "#7DD3FC"
define DJ_PINK = "#F472B6"
define DJ_GOLD = "#F5B82E"
define DJ_PASS = "#4ADE80"
define DJ_PASS_HOVER = "#86EFAC"
define DJ_FAIL = "#F87171"

## Acentos sobre Fundo Claro (Papel #FAF6EE / Branco #FFFFFF — WCAG AA+)
define DJ_CYAN_DEEP = "#0369A1"
define DJ_CYAN_PALE = "#E0F2FE"
define DJ_PINK_DEEP = "#C51D66"
define DJ_PINK_PALE = "#FCE7F3"
define DJ_GOLD_DEEP = "#A16207"
define DJ_GOLD_PALE = "#FEF8DD"
define DJ_PASS_DEEP = "#15803D"
define DJ_FAIL_DEEP = "#B91C1C"

## Superfícies do Modo IDE Escuro (Notebook & Menus de Sistema)
define DJ_DARK_BG = "#161B26"
define DJ_DARK_SURFACE = "#1E2636"
define DJ_TERMINAL_BG = "#11151E"
define DJ_DARK_ELEVATED = "#273247"
define DJ_DARK_HOVER = "#2A374E"
define DJ_DARK_SELECTED = "#203754"
define DJ_DARK_BORDER = "#3B4A66"
define DJ_DARK_DISABLED_BG = "#1A2230AA"
define DJ_LIGHT_TEXT = "#F1F5F9"
define DJ_MUTED_ON_DARK = "#94A3B8"
define DJ_SOFT_ON_DARK = "#CBD5E1"
define DJ_DISABLED_TEXT = "#64748B"

## Tints Semânticos do Desafio e Ações de Atenção/Perigo
define DJ_ROW_PASS_BG = "#142A24"
define DJ_ROW_FAIL_BG = "#2D1A22"
define DJ_ROW_SSR_BG = "#3D1820"
define DJ_DANGER_BG = "#7F1D1D"
define DJ_DANGER_HOVER = "#991B1B"
define DJ_WARN_BG = "#422006"
define DJ_WARN_HOVER = "#5C2D0C"
define DJ_CODE_EDITED_BG = "#2B2516"

## Barras, Véus e Translucidez
define DJ_BAR_TRACK_LIGHT = "#E5DCCB"
define DJ_SCRIM = "#0F172AE8"
define DJ_SCRIM_SOFT = "#0F172ACC"
define DJ_SCRIM_STRONG = "#0F172AF2"
define DJ_LOBBY_VIGNETTE = "#FAF6EE88"
define DJ_LOBBY_END_WASH = "#FAF6EEB8"
define DJ_INK_GLASS = "#1A233AE8"
define DJ_PAPER_GLASS = "#FAF6EEF5"

## Cores de placeholders geométricos (usadas por game/images/placeholders.rpy)
define DJ_PLACEHOLDER_NAVY = "#23304F"
define DJ_PLACEHOLDER_YARA_NEUTRAL = "#26324DE6"
define DJ_PLACEHOLDER_YARA_SMUG = "#2D254CE6"
define DJ_PLACEHOLDER_YARA_BLUSH = "#4A2540E6"
define DJ_PLACEHOLDER_YARA_SHOCK = "#4C1D24E6"
define DJ_PLACEHOLDER_YARA_EXPLAINING = "#1F334DE6"
define DJ_PLACEHOLDER_YARA_HAPPY = "#203A3AE6"
define DJ_PLACEHOLDER_LIA_NEUTRAL = "#2B354AE6"
define DJ_PLACEHOLDER_LIA_EXCITED = "#3F3420E6"
define DJ_PLACEHOLDER_LIA_GRIN = "#223A4AE6"
define DJ_PLACEHOLDER_LIA_PANIC = "#4B232AE6"
define DJ_PLACEHOLDER_LIA_EXPLAINING = "#24364BE6"

## Janela do NekoCode nas telas de desafio (px). O corpo ocupa o que sobra entre as barras.
define DJ_IDE_TITLE_HEIGHT = 44
define DJ_IDE_TOOLBAR_HEIGHT = 60
define DJ_IDE_README_HEIGHT = 126
define DJ_IDE_TASKBAR_HEIGHT = 40
define DJ_IDE_BODY_HEIGHT = 1080 - DJ_IDE_TITLE_HEIGHT - DJ_IDE_TOOLBAR_HEIGHT - DJ_IDE_README_HEIGHT - DJ_IDE_TASKBAR_HEIGHT
define DJ_IDE_EDITOR_WIDTH = 942
define DJ_IDE_TERMINAL_HEIGHT = 494
define DJ_STEPPER_HEIGHT = 48
define DJ_OS_CLOCK = "14:20"

## Colunas das tabelas (px). Cabeçalho, linhas e total leem a mesma tupla (G3A-U3).
define DJ_TABLE_COLUMN_SPACING = 10
## Desafio 1: item | rarity | esperado | obtido | status
define DJ_FILTER_TABLE_COLUMNS = (296, 90, 144, 144, 170)
## Desafio 2: item | rarity | entrou? | esperado | obtido | status
define DJ_LOOP_TABLE_COLUMNS = (260, 76, 114, 130, 130, 140)
## O rótulo "Total devolvido" ocupa as colunas antes de "esperado", com os vãos entre elas.
define DJ_LOOP_TOTAL_LABEL_COLUMNS = 3
define DJ_LOOP_TOTAL_LABEL_WIDTH = sum(DJ_LOOP_TABLE_COLUMNS[:DJ_LOOP_TOTAL_LABEL_COLUMNS]) + DJ_TABLE_COLUMN_SPACING * (DJ_LOOP_TOTAL_LABEL_COLUMNS - 1)
## Desafio 3: entrada | esperado | obtido | status
define DJ_DEBUG_TABLE_COLUMNS = (330, 150, 190, 140)
## Menu Desafios: título | mentora | rank | pontos
define DJ_TRAINING_LIST_COLUMNS = (590, 140, 110, 84)

## Cores padrão da GUI do Ren'Py
define gui.accent_color = DJ_CYAN
define gui.idle_color = DJ_SOFT_ON_DARK
define gui.idle_small_color = DJ_MUTED_ON_DARK
define gui.hover_color = DJ_CYAN
define gui.selected_color = DJ_GOLD
define gui.insensitive_color = DJ_DISABLED_TEXT
define gui.muted_color = DJ_DARK_BORDER
define gui.hover_muted_color = DJ_INK_MUTED
define gui.text_color = DJ_INK
define gui.interface_text_color = DJ_LIGHT_TEXT

## Tipografia oficial (M PLUS 1p com fallback automático para DejaVuSans)
define gui.text_font = dj_font("fonts/MPLUS1p-Regular.ttf", "DejaVuSans.ttf")
define gui.name_text_font = dj_font("fonts/MPLUS1p-Bold.ttf", "fonts/MPLUS1p-Regular.ttf", "DejaVuSans.ttf")
define gui.interface_text_font = dj_font("fonts/MPLUS1p-Regular.ttf", "DejaVuSans.ttf")
define DJ_MONO_FONT = dj_font("fonts/JetBrainsMono-Regular.ttf", "DejaVuSans.ttf")

## Tamanhos de fonte legíveis em 1920x1080
define gui.text_size = 33
define gui.name_text_size = 36
define gui.interface_text_size = 28
define gui.label_text_size = 34
define gui.notify_text_size = 26
define gui.title_text_size = 76

## Dimensões da caixa de diálogo editorial (1680px centralizada) e menus
define gui.textbox_width = 1680
define gui.textbox_height = 268
define gui.textbox_yalign = 1.0
define gui.name_xpos = 44
define gui.name_ypos = -34
define gui.name_xalign = 0.0
define gui.dialogue_xpos = 48
## 3 linhas de diálogo terminam acima do menu rápido (GAP-B3)
define gui.dialogue_ypos = 46
define gui.dialogue_width = 1584
define gui.dialogue_text_xalign = 0.0

define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(12, 10, 12, 10)
define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color

define gui.choice_button_width = 1140
define gui.choice_button_height = None
define gui.choice_button_borders = Borders(36, 18, 36, 18)
define gui.choice_spacing = 22
define gui.navigation_spacing = 12
define gui.pref_spacing = 16
define gui.pref_button_spacing = 8
define gui.page_spacing = 12
define gui.slot_spacing = 18

define gui.file_slot_cols = 3
define gui.file_slot_rows = 2
define config.thumbnail_width = 384
define config.thumbnail_height = 216

define gui.history_length = 250
define gui.history_height = 180
define gui.nvl_borders = Borders(0, 15, 0, 15)
define gui.nvl_list_length = 6

define gui.main_menu_background = Solid(DJ_PAPER)
define gui.game_menu_background = Solid(DJ_DARK_BG)
