## Tela do Notebook — Desafio 3 do Cap. 0: consertar `count_ssr` e `sell_total` (clicar e escolher).
## Esquerda: código real de 2 funções; linhas ► abrem um seletor inline (popover, sem modal).
## Direita: 6 testes agrupados por função (Entrada / Esperado / Obtido / Status); card da mentora.
## 100% delegada ao `FixFunctionsSession` (game/engines/challenges/fix_functions/session.py).
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seção 4)

init python:
    from engines.core.contracts import PENDING_MARK

    DJ_CODE_LINE_HEIGHT = 44
    DJ_CODE_LINE_NO_WIDTH = 52
    DJ_CODE_PANEL_HEIGHT = 596
    DJ_CODE_PANEL_PADDING_Y = 12
    DJ_PICKER_WIDTH = 680
    DJ_PICKER_XPOS = 66
    DJ_PICKER_OPTION_HEIGHT = 48
    DJ_PICKER_OPTION_SPACING = 6
    DJ_PICKER_CHROME_HEIGHT = 56
    DJ_PICKER_GAP = 4
    ## Largura do `●` da opção atual, reservada em todas para o código ficar alinhado
    DJ_PICKER_MARK_WIDTH = 22

    def resolve_picker_ypos(line_index, option_count):
        """Abre o seletor abaixo da linha; se passar do fim do painel, abre acima (mínimo 0)."""
        picker_height = (
            DJ_PICKER_CHROME_HEIGHT
            + option_count * DJ_PICKER_OPTION_HEIGHT
            + max(option_count - 1, 0) * DJ_PICKER_OPTION_SPACING
        )
        below = DJ_CODE_PANEL_PADDING_Y + (line_index + 1) * DJ_CODE_LINE_HEIGHT + DJ_PICKER_GAP
        if below + picker_height <= DJ_CODE_PANEL_HEIGHT:
            return below
        above = DJ_CODE_PANEL_PADDING_Y + line_index * DJ_CODE_LINE_HEIGHT - picker_height - DJ_PICKER_GAP
        return max(above, 0)

    def resolve_code_line_background(line, is_open, is_hinted):
        """Fundo da linha editável: aberta > dica 2 (linha com bug) > editada > faixa discreta."""
        if is_open:
            return dj_accent_box(DJ_DARK_SELECTED, DJ_CYAN, DJ_CYAN, border=1, accent_width=4)
        if is_hinted:
            return dj_accent_box(DJ_DARK_SELECTED, DJ_DARK_BORDER, DJ_CYAN, border=1, accent_width=5)
        if line.is_edited:
            return dj_accent_box(DJ_CODE_EDITED_BG, DJ_DARK_BORDER, DJ_GOLD, border=1, accent_width=4)
        return dj_accent_box(DJ_DARK_BG, DJ_DARK_BG, DJ_DARK_ELEVATED, border=0, accent_width=4)

screen laptop_debug_challenge(challenge_id="ch00_fix_functions", is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = resume_or_create_session(None if dj_training_active else dj_active_session, challenge_id, is_replay)

    $ active_lang = get_active_language()
    on "show" action If(should_open_mission(challenge_id), true=Show("dj_mission_card", session=session, active_lang=active_lang))
    $ is_stale = session.has_untested_edits
    $ code_lines = session.code_lines()
    $ test_groups = session.test_groups(active_lang)
    $ hinted_line_ids = session.hint_line_ids
    $ col_input, col_expected, col_actual, col_status = DJ_DEBUG_TABLE_COLUMNS

    add Solid(DJ_DARK_BG)

    vbox:
        xfill True
        yfill True
        spacing 0

        use dj_challenge_header(session, active_lang, "laptop_debug_challenge", is_replay, _("Restaurar"), _("Restaurar original?"), _("Restaurar código original"))

        hbox:
            xfill True
            ysize DJ_IDE_BODY_HEIGHT
            spacing 0

            ## COLUNA ESQUERDA — Código das 2 funções + seletor inline
            frame:
                xsize DJ_IDE_EDITOR_WIDTH
                yfill True
                background Solid(DJ_DARK_BG)
                padding (22, 16)

                vbox:
                    xfill True
                    yfill True
                    spacing 12

                    side "l r":
                        xfill True
                        text _("Clique numa linha com ► para trocar o código.") size 20 color DJ_SOFT_ON_DARK
                        text _("Tentativas: [session.attempts]") size 20 color DJ_MUTED_ON_DARK

                    fixed:
                        xfill True
                        ysize DJ_CODE_PANEL_HEIGHT

                        frame:
                            xfill True
                            yfill True
                            background None
                            padding (0, DJ_CODE_PANEL_PADDING_Y)

                            vbox:
                                xfill True
                                spacing 0

                                for line in code_lines:
                                    if line.is_editable:
                                        $ is_open = session.open_line_id == line.line_id
                                        $ is_hinted = line.line_id in hinted_line_ids
                                        $ line_no = line.line_no
                                        button:
                                            xfill True
                                            ysize DJ_CODE_LINE_HEIGHT
                                            padding (0, 6, 12, 6)
                                            background resolve_code_line_background(line, is_open, is_hinted)
                                            hover_background dj_accent_box(DJ_DARK_HOVER, DJ_DARK_HOVER, DJ_CYAN, border=0, accent_width=4)
                                            alt __("Linha %(line_no)d: ver correções") % {"line_no": line_no}
                                            action DJInvoke(session.toggle_line_picker, line.line_id)

                                            side "l r":
                                                xfill True
                                                yalign 0.5
                                                hbox:
                                                    spacing 14
                                                    yalign 0.5
                                                    frame:
                                                        style "dj_cell"
                                                        xsize DJ_CODE_LINE_NO_WIDTH
                                                        text str(line_no) font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK xalign 1.0
                                                    text dj_code_markup(line.code) font DJ_MONO_FONT size 21 color DJ_LIGHT_TEXT
                                                hbox:
                                                    spacing 8
                                                    yalign 0.5
                                                    if line.is_edited:
                                                        text _("editada") font gui.name_text_font size 16 color DJ_GOLD yalign 0.5
                                                    text ("▼" if is_open else "►") font gui.name_text_font size 18 color DJ_CYAN yalign 0.5
                                    else:
                                        frame:
                                            xfill True
                                            ysize DJ_CODE_LINE_HEIGHT
                                            background None
                                            padding (0, 6, 12, 6)
                                            hbox:
                                                spacing 14
                                                yalign 0.5
                                                if line.is_blank:
                                                    null width DJ_CODE_LINE_NO_WIDTH
                                                else:
                                                    frame:
                                                        style "dj_cell"
                                                        xsize DJ_CODE_LINE_NO_WIDTH
                                                        text str(line.line_no) font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK xalign 1.0
                                                text dj_code_markup(line.code) font DJ_MONO_FONT size 21 color DJ_LIGHT_TEXT

                        ## Seletor inline: ancorado na linha aberta, por cima das linhas de baixo.
                        if session.open_line_id is not None:
                            $ picker_line_id = session.open_line_id
                            $ picker_index = session.open_line_index
                            $ picker_options = session.line_options(picker_line_id, active_lang)
                            $ picker_line_no = code_lines[picker_index].line_no
                            frame at (dj_row_static if persistent.reduce_motion else dj_toast_fade):
                                xpos DJ_PICKER_XPOS
                                ypos resolve_picker_ypos(picker_index, len(picker_options))
                                xsize DJ_PICKER_WIDTH
                                background dj_accent_box(DJ_DARK_ELEVATED, DJ_CYAN, DJ_CYAN, border=2, accent_width=6)
                                padding (14, 10)

                                vbox:
                                    xfill True
                                    spacing DJ_PICKER_OPTION_SPACING

                                    side "l r":
                                        xfill True
                                        ysize 40
                                        text _("Linha [picker_line_no] • escolha a correção") font gui.name_text_font size 19 color DJ_SOFT_ON_DARK yalign 0.5
                                        textbutton "✕":
                                            style "dj_btn_step_compact"
                                            alt _("Fechar correções")
                                            action DJInvoke(session.close_line_picker)

                                    for option in picker_options:
                                        button:
                                            style "dj_btn_dark"
                                            xfill True
                                            ysize DJ_PICKER_OPTION_HEIGHT
                                            padding (14, 6)
                                            selected option.is_current
                                            action DJInvoke(session.choose_line_option, picker_line_id, option.token)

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
                                                            text "●" font gui.name_text_font size 18 color DJ_CYAN
                                                        else:
                                                            null
                                                    text dj_code_markup(option.code) font DJ_MONO_FONT size 20 color DJ_LIGHT_TEXT yalign 0.5
                                                hbox:
                                                    spacing 8
                                                    yalign 0.5
                                                    if option.label:
                                                        text option.label font gui.name_text_font size 16 color DJ_CYAN yalign 0.5 substitute False
                                                    if option.is_original:
                                                        text _("original") font gui.name_text_font size 16 color DJ_MUTED_ON_DARK yalign 0.5

                    if session.edited_count > 0:
                        $ edited_count = session.edited_count
                        text _("• Linhas editadas: [edited_count]") font gui.name_text_font size 19 color DJ_GOLD ysize 30
                    else:
                        null height 30

                    frame:
                        style "dj_cell"
                        yfill True
                        textbutton _("▶ RODAR TESTES"):
                            xfill True
                            background (dj_bordered_box(DJ_CYAN, DJ_GOLD, border=3) if is_stale else Solid(DJ_CYAN))
                            hover_background Solid(DJ_CYAN_HOVER)
                            padding (24, 14)
                            text_font gui.name_text_font
                            text_size 26
                            text_color DJ_INK
                            text_xalign 0.5
                            action DJInvoke(session.run_tests, active_lang)
                            yalign 1.0

            ## COLUNA DIREITA — Testes por função + Mentora
            vbox:
                xfill True
                yfill True
                spacing 0

                frame:
                    xfill True
                    ysize DJ_IDE_TERMINAL_HEIGHT
                    background Solid(DJ_TERMINAL_BG)
                    padding (24, 16)

                    vbox:
                        xfill True
                        spacing 6

                        side "l r":
                            xfill True
                            hbox:
                                spacing 10
                                yalign 0.5
                                text _("TERMINAL • Testes") font gui.name_text_font size 21 color DJ_SOFT_ON_DARK

                            if is_stale:
                                frame:
                                    background dj_bordered_box(DJ_WARN_BG, DJ_GOLD, border=1)
                                    padding (12, 4)
                                    text _("• CÓDIGO ALTERADO — RETESTE") font gui.name_text_font size 19 color DJ_GOLD
                            else:
                                text _("[session.results.passed_count]/[session.results.case_count] passaram") font gui.name_text_font size 21 color (DJ_PASS if session.can_complete else DJ_SOFT_ON_DARK)

                        ## Cabeçalho (larguras em DJ_DEBUG_TABLE_COLUMNS), recuo de 16 px sob a função
                        frame:
                            xfill True
                            background None
                            padding (34, 0, 12, 0)
                            hbox:
                                spacing 10
                                frame:
                                    style "dj_cell"
                                    xsize col_input
                                    text _("Entrada") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    style "dj_cell"
                                    xsize col_expected
                                    text _("Esperado") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    style "dj_cell"
                                    xsize col_actual
                                    text _("Obtido") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    style "dj_cell"
                                    xsize col_status
                                    text _("Status") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK

                        add Solid(DJ_DARK_BORDER) ysize 2

                        $ case_offset = 0
                        for group in test_groups:
                            $ group_done = (not is_stale) and session.last_result is not None and group.passed == group.total
                            side "l r":
                                xfill True
                                ysize 30
                                text group.function_signature font DJ_MONO_FONT size 20 color DJ_CYAN yalign 0.5 substitute False
                                text "{}/{}{}".format(group.passed, group.total, " ✓" if group_done else "") font gui.name_text_font size 20 color (DJ_PASS if group_done else DJ_SOFT_ON_DARK) yalign 0.5 substitute False

                            for case_idx, case in enumerate(group.cases):
                                $ badge_icon, badge_token, badge_color = format_status_parts(case.status, is_stale)
                                $ row_anim = session.results.row_anim(case) if (not persistent.reduce_motion) else ROW_ANIM_NONE
                                $ row_tf = resolve_row_transform(row_anim, (case_offset + case_idx) * DJ_ROW_ANIM_STAGGER, session.attempts)
                                $ actual_color = DJ_MUTED_ON_DARK if is_stale else (DJ_FAIL if case.status == STATUS_FAIL else DJ_LIGHT_TEXT)
                                frame at row_tf:
                                    xfill True
                                    ysize 40
                                    background resolve_status_row_background(case.status, is_stale)
                                    padding (34, 6, 12, 6)
                                    hbox:
                                        spacing 10
                                        yalign 0.5
                                        frame:
                                            style "dj_cell"
                                            xsize col_input
                                            text case.input_text font gui.name_text_font size 20 color DJ_LIGHT_TEXT substitute False
                                        frame:
                                            style "dj_cell"
                                            xsize col_expected
                                            text case.expected_text font DJ_MONO_FONT size 20 color DJ_SOFT_ON_DARK substitute False
                                        frame:
                                            style "dj_cell"
                                            xsize col_actual
                                            text (PENDING_MARK if is_stale else case.actual_text) font DJ_MONO_FONT size 20 color actual_color substitute False
                                        frame:
                                            style "dj_cell"
                                            xsize col_status
                                            hbox:
                                                spacing 6
                                                text badge_icon font gui.name_text_font size 20 color badge_color substitute False
                                                text badge_token font DJ_MONO_FONT size 20 color badge_color substitute False
                            $ case_offset += len(group.cases)

                use dj_mentor_card(session, active_lang)

        use dj_os_taskbar

    ## Esc / clique direito: fecha primeiro o seletor; só depois age sobre a tela.
    if session.open_line_id is not None:
        key "game_menu" action DJInvoke(session.close_line_picker)
    else:
        key "game_menu" action resolve_challenge_close_action("laptop_debug_challenge", is_replay)

    ## Roda do mouse/PageUp não pode recriar a sessão e apagar o progresso (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
