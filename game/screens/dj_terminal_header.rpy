## Nomes das colunas do terminal (usado via `use`): `columns` é uma lista de (texto, largura, é código?).

screen dj_terminal_header(columns):
    hbox:
        spacing DJ_TABLE_COLUMN_SPACING
        null width DJ_TERMINAL_STATUS_WIDTH
        for title, width, is_code in columns:
            use dj_terminal_cell(title, width, DJ_IDE_MUTED, is_code)
