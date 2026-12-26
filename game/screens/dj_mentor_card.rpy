## Chat da mentora + entrega, compartilhado pelas telas de desafio do Notebook (usado via `use`).
## Retrato (shake no erro), fala com viewport, rótulo DICA/RETESTE, Maestria atual ou motivo do
## bloqueio, e o botão "Entregar ✓" (ou "Concluir Replay ✓" no replay pelo Caderno).
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seção 5)

screen dj_mentor_card(session, active_lang):
    $ mentor_id, mentor_expr, mentor_msg = session.mentor_panel.content(active_lang)
    $ mentor_name = get_mentor_display_name(mentor_id)
    $ portrait_tag = "{} {}".format(mentor_id, mentor_expr)
    $ should_shake = session.mentor_panel.should_shake and (not persistent.reduce_motion)
    $ blocker_text = session.mentor_panel.completion_blocker(active_lang)
    $ portrait_border = DJ_FAIL if should_shake else DJ_DARK_BORDER
    $ walkthrough_no = session.walkthrough.step_number
    $ walkthrough_total = session.walkthrough.total
    $ is_last_walkthrough_step = session.walkthrough.is_last_step

    frame:
        xfill True
        yfill True
        background resolve_mentor_panel_background(session.mentor_panel.tone)
        padding (28, 0, 22, 14)

        vbox:
            xfill True
            yfill True
            spacing 8

            ## Cabeçalho do chat: quem fala + o que está na tela (DICA, PASSO, RETESTE)
            frame:
                style "dj_cell"
                xfill True
                ysize 46
                side "l r":
                    xfill True
                    yalign 0.6
                    hbox:
                        spacing 12
                        yalign 0.5
                        text mentor_name font gui.name_text_font size 25 color resolve_mentor_name_color(mentor_id) substitute False
                        text _("• chat") size 19 color DJ_MUTED_ON_DARK yalign 0.5
                    if session.walkthrough.is_showing:
                        text _("PASSO [walkthrough_no]/[walkthrough_total]") font gui.name_text_font size 22 color DJ_CYAN yalign 0.5
                    elif session.showing_hint:
                        text _("DICA [session.max_hint_tier]/3") font gui.name_text_font size 22 color DJ_CYAN yalign 0.5
                    elif session.has_untested_edits:
                        text _("RETESTE PARA CONCLUIR") font gui.name_text_font size 20 color DJ_GOLD yalign 0.5
                    else:
                        null

            hbox:
                xfill True
                yfill True
                spacing 22

                if should_shake:
                    frame at dj_mentor_shake:
                        xsize 140
                        ysize 210
                        yalign 0.5
                        background dj_bordered_box(DJ_DARK_SURFACE, portrait_border, border=2)
                        padding (8, 8)
                        add portrait_tag at dj_mini_portrait xalign 0.5 yalign 0.5
                else:
                    frame:
                        xsize 140
                        ysize 210
                        yalign 0.5
                        background dj_bordered_box(DJ_DARK_SURFACE, portrait_border, border=2)
                        padding (8, 8)
                        add portrait_tag at dj_mini_portrait xalign 0.5 yalign 0.5

                ## `side "c b"` mede o rodapé (b) primeiro e dá o espaço restante exato ao viewport (c)
                side "c b":
                    xfill True
                    yfill True
                    spacing 10

                    viewport:
                        xfill True
                        yfill True
                        scrollbars "vertical"
                        mousewheel True

                        frame:
                            background Solid(DJ_DARK_ELEVATED)
                            padding (16, 10)
                            ## Escapada por `dj_message_markup`: `[`/`{` do código aparecem literais.
                            text dj_message_markup(mentor_msg) size 23 color DJ_LIGHT_TEXT

                    vbox:
                        xfill True
                        spacing 10

                        if session.walkthrough.is_showing:
                            hbox:
                                xalign 1.0
                                spacing 12
                                textbutton _("◄ Voltar"):
                                    style "dj_btn_dark"
                                    sensitive session.walkthrough.step > 0
                                    action DJInvoke(session.walkthrough.previous_step)
                                textbutton (_("Entendi ✓") if is_last_walkthrough_step else _("Próximo ►")):
                                    style "dj_btn_primary"
                                    action DJInvoke(session.walkthrough.next_step)
                        elif session.walkthrough.is_unlocked and not session.can_complete:
                            textbutton _("Lia, me explica o raciocínio"):
                                style "dj_btn_primary"
                                xalign 1.0
                                alt _("Lia explica passo a passo como pensar para acertar")
                                action DJInvoke(session.open_walkthrough)

                        side "l r":
                            xfill True

                            if session.can_complete:
                                $ current_rank_color = get_rank_badge_color(session.last_result.mastery_rank)
                                text _("Maestria atual: RANK [session.last_result.mastery_rank]") font gui.name_text_font size 22 color current_rank_color yalign 0.5
                            else:
                                text blocker_text font gui.name_text_font size 20 color (DJ_GOLD if session.has_untested_edits else DJ_MUTED_ON_DARK) yalign 0.5 substitute False

                            if session.is_replay:
                                textbutton _("Concluir Replay ✓"):
                                    background Solid(DJ_PASS)
                                    hover_background Solid(DJ_PASS_HOVER)
                                    insensitive_background Solid(DJ_DARK_DISABLED_BG)
                                    padding (26, 14)
                                    text_font gui.name_text_font
                                    text_size 24
                                    text_color DJ_INK
                                    text_insensitive_color DJ_DISABLED_TEXT
                                    sensitive session.can_complete
                                    action DJInvoke(complete_replay_challenge, session)
                            else:
                                textbutton _("Entregar ✓"):
                                    background Solid(DJ_PASS)
                                    hover_background Solid(DJ_PASS_HOVER)
                                    insensitive_background Solid(DJ_DARK_DISABLED_BG)
                                    padding (26, 14)
                                    text_font gui.name_text_font
                                    text_size 24
                                    text_color DJ_INK
                                    text_insensitive_color DJ_DISABLED_TEXT
                                    sensitive session.can_complete
                                    alt _("Entregar o desafio")
                                    action Return(session.build_completion_payload() if session.can_complete else None)
