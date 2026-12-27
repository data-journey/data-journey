## Lista de versões de uma linha, ancorada nela e por cima das de baixo (usada via `use` pelo editor).
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

init python:
    DJ_PICKER_WIDTH = 760
    DJ_PICKER_XPOS = DJ_EDITOR_GUTTER_WIDTH + 8
    DJ_PICKER_HEADER_HEIGHT = 42
    DJ_PICKER_PADDING_Y = 6
    DJ_PICKER_OPTION_HEIGHT = 44
    ## Largura do `●` da opção atual, reservada em todas para o código ficar alinhado
    DJ_PICKER_MARK_WIDTH = 22

    def resolve_picker_ypos(line_index, line_height, option_count):
        """Abre abaixo da linha, por cima do terminal se preciso; sem espaço, abre acima."""
        picker_height = DJ_PICKER_HEADER_HEIGHT + DJ_PICKER_PADDING_Y * 2 + option_count * DJ_PICKER_OPTION_HEIGHT
        line_top = DJ_IDE_TAB_HEIGHT + DJ_IDE_TOOLBAR_HEIGHT + DJ_EDITOR_PADDING_Y + line_index * line_height
        return resolve_picker_top(line_top, line_height, picker_height, DJ_IDE_BODY_HEIGHT)

screen dj_line_picker(session, active_lang):
    $ line_id = session.open_line_id
    $ line_index = session.open_line_index
    $ code_lines = session.code_lines()
    $ line_no = code_lines[line_index].line_no
    $ line_height = resolve_editor_metrics(len(code_lines)).line_height
    $ options = session.line_options(line_id, active_lang)

    frame at (dj_row_static if persistent.reduce_motion else dj_toast_fade):
        ## Sem isto, clicar no cabeçalho do menu acionaria a linha de código que está atrás.
        modal True
        xpos DJ_PICKER_XPOS
        ypos resolve_picker_ypos(line_index, line_height, len(options))
        xsize DJ_PICKER_WIDTH
        background dj_bordered_box(DJ_IDE_PANEL, DJ_IDE_ACCENT, border=2)
        padding (6, DJ_PICKER_PADDING_Y)

        vbox:
            xfill True
            spacing 0

            side "l r":
                xfill True
                ysize DJ_PICKER_HEADER_HEIGHT
                text _("Linha [line_no] • escolha a versão") size 18 color DJ_IDE_MUTED yalign 0.5 xoffset 12
                textbutton "✕":
                    style "dj_btn_ide_step"
                    ysize DJ_PICKER_HEADER_HEIGHT
                    alt _("Fechar versões")
                    action DJInvoke(session.close_line_picker)

            for option in options:
                button:
                    style "dj_btn_ide_option"
                    xfill True
                    ysize DJ_PICKER_OPTION_HEIGHT
                    selected option.is_current
                    action DJInvoke(session.choose_line_option, line_id, option.token)

                    side "l r":
                        xfill True
                        yalign 0.5
                        hbox:
                            spacing 8
                            yalign 0.5
                            frame:
                                style "dj_cell"
                                xsize DJ_PICKER_MARK_WIDTH
                                yalign 0.5
                                if option.is_current:
                                    text "●" font gui.name_text_font size 16 color DJ_IDE_ACCENT
                                else:
                                    null
                            text dj_code_markup(option.code) font DJ_MONO_FONT size 20 color DJ_IDE_TEXT yalign 0.5
                        hbox:
                            spacing 12
                            yalign 0.5
                            if option.label:
                                text option.label size 19 color DJ_IDE_ACCENT yalign 0.5 substitute False
                            if option.is_original:
                                text _("original") size 19 color DJ_IDE_MUTED yalign 0.5

    ## Esc fecha primeiro este menu; só depois age sobre a tela do desafio.
    key "game_menu" activate_sound DJ_SFX_CLICK action DJInvoke(session.close_line_picker)
