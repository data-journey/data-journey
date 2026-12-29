## Linhas do editor com 1 campo de texto cada (modo "Digitar" dos desafios do Cap. 1), usada via `use`.
## Lê `TypedEditorSession` (game/engines/core/typed_editor.py); nenhuma regra de jogo mora aqui.
## Spec: openspec/changes/add-typed-editor-prototype/proposal.md

init python:
    from engines.core.typed_engine import MAX_PIECE_CHARS


    class DJPieceInputValue(InputValue, FieldEquality):
        """O texto de uma linha, guardado na Session: entra no save junto com ela."""

        identity_fields = ("session",)
        ## Com `restore_count`, restaurar solta o campo antigo e o teclado volta para a linha ativa.
        equality_fields = ("line_id", "restore_count")

        def __init__(self, session, line_id):
            self.session = session
            self.line_id = line_id
            self.restore_count = session.restore_count
            self.default = line_id == session.active_line_id

        def get_text(self):
            return self.session.typed_pieces[self.line_id]

        def set_text(self, text):
            self.session.set_piece(self.line_id, text)
            renpy.restart_interaction()

    def dj_activate_field(session):
        """Leva o teclado para o campo da linha ativa."""
        renpy.set_editable_input_value(DJPieceInputValue(session, session.active_line_id), True)

    def dj_focus_field(session, line_id):
        session.focus_line(line_id)
        dj_activate_field(session)

    def dj_focus_next_field(session):
        session.focus_next_line()
        dj_activate_field(session)

    def dj_tab_key(session):
        """Tab: recua a linha ativa quando ela pode ser recuada; senão vai para o próximo campo."""
        if session.can_indent_active_line:
            session.indent_line(session.active_line_id, 1)
            dj_activate_field(session)
        else:
            dj_focus_next_field(session)

    def dj_indent_field(session, line_id, levels):
        """Botões e Shift+Tab: recua (ou desfaz o recuo) e devolve o teclado para a linha."""
        session.focus_line(line_id)
        session.indent_line(line_id, levels)
        dj_activate_field(session)

    def dj_confirm_field(session, language):
        """Enter: vai para a próxima linha; na última, testa."""
        if session.is_on_last_line:
            dj_run_challenge_tests(session, language)
        else:
            dj_focus_next_field(session)

    def describe_typed_line(line):
        """Leitor de tela: número e código da linha."""
        code = escape_renpy_text(line.code)
        return __("Linha %(line_no)d: %(code)s. Escrever nesta linha") % {"line_no": line.line_no, "code": code}

define DJ_FIELD_MIN_WIDTH = 150
define DJ_FIELD_CARET_WIDTH = 2
## Um nível de recuo na tela: a guia e 3 espaços, a mesma largura dos 4 espaços do código.
define DJ_INDENT_GUIDE = "│   "

screen dj_typed_lines(session, active_lang):
    $ code_lines = session.code_lines()
    $ metrics = resolve_editor_metrics(len(code_lines))

    vbox:
        spacing 0
        ## O índice muda ao restaurar: campo novo, com o cursor no fim do texto.
        for line index (line.line_no, session.restore_count) in code_lines:
            $ is_active = line.line_id == session.active_line_id
            frame:
                xysize (DJ_IDE_CENTER_WIDTH, metrics.line_height)
                padding (0, 0)
                background resolve_editor_line_background(line, session)

                hbox:
                    yalign 0.5
                    frame:
                        style "dj_cell"
                        xsize DJ_EDITOR_GUTTER_WIDTH + 16
                        yalign 0.5
                        text str(line.line_no) font DJ_MONO_FONT size 18 color (DJ_IDE_TEXT if is_active else DJ_IDE_MUTED) xpos DJ_EDITOR_GUTTER_WIDTH - 10 xanchor 1.0
                    if line.indent_level:
                        text DJ_INDENT_GUIDE * line.indent_level font DJ_CODE_FONT size metrics.code_size color DJ_IDE_MUTED yalign 0.5
                    text dj_code_markup(line.prefix) font DJ_CODE_FONT size metrics.code_size color DJ_IDE_TEXT yalign 0.5
                    if line.is_editable:
                        button:
                            xminimum DJ_FIELD_MIN_WIDTH
                            yalign 0.5
                            padding (8, 2)
                            background dj_bordered_box(DJ_IDE_PANEL, DJ_IDE_ACCENT if is_active else DJ_IDE_BORDER, border=2)
                            hover_background dj_bordered_box(DJ_IDE_HOVER, DJ_IDE_ACCENT, border=2)
                            alt describe_typed_line(line)
                            action DJInvoke(dj_focus_field, session, line.line_id)
                            input:
                                value DJPieceInputValue(session, line.line_id)
                                length MAX_PIECE_CHARS
                                copypaste True
                                action DJInvoke(dj_confirm_field, session, active_lang)
                                font DJ_CODE_FONT
                                size metrics.code_size
                                color DJ_IDE_TEXT
                                caret Solid(DJ_IDE_ACCENT, xysize=(DJ_FIELD_CARET_WIDTH, metrics.code_size))
                        text dj_code_markup(line.suffix) font DJ_CODE_FONT size metrics.code_size color DJ_IDE_TEXT yalign 0.5
                    if line.can_indent:
                        null width 12
                        textbutton "←":
                            style "dj_indent_button"
                            alt __("Desfazer o recuo da linha %(line_no)d") % {"line_no": line.line_no}
                            action DJInvoke(dj_indent_field, session, line.line_id, -1)
                        textbutton "→":
                            style "dj_indent_button"
                            alt __("Recuar a linha %(line_no)d") % {"line_no": line.line_no}
                            action DJInvoke(dj_indent_field, session, line.line_id, 1)
                    if line.is_flagged:
                        text "  ✗" font gui.name_text_font size 20 color DJ_IDE_ERROR yalign 0.5

    ## Sem isto, Tab ligaria o avanço rápido da história.
    key "K_TAB" action DJInvoke(dj_tab_key, session)
    key "shift_K_TAB" action If(session.can_indent_active_line, true=DJInvoke(dj_indent_field, session, session.active_line_id, -1))

style dj_indent_button is button:
    yalign 0.5
    padding (10, 2)
    background dj_bordered_box(DJ_IDE_PANEL, DJ_IDE_BORDER, border=2)
    hover_background dj_bordered_box(DJ_IDE_HOVER, DJ_IDE_ACCENT, border=2)

style dj_indent_button_text is button_text:
    font DJ_CODE_FONT
    size 20
    color DJ_IDE_TEXT
    hover_color DJ_IDE_ACCENT
