## Tela de Crachá de Visitante — Escolha do Nome do Protagonista
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

define DJ_ZORDER_BADGE = 110

screen name_badge():
    modal True
    zorder DJ_ZORDER_BADGE

    default draft_name = DEFAULT_PLAYER_NAME
    ## returnable=True: o Enter dentro do input encerra a tela devolvendo o texto digitado;
    ## o capítulo sanitiza o retorno com `sanitize_player_name` (GAP-A4).
    default badge_input = ScreenVariableInputValue("draft_name", default=True, returnable=True)

    $ role_display = get_player_role_display()

    add Solid(DJ_SCRIM)

    frame:
        xalign 0.5
        yalign 0.5
        xsize 920
        background Solid(DJ_PAPER)
        padding (56, 48)

        vbox:
            spacing 24
            xfill True

            side "l r":
                xfill True
                text _("PIXELNEKO STUDIOS • OPEN HOUSE") font gui.name_text_font size 24 color DJ_PINK
                text _("CRACHÁ DE VISITANTE") font gui.name_text_font size 22 color DJ_INK_MUTED

            add Solid(DJ_INK) ysize 4

            text _("Como devemos chamar você no estágio?") font gui.name_text_font size 40 color DJ_INK
            text _("Digite o nome do protagonista (máx. 16 caracteres). Deixe em branco para usar o padrão.") size 24 color DJ_INK_MUTED

            frame:
                xfill True
                background Solid(DJ_CARD)
                padding (22, 16)
                input:
                    value badge_input
                    length MAX_PLAYER_NAME_LENGTH
                    font gui.name_text_font
                    size 36
                    color DJ_INK

            side "l r":
                xfill True

                text _("Cargo inicial: [role_display]") size 22 color DJ_INK_MUTED yalign 0.5

                textbutton _("Confirmar Crachá ✓"):
                    style "dj_action_button"
                    action Return(sanitize_player_name(draft_name))
