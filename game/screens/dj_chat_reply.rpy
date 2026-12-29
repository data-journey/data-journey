## Respostas do jogador, no pé da janela do NekoSlack. Entra no lugar de `choice` com o chat aberto.
## Spec: openspec/changes/add-nekoslack/proposal.md

screen dj_chat_reply(items):
    zorder DJ_ZORDER_CHAT + 1

    frame:
        xpos DJ_CHAT_POS[0]
        ypos DJ_CHAT_POS[1] + DJ_CHAT_SIZE[1]
        yanchor 1.0
        xsize DJ_CHAT_SIZE[0]
        ysize DJ_CHAT_REPLIES_HEIGHT
        background dj_bordered_box(DJ_DARK_SURFACE, DJ_CYAN, border=2)
        padding (DJ_CHAT_PADDING, 14)

        vbox:
            spacing 8
            text _("Responder:") font gui.name_text_font size 19 color DJ_MUTED_ON_DARK
            for item in items:
                button:
                    xfill True
                    background dj_accent_box(DJ_DARK_ELEVATED, DJ_DARK_BORDER, DJ_CYAN, border=2, accent_width=6)
                    hover_background dj_accent_box(DJ_DARK_HOVER, DJ_CYAN, DJ_CYAN, border=2, accent_width=6)
                    padding (24, 13, 16, 13)
                    action item.action
                    text item.caption size 25 color DJ_LIGHT_TEXT hover_color DJ_CYAN

    ## Sem a caixa de fala por baixo, o menu rápido precisa de um fundo para ser lido.
    add Solid(DJ_PAPER_GLASS) pos DJ_CHAT_QUICK_MENU_POS xysize DJ_CHAT_QUICK_MENU_SIZE
    use quick_menu
