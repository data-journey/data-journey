## Identidade Visual Oficial — Mangá Moderno Colorido (1920x1080)
## Paleta:
##   Papel Mangá:   #FAF6EE
##   Tinta Marinho: #1A233A
##   Ciano Tech:    #38BDF8
##   Rosa Neon:     #F472B6
##   Ouro SSR:      #FACC15
##   Notebook Dark: #161B26 / #1E2636
##   Texto Claro:   #F1F5F9
##   PASS Verde:    #4ADE80
##   FAIL Vermelho: #F87171

init offset = -2

init python:
    gui.init(1920, 1080)

    def dj_font(*candidates):
        """Retorna a primeira fonte carregável na lista, garantindo fallback seguro para DejaVuSans.ttf."""
        for candidate in candidates:
            if renpy.loadable(candidate):
                return candidate
        return "DejaVuSans.ttf"

## Constantes de paleta reutilizadas em todas as telas customizadas
define DJ_PAPER = "#FAF6EE"
define DJ_INK = "#1A233A"
define DJ_INK_MUTED = "#475569"
define DJ_CYAN = "#38BDF8"
define DJ_PINK = "#F472B6"
define DJ_GOLD = "#FACC15"
define DJ_DARK_BG = "#161B26"
define DJ_DARK_SURFACE = "#1E2636"
define DJ_DARK_BORDER = "#334155"
define DJ_LIGHT_TEXT = "#F1F5F9"
define DJ_PASS = "#4ADE80"
define DJ_FAIL = "#F87171"

## Tons auxiliares (GAP-B6: nenhuma tela usa hex solto)
define DJ_MUTED_ON_DARK = "#94A3B8"  # texto secundário sobre fundo escuro
define DJ_SOFT_ON_DARK = "#CBD5E1"  # texto de apoio sobre fundo escuro
define DJ_CARD = "#FFFFFF"  # cartões e campos sobre papel
define DJ_PAPER_SHADE = "#F1ECE1"  # papel sombreado (estados vazios)
define DJ_CYAN_HOVER = "#7DD3FC"  # hover de botões ciano
define DJ_CYAN_DEEP = "#0284C7"  # ciano legível sobre papel/branco
define DJ_CYAN_PALE = "#E0F2FE"  # hover claro sobre papel
define DJ_SELECTED_BG = "#1D4ED8"  # fundo de botão selecionado
define DJ_HOVER_BG = "#283449"  # fundo de botão em hover (escuro)
define DJ_PANEL_HOVER_BG = "#26344F"  # hover de itens de painel escuro
define DJ_SCRIM = "#0F172AE8"  # véu escuro atrás de modais
define DJ_SCRIM_SOFT = "#0F172ACC"  # véu escuro leve (confirmações)
define DJ_SCRIM_STRONG = "#0F172AF2"  # véu escuro forte (Guia Mangá)
define DJ_INK_GLASS = "#1A233AE8"  # barra do HUD translúcida
define DJ_PAPER_GLASS = "#FAF6EEF2"  # caixa de diálogo translúcida
define DJ_PLACEHOLDER_NAVY = "#23304F"  # miolo dos cenários placeholder
define DJ_PINK_DEEP = "#DB2777"  # rosa legível sobre papel
define DJ_PLACEHOLDER_YARA_NEUTRAL = "#26324DE6"  # fundo do placeholder yara neutral
define DJ_PLACEHOLDER_YARA_SMUG = "#2D254CE6"  # fundo do placeholder yara smug
define DJ_PLACEHOLDER_YARA_BLUSH = "#4A2540E6"  # fundo do placeholder yara blush
define DJ_PLACEHOLDER_YARA_SHOCK = "#4C1D24E6"  # fundo do placeholder yara shock
define DJ_PLACEHOLDER_YARA_EXPLAINING = "#1F334DE6"  # fundo do placeholder yara explaining
define DJ_PLACEHOLDER_YARA_HAPPY = "#203A3AE6"  # fundo do placeholder yara happy
define DJ_PLACEHOLDER_LIA_NEUTRAL = "#2B354AE6"  # fundo do placeholder lia neutral
define DJ_PLACEHOLDER_LIA_EXCITED = "#3F3420E6"  # fundo do placeholder lia excited
define DJ_PLACEHOLDER_LIA_GRIN = "#223A4AE6"  # fundo do placeholder lia grin
define DJ_PLACEHOLDER_LIA_PANIC = "#4B232AE6"  # fundo do placeholder lia panic
define DJ_PLACEHOLDER_LIA_EXPLAINING = "#24364BE6"  # fundo do placeholder lia explaining

## Cores padrão da GUI do Ren'Py
define gui.accent_color = DJ_CYAN
define gui.idle_color = "#CBD5E1"
define gui.idle_small_color = "#94A3B8"
define gui.hover_color = DJ_PINK
define gui.selected_color = DJ_GOLD
define gui.insensitive_color = "#64748B88"
define gui.muted_color = "#334155"
define gui.hover_muted_color = "#475569"
define gui.text_color = DJ_INK
define gui.interface_text_color = DJ_LIGHT_TEXT

## Tipografia oficial (M PLUS 1p com fallback automático para DejaVuSans)
define gui.text_font = dj_font("fonts/MPLUS1p-Regular.ttf", "DejaVuSans.ttf")
define gui.name_text_font = dj_font("fonts/MPLUS1p-Bold.ttf", "fonts/MPLUS1p-Regular.ttf", "DejaVuSans.ttf")
define gui.interface_text_font = dj_font("fonts/MPLUS1p-Regular.ttf", "DejaVuSans.ttf")
define DJ_MONO_FONT = dj_font("fonts/JetBrainsMono-Regular.ttf", "DejaVuSans.ttf")

## Tamanhos de fonte legíveis em 1920x1080
define gui.text_size = 33
define gui.name_text_size = 38
define gui.interface_text_size = 30
define gui.label_text_size = 36
define gui.notify_text_size = 26
define gui.title_text_size = 76

## Dimensões da caixa de diálogo e menus
define gui.textbox_height = 278
define gui.textbox_yalign = 1.0
define gui.name_xpos = 260
define gui.name_ypos = 18
define gui.name_xalign = 0.0
define gui.dialogue_xpos = 260
## 3 linhas de diálogo terminam acima do menu rápido (GAP-B3)
define gui.dialogue_ypos = 56
define gui.dialogue_width = 1400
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

define gui.choice_button_width = 1180
define gui.choice_button_height = None
define gui.choice_button_borders = Borders(36, 18, 36, 18)
define gui.choice_spacing = 24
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

define gui.main_menu_background = Solid(DJ_DARK_BG)
define gui.game_menu_background = Solid(DJ_DARK_BG)
