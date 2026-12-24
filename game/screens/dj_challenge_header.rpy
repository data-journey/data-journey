## Barra superior compartilhada das telas de desafio do Notebook (usada via `use`).
## Chip NOTEBOOK + indicador do trio + título · Caderno, Dica, Resetar/confirmação, Fechar ✕ · enunciado.
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seções 1.1, 2, 4.7)

screen dj_challenge_header(session, active_lang, screen_name, is_replay, reset_label, reset_confirm_label, reset_alt):
    default confirm_reset = False

    $ title_text = session.engine.get_title(active_lang)
    $ prompt_markup = dj_message_markup(session.engine.get_prompt(active_lang))
    $ hint_btn_style = "dj_btn_warning" if session.max_hint_tier == SCAFFOLD_HINT_TIER else "dj_btn_dark"
    $ sequence = session.sequence_position

    frame:
        xfill True
        background dj_bordered_box(DJ_INK, DJ_DARK_BORDER, border=2)
        padding (24, 16)

        vbox:
            spacing 10
            xfill True

            side "l r":
                xfill True
                yalign 0.5

                hbox:
                    spacing 14
                    yalign 0.5
                    frame:
                        background dj_bordered_box(DJ_DARK_SURFACE, DJ_CYAN, border=1)
                        padding (12, 6)
                        text _("NOTEBOOK") font gui.name_text_font size 19 color DJ_CYAN

                    if sequence is not None:
                        $ seq_index, seq_total = sequence
                        frame:
                            background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=1)
                            padding (12, 6)
                            yalign 0.5
                            alt _("Desafio [seq_index] de [seq_total]")
                            hbox:
                                spacing 10
                                text _("DESAFIO [seq_index] DE [seq_total]") font gui.name_text_font size 19 color DJ_SOFT_ON_DARK yalign 0.5
                                hbox:
                                    spacing 6
                                    yalign 0.5
                                    for dash_color in format_trio_dash_colors(seq_index, seq_total):
                                        add Solid(dash_color) xysize DJ_TRIO_DASH_SIZE
                        text title_text font gui.name_text_font size 28 color DJ_LIGHT_TEXT yalign 0.5 xmaximum 520 substitute False
                    else:
                        text title_text font gui.name_text_font size 28 color DJ_LIGHT_TEXT yalign 0.5 substitute False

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
                            action Hide(screen_name)
                    elif dj_training_active:
                        textbutton _("Sair do treino ✕"):
                            style "dj_btn_dark"
                            padding (14, 9)
                            text_size 20
                            alt _("Sair do desafio de treino sem salvar")
                            action Return(None)

            text prompt_markup size 22 color DJ_SOFT_ON_DARK
