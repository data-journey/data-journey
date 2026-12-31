## Um cartão do tempo livre: retrato de quem está lá, nome do lugar e a ★ do convite.
## Spec: openspec/changes/add-free-time/proposal.md

screen dj_free_time_card(position, place):
    $ mentor_name = get_mentor_display_name(place.mentor_id)
    $ has_invite = bool(dj_waiting_invite(place.mentor_id))

    ## `alt` só enxerga variáveis globais: as da tela precisam ir no `scope`.
    $ alt_scope = {"place": place, "mentor_name": mentor_name}

    button:
        style "dj_free_time_button"
        action Return(position)
        if has_invite:
            alt renpy.substitute(_("[place.name!t], com [mentor_name]. Tem um convite."), alt_scope)
        else:
            alt renpy.substitute(_("[place.name!t], com [mentor_name]."), alt_scope)

        fixed:
            frame:
                xysize DJ_FREE_TIME_PORTRAIT_SIZE
                background Solid(DJ_CYAN_PALE)
                padding (0, 0)
                add "{} neutral".format(place.mentor_id) at dj_card_portrait align (0.5, 0.0)

            if has_invite:
                frame:
                    align (1.0, 0.0)
                    background Solid(DJ_INK)
                    padding (14, 6)
                    text _("★ Convite") font gui.name_text_font size 24 color DJ_GOLD

            vbox:
                ypos DJ_FREE_TIME_PORTRAIT_SIZE[1] + 20
                spacing 6
                text "[place.name!t]" font gui.name_text_font size 32 color DJ_INK
                text _("com [mentor_name]") font gui.text_font size 26 color DJ_INK_MUTED

style dj_free_time_button is default:
    activate_sound DJ_SFX_CLICK
    xysize DJ_FREE_TIME_CARD_SIZE
    padding (30, 30)
    background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
    hover_background dj_bordered_box(DJ_CYAN_PALE, DJ_CYAN_DEEP, border=5)
