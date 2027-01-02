## Janela do NekoCode, no desenho do Zed: a mesma IDE para todo desafio de código (usada via `use`).
## Projeto | editor com terminal encaixado embaixo | painel do chat (enunciado + mentora) · barra de status.
## As linhas do terminal vêm no bloco. `run_label`: botão de testar. `warning_text`: aviso vermelho do terminal.
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

screen dj_ide_window(session, active_lang, screen_name, is_replay, run_label, warning_text=None):
    default project_files = list_project_files(session, is_training=dj_training_active)

    $ is_stale = session.has_untested_edits

    add Solid(DJ_IDE_BORDER)

    vbox:
        xfill True
        yfill True
        ## O fundo da janela aparece nos vãos de 1 px: são as divisórias dos painéis.
        spacing DJ_IDE_DIVIDER

        use dj_challenge_header(session, active_lang, screen_name, is_replay)

        hbox:
            xfill True
            ysize DJ_IDE_BODY_HEIGHT
            spacing DJ_IDE_DIVIDER

            use dj_project_panel(session, project_files)

            fixed:
                xysize (DJ_IDE_CENTER_WIDTH, DJ_IDE_BODY_HEIGHT)

                vbox:
                    spacing DJ_IDE_DIVIDER

                    use dj_code_editor(session, active_lang, run_label)

                    frame:
                        xfill True
                        ysize DJ_IDE_TERMINAL_HEIGHT
                        background Solid(DJ_IDE_BG)
                        padding (22, 4, 22, 8)

                        vbox:
                            xfill True
                            spacing 2

                            side "l r":
                                xfill True
                                ysize 36
                                ## Texto traduzível na fonte principal: a mono não tem kana/kanji (GAP-A3).
                                text _("TERMINAL • Testes") font gui.name_text_font size 18 color DJ_IDE_MUTED yalign 0.5
                                if is_stale:
                                    text _("• CÓDIGO ALTERADO — RETESTE") font gui.name_text_font size 18 color DJ_IDE_WARNING yalign 0.5
                                elif warning_text:
                                    text warning_text font gui.name_text_font size 18 color DJ_IDE_ERROR yalign 0.5
                                else:
                                    text _("[session.results.passed_count]/[session.results.case_count] passaram") font gui.name_text_font size 18 color (DJ_IDE_SUCCESS if session.can_complete else DJ_IDE_MUTED) yalign 0.5

                            text session.test_command font DJ_MONO_FONT size 19 color DJ_IDE_TEXT substitute False
                            transclude

                ## Por cima do editor e do terminal, como um menu que cai da linha
                if session.open_line_index is not None:
                    use dj_line_picker(session, active_lang)

            use dj_mentor_card(session, active_lang)

        use dj_ide_statusbar(session)
        use dj_os_taskbar(session.engine.definition.clock)

    ## Roda do mouse/PageUp não pode recriar a sessão e apagar o progresso (GAP-A2).
    ## Tab ligaria o avanço rápido da história; ao digitar, ele muda de linha (dj_typed_lines).
    if not session.is_typing:
        if session.has_typing and session.can_indent_active_line:
            key "K_TAB" action DJInvoke(dj_indent_field, session, session.active_line_id, 1)
            key "shift_K_TAB" action DJInvoke(dj_indent_field, session, session.active_line_id, -1)
        else:
            key "toggle_skip" action NullAction()
    else:
        ## Depois do cartão da mentora, para receber a tecla antes dele: o mouse parado num botão dela roubava o Enter.
        key ["K_RETURN", "K_KP_ENTER"] action DJInvoke(dj_confirm_field, session, active_lang)
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
