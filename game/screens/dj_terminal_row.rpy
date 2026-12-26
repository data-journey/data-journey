## Uma linha de resultado do terminal: ✓ PASS / ✗ FAIL colorido + as colunas do desafio no bloco (usada via `use`).
## Texto puro, sem caixa; só a SSR vendida ganha fundo vermelho (G1).

screen dj_terminal_row(row, is_stale, row_delay=0.0, row_anim=ROW_ANIM_NONE, run_id=0):
    $ badge_icon, badge_token, badge_color = format_status_parts(row.status, is_stale)

    frame at resolve_row_transform(row_anim, row_delay, run_id):
        style "dj_cell"
        xfill True
        ysize DJ_TERMINAL_ROW_HEIGHT
        background resolve_terminal_row_background(row, is_stale)
        hbox:
            spacing DJ_TABLE_COLUMN_SPACING
            yalign 0.5
            frame:
                style "dj_cell"
                xsize DJ_TERMINAL_STATUS_WIDTH
                hbox:
                    spacing 8
                    text badge_icon font gui.name_text_font size 19 color badge_color substitute False
                    text badge_token font DJ_MONO_FONT size 19 color badge_color substitute False
            transclude
