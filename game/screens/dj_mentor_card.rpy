## Painel do chat, à direita do NekoCode: enunciado fixo, mentora e entrega (usado via `use`).
## Retrato (shake no erro), fala com viewport, rótulo DICA/RETESTE, Maestria atual ou motivo do
## bloqueio, e o botão "Entregar ✓" (ou "Concluir Replay ✓" no replay pelo Caderno).
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

screen dj_mentor_card(session, active_lang):
    $ mentor_id, mentor_expr, mentor_msg = session.mentor_panel.content(active_lang)
    $ mentor_name = get_mentor_display_name(mentor_id)
    $ portrait_tag = "{} {}".format(mentor_id, mentor_expr)
    $ should_shake = session.mentor_panel.should_shake and (not persistent.reduce_motion)
    $ blocker_text = session.mentor_panel.completion_blocker(active_lang)
    $ walkthrough_no = session.walkthrough.step_number
    $ walkthrough_total = session.walkthrough.total
    $ is_last_walkthrough_step = session.walkthrough.is_last_step
    $ submit_label = _("Concluir Replay ✓") if session.is_replay else _("Entregar ✓")

    frame:
        xsize DJ_IDE_CHAT_WIDTH
        yfill True
        background Solid(DJ_IDE_PANEL)
        padding (0, 0)

        vbox:
            xfill True
            yfill True
            spacing 0

            ## Enunciado: fica sempre à vista
            frame:
                xfill True
                background Solid(DJ_IDE_BG)
                padding (22, 14, 22, 16)
                vbox:
                    spacing 8
                    text session.engine.get_title(active_lang) font gui.name_text_font size 21 color DJ_IDE_TEXT substitute False
                    text dj_message_markup(session.engine.get_prompt(active_lang)) size 19 color DJ_IDE_SOFT line_spacing 2

            add Solid(DJ_IDE_BORDER) ysize DJ_IDE_DIVIDER

            ## `side "c b"` mede o rodapé (b) primeiro e dá o espaço restante exato ao chat (c)
            side "c b":
                xfill True
                yfill True

                frame:
                    style "dj_cell"
                    xfill True
                    yfill True
                    padding (22, 14, 10, 10)
                    vbox:
                        xfill True
                        yfill True
                        spacing 12

                        hbox:
                            spacing 16
                            frame at (dj_mentor_shake if should_shake else dj_row_static):
                                xysize DJ_CHAT_PORTRAIT_SIZE
                                background dj_bordered_box(DJ_IDE_BG, resolve_mentor_tone_color(session.mentor_panel.tone), border=2)
                                padding (4, 4)
                                add portrait_tag at dj_mini_portrait align (0.5, 1.0)
                            vbox:
                                yalign 0.5
                                spacing 6
                                text mentor_name font gui.name_text_font size 24 color resolve_mentor_name_color(mentor_id) substitute False
                                if session.walkthrough.is_showing:
                                    text _("PASSO [walkthrough_no]/[walkthrough_total]") font gui.name_text_font size 19 color DJ_IDE_ACCENT
                                elif session.showing_hint:
                                    text _("DICA [session.max_hint_tier]/[MAX_HINT_TIER]") font gui.name_text_font size 19 color DJ_IDE_ACCENT
                                elif session.has_untested_edits:
                                    text _("RETESTE PARA CONCLUIR") font gui.name_text_font size 18 color DJ_IDE_WARNING
                                else:
                                    text _("• chat") size 18 color DJ_IDE_MUTED

                        viewport:
                            xfill True
                            yfill True
                            scrollbars "vertical"
                            mousewheel True
                            ## Escapada por `dj_message_markup`: `[`/`{` do código aparecem literais.
                            text dj_message_markup(mentor_msg) size 22 color DJ_IDE_TEXT line_spacing 4

                frame:
                    xfill True
                    background None
                    padding (22, 10, 22, 18)
                    vbox:
                        xfill True
                        spacing 10

                        if session.walkthrough.is_showing:
                            hbox:
                                xalign 1.0
                                spacing 10
                                textbutton _("◄ Voltar"):
                                    style "dj_btn_ide_outline"
                                    sensitive session.walkthrough.step > 0
                                    action DJInvoke(session.walkthrough.previous_step)
                                textbutton (_("Entendi ✓") if is_last_walkthrough_step else _("Próximo ►")):
                                    style "dj_btn_ide_outline"
                                    action DJInvoke(session.walkthrough.next_step)
                        elif session.walkthrough.is_unlocked and not session.can_complete:
                            textbutton _("Lia, me explica o raciocínio"):
                                style "dj_btn_ide_outline"
                                xfill True
                                alt _("Lia explica passo a passo como pensar para acertar")
                                action DJInvoke(session.open_walkthrough)

                        if session.can_complete:
                            $ current_rank_color = get_rank_badge_color(session.last_result.mastery_rank)
                            text _("Maestria atual: RANK [session.last_result.mastery_rank]") font gui.name_text_font size 20 color current_rank_color
                        else:
                            text blocker_text size 19 color (DJ_IDE_WARNING if session.has_untested_edits else DJ_IDE_MUTED) substitute False

                        textbutton submit_label:
                            style "dj_btn_ide_submit"
                            sensitive session.can_complete
                            alt _("Entregar o desafio")
                            if session.is_replay:
                                action DJInvoke(complete_replay_challenge, session)
                            else:
                                action Return(session.build_completion_payload() if session.can_complete else None)
