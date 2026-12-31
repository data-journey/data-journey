## Botões ← e → que recuam uma linha, nos dois modos do editor: digitar e montar com blocos (usada via `use`).
## O recuo mora em `TypedEditorSession.indent_line` (game/engines/core/typed_editor.py).
## Spec: openspec/changes/add-ch01-ep7/proposal.md

init python:
    def dj_indent_field(session, line_id, levels):
        """Botões, Tab e Shift+Tab: recua (ou desfaz o recuo); ao digitar, devolve o teclado para a linha."""
        session.focus_line(line_id)
        session.indent_line(line_id, levels)
        if session.is_typing:
            dj_activate_field(session)

screen dj_indent_buttons(session, line):
    hbox:
        yalign 0.5
        spacing 4
        textbutton "←":
            style "dj_indent_button"
            alt __("Desfazer o recuo da linha %(line_no)d") % {"line_no": line.line_no}
            action DJInvoke(dj_indent_field, session, line.line_id, -1)
        textbutton "→":
            style "dj_indent_button"
            alt __("Recuar a linha %(line_no)d") % {"line_no": line.line_no}
            action DJInvoke(dj_indent_field, session, line.line_id, 1)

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
