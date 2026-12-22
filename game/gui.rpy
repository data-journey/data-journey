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

    def dj_font(preferred, fallback="DejaVuSans.ttf"):
        """Usa a fonte oficial M PLUS 1p se presente em game/fonts/, ou fallback nativo seguro."""
        if renpy.loadable(preferred):
            return preferred
        return fallback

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
define gui.name_text_font = dj_font("fonts/MPLUS1p-Bold.ttf", "DejaVuSans.ttf")
define gui.interface_text_font = dj_font("fonts/MPLUS1p-Regular.ttf", "DejaVuSans.ttf")
define DJ_MONO_FONT = dj_font("fonts/JetBrainsMono-Regular.ttf", "DejaVuSansMono.ttf")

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
define gui.dialogue_ypos = 78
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
