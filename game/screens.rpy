## Telas padrão do Ren'Py 8.x estilizadas na paleta Mangá Moderno Colorido
## Dual-Mode: Editorial Claro (#FAF6EE + contorno #1A233A) vs. Sistema/IDE Escuro (#161B26).
## 4 famílias semânticas de botão: Primário, Editorial, Escuro/IDE e Atenção/Perigo.

init offset = -1

## Estilos base ----------------------------------------------------------------

style default:
    font gui.text_font
    size gui.text_size
    color gui.text_color
    ## Sem isto o Ren'Py troca `▶` pelo emoji azul da fonte Twemoji (G3A-U4).
    prefer_emoji False
    ## Sem ligaduras: no código, `==` e `!=` precisam aparecer como se digita, não como um símbolo só.
    font_features {"calt": False, "liga": False, "clig": False}

## Célula de tabela: só reserva a largura da coluna, sem fundo nem margem (G3A-U3).
style dj_cell is frame:
    background None
    padding (0, 0)

## Som de clique em todo botão; as famílias abaixo não herdam deste estilo, então repetem a linha.
style button:
    activate_sound DJ_SFX_CLICK

style button_text:
    font gui.interface_text_font
    size gui.interface_text_size
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color

style label_text:
    font gui.name_text_font
    size gui.label_text_size
    color DJ_CYAN

style bar:
    ysize 18
    yalign 0.5
    left_bar Solid(DJ_CYAN)
    right_bar Solid(DJ_DARK_BORDER)
    ## Moldura clara no mouse e no foco do teclado: sem ela não dá para saber em qual barra se está.
    hover_left_bar dj_bordered_box(DJ_CYAN, DJ_LIGHT_TEXT, border=2)
    hover_right_bar dj_bordered_box(DJ_DARK_BORDER, DJ_LIGHT_TEXT, border=2)

## Barra que o jogador arrasta (volume, velocidade do texto). O Ren'Py usa `slider`, não `bar`, para as
## Preferências: sem este estilo a barra existe, mas não aparece.
style slider is bar:
    ysize 24
    thumb Solid(DJ_LIGHT_TEXT, xsize=10)
    hover_thumb Solid(DJ_GOLD, xsize=10)

style vscrollbar:
    xsize 12
    base_bar Solid(DJ_INK)
    thumb Solid(DJ_CYAN)
    hover_thumb Solid(DJ_GOLD)
    unscrollable "hide"

## Família 1 — CTA Primário (Modo Editorial Claro & Menu Principal)
style dj_btn_primary:
    activate_sound DJ_SFX_CLICK
    background dj_accent_box(DJ_INK, DJ_INK, DJ_CYAN, border=2, accent_width=6)
    hover_background dj_accent_box(DJ_CYAN_DEEP, DJ_INK, DJ_GOLD, border=2, accent_width=6)
    selected_background dj_accent_box(DJ_CYAN_DEEP, DJ_INK, DJ_GOLD, border=2, accent_width=6)
    selected_hover_background dj_accent_box(DJ_CYAN_DEEP, DJ_CYAN, DJ_GOLD, border=4, accent_width=6)
    insensitive_background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=2)
    padding (24, 14)

style dj_btn_primary_text:
    font gui.name_text_font
    size 26
    idle_color DJ_PAPER
    hover_color DJ_PAPER
    selected_color DJ_GOLD
    insensitive_color DJ_INK_MUTED

## Variante para linhas de lista e rodapés de modal
style dj_btn_primary_compact is dj_btn_primary:
    padding (22, 10)

style dj_btn_primary_compact_text is dj_btn_primary_text:
    size 22

## Família 2 — Botão Editorial Claro (Ações secundárias sobre #FAF6EE)
style dj_btn_editorial:
    activate_sound DJ_SFX_CLICK
    background dj_bordered_box(DJ_CARD, DJ_INK, border=2)
    hover_background dj_bordered_box(DJ_CYAN_PALE, DJ_CYAN_DEEP, border=2)
    selected_background dj_bordered_box(DJ_INK, DJ_INK, border=2)
    selected_hover_background dj_bordered_box(DJ_INK, DJ_CYAN, border=4)
    insensitive_background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=2)
    padding (22, 13)

style dj_btn_editorial_text:
    font gui.name_text_font
    size 25
    idle_color DJ_INK
    hover_color DJ_CYAN_DEEP
    selected_color DJ_PAPER
    insensitive_color DJ_INK_MUTED

## Abas Editoriais (Caderno e seletor de idioma no Menu Principal)
style dj_btn_tab:
    activate_sound DJ_SFX_CLICK
    background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=2)
    hover_background dj_bordered_box(DJ_CYAN_PALE, DJ_CYAN_DEEP, border=2)
    selected_background dj_bordered_box(DJ_INK, DJ_INK, border=2)
    selected_hover_background dj_bordered_box(DJ_INK, DJ_CYAN, border=4)
    insensitive_background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=2)
    padding (20, 12)

style dj_btn_tab_text:
    font gui.name_text_font
    size 23
    idle_color DJ_INK_MUTED
    hover_color DJ_INK
    selected_color DJ_PAPER
    insensitive_color DJ_INK_MUTED

## Família 3 — Botão Escuro / IDE (Notebook, Preferências e Saves)
style dj_btn_dark:
    activate_sound DJ_SFX_CLICK
    background dj_bordered_box(DJ_DARK_ELEVATED, DJ_DARK_BORDER, border=2)
    hover_background dj_bordered_box(DJ_DARK_HOVER, DJ_CYAN, border=2)
    selected_background dj_bordered_box(DJ_DARK_SELECTED, DJ_CYAN, border=2)
    selected_hover_background dj_bordered_box(DJ_DARK_SELECTED, DJ_LIGHT_TEXT, border=4)
    insensitive_background dj_bordered_box(DJ_DARK_DISABLED_BG, DJ_DARK_BORDER, border=2)
    padding (22, 13)

style dj_btn_dark_text:
    font gui.name_text_font
    size 25
    idle_color DJ_LIGHT_TEXT
    hover_color DJ_CYAN
    selected_color DJ_GOLD
    insensitive_color DJ_DISABLED_TEXT

## Família IDE — botões sem moldura do NekoCode, como na barra do Zed
style dj_btn_ide:
    activate_sound DJ_SFX_CLICK
    background None
    ## Moldura azul no hover e no foco do teclado: só o fundo muda pouco demais para notar.
    hover_background dj_bordered_box(DJ_IDE_HOVER, DJ_IDE_ACCENT, border=2)
    padding (14, 8)
    yalign 0.5

style dj_btn_ide_text:
    font gui.text_font
    size 19
    idle_color DJ_IDE_SOFT
    hover_color DJ_IDE_TEXT
    insensitive_color DJ_IDE_DISABLED

style dj_btn_ide_warning is dj_btn_ide

style dj_btn_ide_warning_text is dj_btn_ide_text:
    idle_color DJ_IDE_WARNING

style dj_btn_ide_danger is dj_btn_ide:
    background Solid(DJ_DANGER_BG)
    hover_background dj_bordered_box(DJ_DANGER_HOVER, DJ_LIGHT_TEXT, border=2)

style dj_btn_ide_danger_text is dj_btn_ide_text:
    idle_color DJ_LIGHT_TEXT

style dj_btn_ide_step is dj_btn_ide:
    xysize (46, 46)
    padding (0, 0)

style dj_btn_ide_step_text is dj_btn_ide_text:
    font gui.name_text_font
    size 18
    align (0.5, 0.5)

style dj_btn_ide_outline is dj_btn_ide:
    background dj_bordered_box(DJ_IDE_PANEL, DJ_IDE_BORDER, border=1)
    hover_background dj_bordered_box(DJ_IDE_HOVER, DJ_IDE_ACCENT, border=2)
    padding (18, 10)

style dj_btn_ide_outline_text is dj_btn_ide_text:
    xalign 0.5

style dj_btn_ide_option is dj_btn_ide:
    selected_background Solid(DJ_IDE_SELECTED)
    selected_hover_background dj_bordered_box(DJ_IDE_SELECTED, DJ_IDE_ACCENT, border=2)
    padding (12, 0)

## Os dois botões cheios da janela: testar e entregar
style dj_btn_ide_run is dj_btn_ide:
    ## Testar toca acerto ou erro (`dj_run_challenge_tests`), não o clique
    activate_sound None
    background Solid(DJ_IDE_ACCENT)
    hover_background dj_bordered_box(DJ_IDE_ACCENT_HOVER, DJ_IDE_TEXT, border=3)
    padding (20, 8)

style dj_btn_ide_run_text is dj_btn_ide_text:
    font gui.name_text_font
    size 20
    idle_color DJ_IDE_BG
    hover_color DJ_IDE_BG

style dj_btn_ide_submit is dj_btn_ide_run:
    activate_sound DJ_SFX_CLICK
    background Solid(DJ_IDE_SUCCESS)
    hover_background dj_bordered_box(DJ_IDE_SUCCESS_HOVER, DJ_IDE_TEXT, border=3)
    insensitive_background dj_bordered_box(DJ_IDE_PANEL, DJ_IDE_BORDER, border=1)
    xfill True
    padding (20, 13)

style dj_btn_ide_submit_text is dj_btn_ide_run_text:
    size 23
    xalign 0.5

## Testar com edição pendente: moldura amarela
style dj_btn_ide_run_pending is dj_btn_ide_run:
    background dj_bordered_box(DJ_IDE_ACCENT, DJ_IDE_WARNING, border=3)

style dj_btn_ide_run_pending_text is dj_btn_ide_run_text

## "Entendi, abrir o código" do Cartão de Missão: botão cheio sobre o rodapé escuro
style dj_btn_mission is dj_btn_primary_compact:
    background Solid(DJ_CYAN)
    hover_background dj_bordered_box(DJ_CYAN_PALE, DJ_LIGHT_TEXT, border=2)

style dj_btn_mission_text is dj_btn_primary_compact_text:
    idle_color DJ_INK
    hover_color DJ_INK

## Família 4 — Destrutivo (Resetar / Apagar Save)
style dj_btn_danger:
    activate_sound DJ_SFX_CLICK
    background dj_bordered_box(DJ_DANGER_BG, DJ_FAIL, border=2)
    hover_background dj_bordered_box(DJ_DANGER_HOVER, DJ_FAIL, border=2)
    insensitive_background dj_bordered_box(DJ_DARK_DISABLED_BG, DJ_DARK_BORDER, border=2)
    padding (20, 12)

style dj_btn_danger_text:
    font gui.name_text_font
    size 22
    idle_color DJ_LIGHT_TEXT
    hover_color DJ_LIGHT_TEXT
    insensitive_color DJ_DISABLED_TEXT

## Menu rápido: alvo de clique >= 44 px + contraste WCAG AA+ (GAP-B3)
style dj_quick_button:
    activate_sound DJ_SFX_CLICK
    padding (11, 9)
    hover_background Solid(DJ_CYAN_PALE)

style dj_quick_button_text:
    font gui.name_text_font
    size 20
    idle_color DJ_INK_MUTED
    hover_color DJ_PINK_DEEP
    selected_color DJ_PINK_DEEP
    insensitive_color DJ_QUICK_DISABLED

style dj_quick_caderno_button is dj_btn_primary:
    padding (20, 8, 16, 8)

style dj_quick_caderno_button_text is dj_btn_primary_text:
    size 20

## Botão "Apagar" no canto do slot de save
style dj_slot_delete_button is dj_btn_danger:
    padding (14, 10)

style dj_slot_delete_button_text is dj_btn_danger_text:
    size 20

## Tela de Diálogo (Say — Caixa Editorial Mangá com contorno tinta) ------------

screen say(who, what):
    style_prefix "say"

    window:
        id "window"
        xalign 0.5
        yalign 1.0
        yoffset -18
        xsize gui.textbox_width
        ysize gui.textbox_height
        background dj_bordered_box(DJ_PAPER_GLASS, DJ_INK, border=3)
        padding (0, 0)

        ## Filete superior sutil de tinta mangá
        add Solid(DJ_INK) xsize gui.textbox_width ysize 6 ypos 0

        if who is not None:
            frame:
                id "namebox"
                xpos gui.name_xpos
                ypos gui.name_ypos
                background dj_bordered_box(DJ_INK, DJ_INK, border=2)
                padding (26, 9)
                text who id "who":
                    font gui.name_text_font
                    size gui.name_text_size

        text what id "what":
            xpos gui.dialogue_xpos
            ypos gui.dialogue_ypos
            xsize gui.dialogue_width
            font gui.text_font
            size gui.text_size
            color DJ_INK

    use quick_menu

## Menu Rápido Inferior (mesma largura/alinhamento exatos do texto de diálogo: x=168..1752)

screen quick_menu():
    zorder 100

    if quick_menu:
        vbox:
            xalign 0.5
            xsize gui.dialogue_width
            ypos 1051
            yanchor 1.0
            spacing 6

            ## Filete divisório sutil separando área de leitura da barra de ações
            add Solid(DJ_PAPER_BORDER) ysize 1

            side "l r":
                xfill True
                yalign 0.5

                ## Esquerda: Caderno do Estagiário (destaque editorial, alvo >= 44 px)
                textbutton _("Caderno"):
                    style "dj_quick_caderno_button"
                    action Show("notebook_glossary", initial_tab=DJ_TAB_CONCEPTS, in_challenge=False)

                ## Direita: Controles padrão de VN alinhados em x=1752 (45px de folga da borda)
                hbox:
                    yalign 0.5
                    spacing 6

                    textbutton _("Voltar") action Rollback() style "dj_quick_button"
                    textbutton _("Histórico") action ShowMenu("history") style "dj_quick_button"
                    textbutton _("Auto") action Preference("auto-forward", "toggle") style "dj_quick_button"
                    textbutton _("Pular") action Skip() style "dj_quick_button"
                    textbutton _("Salvar") action ShowMenu("save") style "dj_quick_button"
                    textbutton _("Carregar") action ShowMenu("load") style "dj_quick_button"
                    textbutton _("Config") action ShowMenu("preferences") style "dj_quick_button"

## Tela de Escolhas (Choice — Contorno tinta + faixa rosa para contrastar no lobby)

## Com ilustração na tela, as opções descem para o lugar da caixa de fala: os rostos ficam livres.
define DJ_CHOICE_CG_BOTTOM = 972

screen choice(items):
    $ covers_cg = "cg" in renpy.get_showing_tags()
    vbox:
        xalign 0.5
        ypos (DJ_CHOICE_CG_BOTTOM if covers_cg else 0.44)
        yanchor (1.0 if covers_cg else 0.44)
        spacing gui.choice_spacing

        for i in items:
            button:
                xsize gui.choice_button_width
                background dj_accent_box(DJ_PAPER_GLASS, DJ_INK, DJ_PINK_DEEP, border=3, accent_width=10)
                hover_background dj_accent_box(DJ_CYAN_PALE, DJ_CYAN_DEEP, DJ_CYAN_DEEP, border=3, accent_width=10)
                padding (42, 20, 32, 20)
                action i.action

                hbox:
                    spacing 16
                    text "►" font gui.name_text_font size 28 color DJ_PINK_DEEP yalign 0.5
                    text i.caption font gui.text_font size 31 color DJ_INK yalign 0.5

    use dj_floating_quick_menu

## O menu rápido nas telas sem caixa de fala por baixo: precisa de um fundo próprio para ser lido.
screen dj_floating_quick_menu():
    add Solid(DJ_PAPER_GLASS) pos DJ_CHAT_QUICK_MENU_POS xysize DJ_CHAT_QUICK_MENU_SIZE
    use quick_menu

## Menu Principal (Lobby Real + Coluna Editorial Clara + Mentoras na base) -----

screen main_menu():
    tag menu

    ## Fundo real da PixelNeko Studios + vinheta clara suave para destacar o elenco
    add "bg pixelneko_lobby"
    add Solid(DJ_LOBBY_VIGNETTE) xpos 540 ypos 0 xsize 1380 ysize 1080

    ## Vitrine à direita — Yara e Lia ancoradas na base sem sobrepor o card nem cortar borda
    fixed:
        xpos 540
        ypos 0
        xsize 1380
        ysize 1080

        add "yara smug" xpos 430 yalign 1.0 zoom 0.90
        add "lia excited" xpos 800 yalign 1.0 zoom 0.90

        ## Card editorial compacto no canto esquerdo sem cobrir o tronco da Yara
        frame:
            xpos 24
            yalign 0.96
            xsize 428
            background dj_accent_box(DJ_PAPER_GLASS, DJ_INK, DJ_PINK_DEEP, border=3, accent_width=8)
            padding (30, 20, 20, 20)

            vbox:
                spacing 8
                text _("VERSÃO DE DEMONSTRAÇÃO • CAPÍTULO 0") font gui.name_text_font size 16 color DJ_PINK_DEEP
                text _("Nunca Venda Seu SSR!") font gui.name_text_font size 32 color DJ_INK
                text _("Open House na PixelNeko Studios: enfrente o teste relâmpago de lógica da Yara, conheça a Lia e salve o inventário de Starlight Chronicles sem saber programar ainda.") size 19 color DJ_INK_MUTED
                text ("v" + config.version) font gui.name_text_font size 17 color DJ_CYAN_DEEP

    ## Coluna Editorial Clara à esquerda (cabe com folga em 1080px mesmo com subtítulo em 2 linhas)
    frame:
        xpos 0
        ypos 0
        xsize 540
        ysize 1080
        background Solid(DJ_PAPER)
        padding (48, 44)

        vbox:
            spacing 10

            frame:
                background Solid(DJ_INK)
                padding (14, 6)
                text _("PIXELNEKO STUDIOS") font gui.name_text_font size 19 color DJ_GOLD

            text _("DATA JOURNEY") font gui.name_text_font size 50 color DJ_INK
            text _("Guia Mangá de Engenharia de Dados") font gui.name_text_font size 23 color DJ_CYAN_DEEP

            add Solid(DJ_INK) ysize 3
            null height 8

            textbutton _("Novo Jogo") style "dj_btn_primary" xfill True action Start()
            textbutton _("Continuar") style "dj_btn_editorial" xfill True action Continue()
            textbutton _("Carregar") style "dj_btn_editorial" xfill True action ShowMenu("load")
            textbutton _("Desafios") style "dj_btn_editorial" xfill True action Show("dj_training_menu")
            ## Só em desenvolvimento: game/prototype.rpy não vai no pacote do jogador
            if config.developer and renpy.has_label("dj_prototypes"):
                textbutton "Protótipos" style "dj_btn_editorial" xfill True action Start("dj_prototypes")
            textbutton _("Preferências / Idioma") style "dj_btn_editorial" xfill True action ShowMenu("preferences")
            textbutton _("Sobre") style "dj_btn_editorial" xfill True action ShowMenu("about")
            textbutton _("Sair") style "dj_btn_editorial" xfill True action Quit(confirm=not main_menu)

            null height 10
            add Solid(DJ_PAPER_BORDER) ysize 2

            text _("Idioma / Language / 言語") font gui.name_text_font size 19 color DJ_INK_MUTED
            hbox:
                spacing 10
                textbutton "PT-BR" style "dj_btn_tab" action Language(None)
                textbutton "EN" style "dj_btn_tab" action Language("english")
                textbutton "JA" style "dj_btn_tab" action Language("japanese")

    ## Divisória vertical tinta entre coluna editorial e vitrine do lobby
    add Solid(DJ_INK) xpos 536 ypos 0 xsize 4 ysize 1080

## Estrutura base de Menus Internos (Modo Sistema Escuro com contraste claro) --

screen game_menu(title, scroll=None, yinitial=0.0):
    add Solid(DJ_DARK_BG)

    frame:
        xpos 0
        ypos 0
        xsize 420
        ysize 1080
        background Solid(DJ_INK)
        padding (44, 60)

        vbox:
            spacing 14
            text title font gui.name_text_font size 40 color DJ_GOLD
            add Solid(DJ_DARK_BORDER) ysize 2
            null height 14

            if not main_menu:
                textbutton _("Salvar") style "dj_btn_dark" xfill True action ShowMenu("save")
            textbutton _("Carregar") style "dj_btn_dark" xfill True action ShowMenu("load")
            textbutton _("Preferências") style "dj_btn_dark" xfill True action ShowMenu("preferences")
            if not main_menu:
                textbutton _("Histórico") style "dj_btn_dark" xfill True action ShowMenu("history")
            textbutton _("Sobre") style "dj_btn_dark" xfill True action ShowMenu("about")
            if not main_menu:
                textbutton _("Menu Principal") style "dj_btn_dark" xfill True action MainMenu()
            null height 20
            textbutton _("Voltar") style "dj_btn_dark" xfill True action Return()

    frame:
        xpos 460
        ypos 48
        xsize 1412
        ysize 984
        background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=2)
        padding (40, 36)

        if scroll == "viewport":
            viewport:
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                vbox:
                    xfill True
                    transclude
        else:
            transclude

## Salvar / Carregar -----------------------------------------------------------

screen save():
    tag menu
    use file_slots(_("Salvar Jogo"))

screen load():
    tag menu
    use file_slots(_("Carregar Jogo"))

screen file_slots(title):
    use game_menu(title):
        vbox:
            spacing 24
            xfill True

            hbox:
                spacing 12
                $ page = FileCurrentPage()
                $ page_before = previous_page(page)
                textbutton _("<") style "dj_btn_dark" alt _("Página anterior de saves") action (FilePage(page_before) if page_before else None)
                textbutton _("Auto") style "dj_btn_dark" action FilePage("auto")
                textbutton _("Episódios") style "dj_btn_dark" action FilePage(EPISODE_PAGE)
                for number in range(1, 6):
                    textbutton "[number]" style "dj_btn_dark" action FilePage(number)
                textbutton _(">") style "dj_btn_dark" alt _("Próxima página de saves") action FilePage(next_page(page))

            if page in AUTOMATIC_PAGES:
                vpgrid:
                    cols gui.file_slot_cols
                    spacing 20
                    ysize 800
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    for slot in range(1, RECENT_SLOTS + 1):
                        use file_slot(slot, can_save=False)
            else:
                grid gui.file_slot_cols gui.file_slot_rows:
                    spacing 20
                    xfill True
                    for slot in range(1, gui.file_slot_cols * gui.file_slot_rows + 1):
                        use file_slot(slot, can_save=True)

## Um save da lista. Nas páginas automáticas só se carrega ou apaga (`can_save=False`).
screen file_slot(slot, can_save):
    $ is_loading = renpy.get_screen("load") is not None
    fixed:
        xsize 426
        ysize 336

        button:
            xfill True
            yfill True
            background dj_bordered_box(DJ_DARK_ELEVATED, DJ_DARK_BORDER, border=2)
            hover_background dj_bordered_box(DJ_DARK_HOVER, DJ_CYAN, border=2)
            padding (12, 12)
            action (FileAction(slot) if can_save or is_loading else None)
            ## Tecla Delete sobre o slot também apaga (com a mesma confirmação)
            if FileLoadable(slot):
                key "save_delete" activate_sound DJ_SFX_CLICK action Confirm(_("Apagar este save? Esta ação não pode ser desfeita."), FileDelete(slot, confirm=False))

            vbox:
                spacing 8
                add FileScreenshot(slot) xalign 0.5
                text FileTime(slot, format=_("{#file_time}%d/%m/%Y %H:%M"), empty=_("Slot vazio")) size 19 color DJ_LIGHT_TEXT xsize 290
                text save_label(FileJson(slot), EPISODES, get_active_language()) size 17 color DJ_CYAN xsize 290 substitute False

        ## Apagar: só em slot ocupado; recuado 10px das bordas sem cobrir a data
        if FileLoadable(slot):
            textbutton _("Apagar"):
                style "dj_slot_delete_button"
                alt __("Apagar o save do espaço %d") % slot
                xalign 1.0
                yalign 1.0
                xoffset -10
                yoffset -10
                action Confirm(_("Apagar este save? Esta ação não pode ser desfeita."), FileDelete(slot, confirm=False))

## Preferências (Idioma + Áudio + Acessibilidade) -----------------------------

screen preferences():
    tag menu

    use game_menu(_("Preferências"), scroll="viewport"):
        vbox:
            spacing 28

            hbox:
                spacing 60

                vbox:
                    spacing 12
                    label _("Idioma / Language / 言語")
                    hbox:
                        spacing 12
                        textbutton _("Português (BR)") style "dj_btn_dark" action Language(None)
                        textbutton _("English") style "dj_btn_dark" action Language("english")
                        textbutton _("日本語") style "dj_btn_dark" action Language("japanese")

                vbox:
                    spacing 12
                    label _("Tela")
                    hbox:
                        spacing 12
                        textbutton _("Janela") style "dj_btn_dark" action Preference("display", "window")
                        textbutton _("Tela Cheia") style "dj_btn_dark" action Preference("display", "fullscreen")

            vbox:
                spacing 12
                label _("Acessibilidade & Interface")
                ## Estado escrito por extenso, não só por cor (GAP-B3)
                $ toast_state = _("Ligado") if persistent.show_affinity_toast else _("Desligado")
                $ motion_state = _("Ligado") if persistent.reduce_motion else _("Desligado")
                $ mute_state = _("Ligado") if preferences.get_mute("main") else _("Desligado")
                hbox:
                    spacing 16
                    textbutton _("Aviso de Afinidade (+N ♪): [toast_state!t]") style "dj_btn_dark" action ToggleField(persistent, "show_affinity_toast")
                    textbutton _("Reduzir Movimento: [motion_state!t]") style "dj_btn_dark" action ToggleField(persistent, "reduce_motion")

            vbox:
                spacing 14
                label _("Velocidade do Texto e Volumes")

                use dj_preference_bar(_("Texto"), Preference("text speed"))
                ## Música e Vozes só aparecem quando há arquivo: um controle que não muda nada parece quebrado.
                if dj_has_audio("bgm"):
                    use dj_preference_bar(_("Música"), Preference("music volume"))
                use dj_preference_bar(_("Efeitos"), Preference("sound volume")):
                    textbutton _("Testar som") style "dj_btn_dark" yalign 0.5 activate_sound None action Play("sound", DJ_SFX_PASS)
                if dj_has_audio("voice"):
                    use dj_preference_bar(_("Vozes (JA)"), Preference("voice volume"))

                textbutton _("Silenciar tudo: [mute_state!t]") style "dj_btn_dark" action Preference("mixer main mute", "toggle")

## Histórico -------------------------------------------------------------------

screen history():
    tag menu
    predict False

    use game_menu(_("Histórico"), scroll="viewport", yinitial=1.0):
        vbox:
            spacing 18
            for h in _history_list:
                vbox:
                    spacing 4
                    if h.who:
                        text h.who font gui.name_text_font size 28 color DJ_GOLD substitute False
                    if h.kind == DJ_HISTORY_CHOICE:
                        text "► " + h.what size 26 color DJ_CYAN substitute False
                    else:
                        text h.what size 26 color DJ_LIGHT_TEXT substitute False

            if not _history_list:
                text _("Nenhum diálogo registrado ainda.") size 26 color DJ_MUTED_ON_DARK

## Sobre -----------------------------------------------------------------------

screen about():
    tag menu

    use game_menu(_("Sobre"), scroll="viewport"):
        vbox:
            spacing 18
            text "[config.name!t]" font gui.name_text_font size 48 color DJ_GOLD
            text _("Versão [config.version!t]") size 24 color DJ_CYAN
            if gui.about:
                text "[gui.about!t]" size 28 color DJ_LIGHT_TEXT
            text _("Feito com Ren'Py [renpy.version_only].") size 22 color DJ_MUTED_ON_DARK

## Confirmação & Notificação ---------------------------------------------------

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200

    add Solid(DJ_SCRIM_SOFT)

    frame:
        xalign 0.5
        yalign 0.5
        xsize 820
        background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
        padding (48, 40)

        vbox:
            spacing 32
            text _(message) font gui.name_text_font size 32 color DJ_INK xalign 0.5 text_align 0.5
            hbox:
                xalign 0.5
                spacing 24
                textbutton _("Sim") style "dj_btn_primary" action yes_action
                textbutton _("Não") style "dj_btn_editorial" action no_action

    key "game_menu" activate_sound DJ_SFX_CLICK action no_action

    ## Roda do mouse/PageUp não pode voltar a história por baixo desta tela (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()

screen notify(message):
    zorder 150

    frame:
        xalign 0.5
        ypos 36
        background dj_bordered_box(DJ_INK, DJ_GOLD, border=2)
        padding (28, 14)
        text "[message!tq]" size 26 color DJ_GOLD

    timer 2.5 action Hide("notify")

screen input(prompt):
    window:
        xalign 0.5
        yalign 0.5
        xsize 920
        background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
        padding (44, 36)

        vbox:
            spacing 20
            text prompt font gui.name_text_font size 32 color DJ_INK
            input id "input" font gui.text_font size 34 color DJ_INK

screen skip_indicator():
    zorder 100
    frame:
        xpos 24
        ypos 84
        background dj_bordered_box(DJ_INK, DJ_GOLD, border=2)
        padding (18, 10)
        text _("Pulando ►►") size 24 color DJ_GOLD
