## Topo da janela do NekoCode, compartilhado pelas telas de desafio (usado via `use`).
## Barra de título · aba do arquivo, trio, Missão, Caderno, Dica, Resetar/confirmação, Fechar ✕ · README (enunciado).
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seções 1.1, 2, 4.7)
## e openspec/changes/add-notebook-os-frame/proposal.md

screen dj_challenge_header(session, active_lang, screen_name, is_replay, reset_label, reset_confirm_label, reset_alt):
    default confirm_reset = False

    $ title_text = session.engine.get_title(active_lang)
    $ prompt_markup = dj_message_markup(session.engine.get_prompt(active_lang))
    $ hint_btn_style = "dj_btn_warning" if session.max_hint_tier == SCAFFOLD_HINT_TIER else "dj_btn_dark"
    $ sequence = session.sequence_position

    vbox:
        spacing 0

        ## Barra de título da janela
        frame:
            xfill True
            ysize DJ_IDE_TITLE_HEIGHT
            background Solid(DJ_INK)
            padding (20, 0)
            fixed:
                text "NekoCode" font gui.name_text_font size 21 color DJ_LIGHT_TEXT yalign 0.5
                text title_text font gui.name_text_font size 23 color DJ_LIGHT_TEXT align (0.5, 0.5) substitute False
                text "PixelNeko Studios" size 19 color DJ_MUTED_ON_DARK align (1.0, 0.5)

        ## Aba do arquivo, posição no trio e ferramentas
        frame:
            xfill True
            ysize DJ_IDE_TOOLBAR_HEIGHT
            background Solid(DJ_DARK_SURFACE)
            padding (20, 0)

            side "l r":
                xfill True
                yfill True

                hbox:
                    spacing 24
                    yfill True
                    frame:
                        ysize 50
                        yalign 1.0
                        background dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, border=1)
                        padding (22, 0)
                        text session.file_label font DJ_MONO_FONT size 21 color DJ_LIGHT_TEXT yalign 0.5 substitute False

                    if sequence is not None:
                        $ seq_index, seq_total = sequence
                        hbox:
                            spacing 10
                            yalign 0.5
                            text _("DESAFIO [seq_index] DE [seq_total]") font gui.name_text_font size 19 color DJ_SOFT_ON_DARK yalign 0.5
                            hbox:
                                spacing 6
                                yalign 0.5
                                for dash_color in format_trio_dash_colors(seq_index, seq_total):
                                    add Solid(dash_color) xysize DJ_TRIO_DASH_SIZE

                hbox:
                    yalign 0.5
                    spacing 10

                    textbutton _("Missão"):
                        style "dj_btn_dark"
                        padding (14, 9)
                        text_size 20
                        alt _("Reabrir o Cartão de Missão")
                        action Show("dj_mission_card", session=session, active_lang=active_lang)

                    textbutton _("Caderno"):
                        style "dj_btn_dark"
                        padding (14, 9)
                        text_size 20
                        action Show("notebook_glossary", initial_tab=DJ_TAB_CONCEPTS, in_challenge=True)

                    textbutton format_hint_button_label(session):
                        style hint_btn_style
                        padding (14, 9)
                        text_size 20
                        sensitive session.can_request_hint
                        action DJInvoke(session.request_hint, active_lang)

                    ## Resetar pede confirmação na própria barra; confirmar usa estilo destrutivo (GAP-E1).
                    if confirm_reset:
                        textbutton reset_confirm_label:
                            style "dj_btn_danger"
                            padding (14, 9)
                            text_size 20
                            alt reset_alt
                            action [DJInvoke(session.reset_draft), SetScreenVariable("confirm_reset", False)]
                        textbutton _("Cancelar"):
                            style "dj_btn_dark"
                            padding (14, 9)
                            text_size 20
                            action SetScreenVariable("confirm_reset", False)
                    else:
                        textbutton reset_label:
                            style "dj_btn_dark"
                            padding (14, 9)
                            text_size 20
                            alt reset_alt
                            action SetScreenVariable("confirm_reset", True)

                    if is_replay:
                        textbutton _("Fechar ✕"):
                            style "dj_btn_dark"
                            padding (14, 9)
                            text_size 20
                            alt _("Fechar replay do desafio")
                            action resolve_challenge_close_action(screen_name, is_replay)
                    elif dj_training_active:
                        textbutton _("Sair do treino ✕"):
                            style "dj_btn_dark"
                            padding (14, 9)
                            text_size 20
                            alt _("Sair do desafio de treino sem salvar")
                            action resolve_challenge_close_action(screen_name, is_replay)

        ## README: o enunciado fica sempre à vista
        frame:
            xfill True
            ysize DJ_IDE_README_HEIGHT
            background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=1)
            padding (28, 0)
            text prompt_markup size 22 color DJ_SOFT_ON_DARK yalign 0.5
