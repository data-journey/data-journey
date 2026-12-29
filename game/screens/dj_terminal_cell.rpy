## Uma coluna do terminal, com largura fixa para as linhas ficarem alinhadas (usada via `use`).
## `is_code=False` usa a fonte principal: a mono não tem kana/kanji (GAP-A3).

screen dj_terminal_cell(value, width, value_color, is_code=True):
    frame:
        style "dj_cell"
        xsize width
        yalign 0.5
        if is_code:
            text escape_renpy_text(value) font DJ_CODE_FONT size 19 color value_color
        else:
            text escape_renpy_text(value) font gui.name_text_font size 19 color value_color
