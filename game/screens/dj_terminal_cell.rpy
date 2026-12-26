## Uma coluna do terminal, com largura fixa para as linhas ficarem alinhadas (usada via `use`).
## `is_code=False` usa a fonte principal: a mono não tem kana/kanji (GAP-A3).

screen dj_terminal_cell(value, width, value_color, is_code=True):
    frame:
        style "dj_cell"
        xsize width
        yalign 0.5
        if is_code:
            text value font DJ_MONO_FONT size 19 color value_color substitute False
        else:
            text value font gui.name_text_font size 19 color value_color substitute False
