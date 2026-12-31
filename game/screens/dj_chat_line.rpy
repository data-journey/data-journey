## Tela de fala das mensagens: o texto já está na janela; aqui ficam o sinal de clique e o texto do leitor de tela.
## Spec: openspec/changes/add-nekoslack/proposal.md

screen dj_chat_line(who, what):
    zorder DJ_ZORDER_CHAT + 1

    text what id "what" size 1 color DJ_TRANSPARENT
    text "►" font gui.name_text_font size 24 color DJ_CYAN:
        xpos DJ_CHAT_POS[0] + DJ_CHAT_SIZE[0] - DJ_CHAT_PADDING
        ypos DJ_CHAT_POS[1] + DJ_CHAT_SIZE[1] - DJ_CHAT_PADDING
        anchor (1.0, 1.0)

    ## Sem a caixa de fala por baixo, o menu rápido precisa de um fundo para ser lido.
    add Solid(DJ_PAPER_GLASS) pos DJ_CHAT_QUICK_MENU_POS xysize DJ_CHAT_QUICK_MENU_SIZE
    use quick_menu
