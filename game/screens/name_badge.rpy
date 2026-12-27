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
        xsize 940
        background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
        padding (56, 48)

        vbox:
            spacing 24
            xfill True

            side "l r":
                xfill True
                text _("PIXELNEKO STUDIOS • OPEN HOUSE") font gui.name_text_font size 23 color DJ_PINK_DEEP
                text _("CRACHÁ DE VISITANTE") font gui.name_text_font size 21 color DJ_INK_MUTED

            add Solid(DJ_INK) ysize 4

            text _("Que nome vai no crachá?") font gui.name_text_font size 40 color DJ_INK
            text _("Digite o nome do protagonista (máx. 16 caracteres). Deixe em branco para usar o padrão.") size 24 color DJ_INK_MUTED

            ## Campo com contorno tinta nítido para sinalizar área editável
            frame:
                xfill True
                background dj_bordered_box(DJ_CARD, DJ_INK, border=2)
                padding (22, 16)
                input:
                    value badge_input
                    length MAX_PLAYER_NAME_LENGTH
                    font gui.name_text_font
                    size 36
                    color DJ_INK

            side "l r":
                xfill True

                text _("Cargo inicial: [role_display]") font gui.name_text_font size 22 color DJ_CYAN_DEEP yalign 0.5

                hbox:
                    spacing 14
                    textbutton _("Menu"):
                        style "dj_btn_editorial"
                        alt _("Abrir o menu do jogo: salvar e preferências")
                        action DJ_OPEN_GAME_MENU
                    textbutton _("Confirmar Crachá ✓"):
                        style "dj_btn_primary"
                        action Return(sanitize_player_name(draft_name))

    ## O crachá é obrigatório: Esc / clique direito abrem o menu do jogo.
    key "game_menu" activate_sound DJ_SFX_CLICK action DJ_OPEN_GAME_MENU

    ## Roda do mouse/PageUp não pode voltar a história por baixo desta tela (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
