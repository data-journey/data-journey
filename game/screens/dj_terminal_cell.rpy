## Uma coluna do terminal, com largura fixa para as linhas ficarem alinhadas (usada via `use`).
## `is_code=False` usa a fonte principal: a mono não tem kana/kanji (GAP-A3).
## Código que não cabe termina em "…" e vira botão: com o mouse ou o teclado nele, `dj_ide_window` mostra o texto inteiro.

init python:
    from engines.python_runner.errors import ELLIPSIS, shorten

define DJ_TERMINAL_TEXT_SIZE = 19
## A JetBrains Mono tem 0,6 da altura em cada letra.
define DJ_TERMINAL_CHAR_WIDTH = DJ_TERMINAL_TEXT_SIZE * 0.6

screen dj_terminal_cell(value, width, value_color, is_code=True):
    $ shown = shorten(value, int(width / DJ_TERMINAL_CHAR_WIDTH)) if is_code else value
    frame:
        style "dj_cell"
        xsize width
        yalign 0.5
        if is_code and shown.endswith(ELLIPSIS):
            button:
                padding (0, 0)
                background None
                hover_background Solid(DJ_IDE_HOVER)
                tooltip value
                alt escape_renpy_text(value)
                action NullAction()
                text escape_renpy_text(shown) font DJ_CODE_FONT size DJ_TERMINAL_TEXT_SIZE color value_color
        elif is_code:
            text escape_renpy_text(shown) font DJ_CODE_FONT size DJ_TERMINAL_TEXT_SIZE color value_color
        else:
            text escape_renpy_text(value) font gui.name_text_font size DJ_TERMINAL_TEXT_SIZE color value_color
