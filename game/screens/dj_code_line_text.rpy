## Número da linha + código colorido, iguais em linha fixa e em linha clicável (usado via `use`).

screen dj_code_line_text(line, code_size, is_cursor):
    hbox:
        spacing 26
        yalign 0.5
        frame:
            style "dj_cell"
            xsize DJ_EDITOR_GUTTER_WIDTH - 10
            yalign 0.5
            text str(line.line_no) font DJ_MONO_FONT size 18 color (DJ_IDE_TEXT if is_cursor else DJ_IDE_MUTED) xalign 1.0
        text dj_code_markup(line.code) font DJ_MONO_FONT size code_size color DJ_IDE_TEXT yalign 0.5
