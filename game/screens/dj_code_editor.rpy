## Editor do NekoCode: aba, barra com o botão de testar e o código (usado via `use`).
## Linhas com ► são clicáveis; ▲ ▼ aparecem só onde a ordem das regras faz parte do desafio.
## Lê `CodeEditorSession` (game/engines/core/code_editor.py); nenhuma regra de jogo mora aqui.
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

init python:
    from engines.challenges.shared.code_display import escape_renpy_text
    from engines.core.editor_layout import resolve_editor_metrics, resolve_picker_top

    DJ_EDITOR_PADDING_Y = 10
    DJ_EDITOR_GUTTER_WIDTH = 64
    DJ_EDITOR_MOVE_WIDTH = 96

    def describe_editor_line(line):
        """Leitor de tela: número, estado (erro ou editada) e código da linha clicável."""
        if line.is_flagged:
            template = __("Linha %(line_no)d com erro: %(code)s. Ver outras versões")
        elif line.is_edited:
            template = __("Linha %(line_no)d editada: %(code)s. Ver outras versões")
        else:
            template = __("Linha %(line_no)d: %(code)s. Ver outras versões")
        return template % {"line_no": line.line_no, "code": escape_renpy_text(line.code.strip())}

    def resolve_editor_line_background(line, session):
        """Fundo da linha: aberta > erro > dica > editada > linha do cursor > nenhum."""
        if not line.is_editable:
            return None
        if line.line_id == session.open_line_id:
            return dj_accent_box(DJ_IDE_SELECTED, DJ_IDE_SELECTED, DJ_IDE_ACCENT, border=0, accent_width=3)
        if line.is_flagged:
            return dj_accent_box(DJ_IDE_ERROR_BG, DJ_IDE_ERROR_BG, DJ_IDE_ERROR, border=0, accent_width=3)
        if line.is_focused:
            return dj_accent_box(DJ_IDE_SELECTED, DJ_IDE_SELECTED, DJ_IDE_ACCENT, border=0, accent_width=3)
        if line.is_edited:
            return dj_accent_box(DJ_IDE_BG, DJ_IDE_BG, DJ_IDE_WARNING, border=0, accent_width=3)
        if line.line_id == session.cursor_line_id:
            return Solid(DJ_IDE_PANEL)
        return None

screen dj_code_editor(session, active_lang, run_label):
    $ code_lines = session.code_lines()
    $ metrics = resolve_editor_metrics(len(code_lines))
    $ line_height, code_size = metrics.line_height, metrics.code_size
    $ has_moves = any(line.move is not None for line in code_lines)
    $ has_indents = any(getattr(line, "can_indent", False) for line in code_lines)
    $ line_width = DJ_IDE_CENTER_WIDTH - (DJ_EDITOR_MOVE_WIDTH if has_moves or has_indents else 0)

    vbox:
        ysize DJ_IDE_EDITOR_HEIGHT
        spacing 0

        ## Faixa de abas: a aba aberta tem a cor do editor
        frame:
            xfill True
            ysize DJ_IDE_TAB_HEIGHT
            background Solid(DJ_IDE_PANEL)
            padding (0, 0)
            frame:
                yfill True
                background Solid(DJ_IDE_BG)
                padding (24, 0)
                text session.file_label font DJ_MONO_FONT size 19 color DJ_IDE_TEXT yalign 0.5 substitute False

        ## Barra do editor: o que fazer + o único botão cheio da janela
        frame:
            xfill True
            ysize DJ_IDE_TOOLBAR_HEIGHT
            background Solid(DJ_IDE_BG)
            padding (24, 0, 12, 0)
            side "l r":
                xfill True
                yalign 0.5
                if session.is_typing and session.can_indent_active_line:
                    text _("Escreva dentro do campo. Tab recua a linha.") size 19 color DJ_IDE_MUTED yalign 0.5
                elif session.is_typing:
                    text _("Escreva dentro dos campos. Tab muda de linha.") size 19 color DJ_IDE_MUTED yalign 0.5
                else:
                    text _("Clique numa linha com ► para trocar o código.") size 19 color DJ_IDE_MUTED yalign 0.5
                hbox:
                    spacing 12
                    if session.has_typing:
                        textbutton (_("Montar com blocos") if session.is_typing else _("Digitar")):
                            style "dj_btn_ide"
                            action DJInvoke(session.switch_mode)
                    textbutton run_label:
                        style ("dj_btn_ide_run_pending" if session.has_untested_edits else "dj_btn_ide_run")
                        action DJInvoke(dj_run_challenge_tests, session, active_lang)

        frame:
            xfill True
            yfill True
            background Solid(DJ_IDE_BG)
            padding (0, DJ_EDITOR_PADDING_Y, 0, 0)

            if session.is_typing:
                use dj_typed_lines(session, active_lang)
            else:
                vbox:
                    spacing 0

                    for line in code_lines:
                        hbox:
                            ysize line_height
                            spacing 0

                            if line.is_editable:
                                button:
                                    xysize (line_width, line_height)
                                    padding (0, 0, 16, 0)
                                    background resolve_editor_line_background(line, session)
                                    hover_background dj_accent_box(DJ_IDE_HOVER, DJ_IDE_HOVER, DJ_IDE_ACCENT, border=0, accent_width=3)
                                    alt describe_editor_line(line)
                                    action DJInvoke(session.toggle_line_picker, line.line_id)

                                    side "l r":
                                        xfill True
                                        yalign 0.5
                                        use dj_code_line_text(line, code_size, line.line_id == session.cursor_line_id)
                                        hbox:
                                            spacing 10
                                            yalign 0.5
                                            if line.is_flagged and line.move is not None:
                                                text _("✗ Mova para o final") font gui.name_text_font size 18 color DJ_IDE_ERROR yalign 0.5
                                            elif line.is_flagged:
                                                text "✗" font gui.name_text_font size 20 color DJ_IDE_ERROR yalign 0.5
                                            elif line.is_edited:
                                                text _("editada") size 19 color DJ_IDE_WARNING yalign 0.5
                                            text ("▼" if line.line_id == session.open_line_id else "►") font gui.name_text_font size 17 color DJ_IDE_ACCENT yalign 0.5
                            else:
                                frame:
                                    xysize (line_width, line_height)
                                    background None
                                    padding (0, 0)
                                    use dj_code_line_text(line, code_size, False)

                            if has_indents and line.can_indent:
                                use dj_indent_buttons(session, line)

                            if line.move is not None:
                                $ rule_alt = {"rule_no": line.move.rule_index + 1}
                                hbox:
                                    yalign 0.5
                                    textbutton "▲":
                                        style "dj_btn_ide_step"
                                        alt __("Mover a regra %(rule_no)d para cima") % rule_alt
                                        sensitive line.move.can_move_up
                                        action DJInvoke(session.move_up, line.move.rule_index)
                                    textbutton "▼":
                                        style "dj_btn_ide_step"
                                        alt __("Mover a regra %(rule_no)d para baixo") % rule_alt
                                        sensitive line.move.can_move_down
                                        action DJInvoke(session.move_down, line.move.rule_index)
