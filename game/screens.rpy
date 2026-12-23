## Telas padrão do Ren'Py 8.x estilizadas na paleta Mangá Moderno Colorido
## Mantém compatibilidade total com Save/Load, Rollback, Idiomas (PT-BR/EN/JA)
## e Preferências de Acessibilidade (redução de movimento e toast de afinidade).

init offset = -1

## Estilos base ----------------------------------------------------------------

style default:
    font gui.text_font
    size gui.text_size
    color gui.text_color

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

style vscrollbar:
    xsize 12
    base_bar Solid(DJ_INK)
    thumb Solid(DJ_CYAN)
    unscrollable "hide"

style dj_card_frame:
    background Frame(Solid(DJ_PAPER), 0, 0)
    padding (32, 24)

style dj_dark_frame:
    background Frame(Solid(DJ_DARK_SURFACE), 0, 0)
    padding (28, 22)

style dj_action_button:
    background Solid(DJ_DARK_SURFACE)
    hover_background Solid(DJ_HOVER_BG)
    selected_background Solid(DJ_SELECTED_BG)
    padding (24, 14)

## Menu rápido: alvo de clique >= 44 px (GAP-B3)
style dj_quick_button:
    padding (12, 10)
    hover_background Solid(DJ_CYAN_PALE)

style dj_quick_button_text:
    font gui.interface_text_font
    size 22
    idle_color DJ_INK_MUTED
    hover_color DJ_PINK
    selected_color DJ_PINK

## Botão "Apagar" no canto do slot de save
style dj_slot_delete_button:
    background Solid(DJ_DARK_SURFACE)
    hover_background Solid(DJ_PINK)
    padding (14, 10)

style dj_slot_delete_button_text:
    font gui.name_text_font
    size 20
    idle_color DJ_PINK
    hover_color DJ_INK

style dj_action_button_text:
    font gui.name_text_font
    size 28
    idle_color DJ_LIGHT_TEXT
    hover_color DJ_CYAN
    selected_color DJ_GOLD

## Tela de Diálogo (Say) -------------------------------------------------------

screen say(who, what):
    style_prefix "say"

    window:
        id "window"
        xalign 0.5
        yalign 1.0
        xfill True
        ysize gui.textbox_height
        background Solid(DJ_PAPER_GLASS)
        padding (0, 0)

        ## Barra superior de tinta mangá
        add Solid(DJ_INK) xsize 1920 ysize 6 ypos 0

        if who is not None:
            frame:
                id "namebox"
                xpos gui.name_xpos
                ypos -32
                background Solid(DJ_INK)
                padding (24, 10)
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

## Menu Rápido Inferior --------------------------------------------------------

screen quick_menu():
    zorder 100

    if quick_menu:
        hbox:
            xalign 0.96
            yalign 0.99
            spacing 8

            textbutton _("Voltar") action Rollback() style "dj_quick_button"
            textbutton _("Histórico") action ShowMenu("history") style "dj_quick_button"
            textbutton _("Auto") action Preference("auto-forward", "toggle") style "dj_quick_button"
            textbutton _("Pular") action Skip() style "dj_quick_button"
            textbutton _("Salvar") action ShowMenu("save") style "dj_quick_button"
            textbutton _("Carregar") action ShowMenu("load") style "dj_quick_button"
            textbutton _("Config") action ShowMenu("preferences") style "dj_quick_button"

## Tela de Escolhas (Choice) ---------------------------------------------------

screen choice(items):
    vbox:
        xalign 0.5
        yalign 0.45
        spacing gui.choice_spacing

        for i in items:
            button:
                xsize gui.choice_button_width
                background Solid(DJ_PAPER_GLASS)
                hover_background Solid(DJ_CYAN_PALE)
                padding (36, 20)
                action i.action

                hbox:
                    spacing 16
                    text "▶" font gui.name_text_font size 30 color DJ_PINK yalign 0.5
                    text i.caption font gui.text_font size 32 color DJ_INK yalign 0.5

## Menu Principal --------------------------------------------------------------

screen main_menu():
    tag menu

    add Solid(DJ_DARK_BG)

    ## Faixa decorativa mangá à esquerda
    frame:
        xpos 0
        ypos 0
        xsize 540
        ysize 1080
        background Solid(DJ_INK)
        padding (56, 72)

        vbox:
            spacing 16

            text _("PIXELNEKO STUDIOS") font gui.name_text_font size 24 color DJ_PINK
            text _("DATA JOURNEY") font gui.name_text_font size 64 color DJ_PAPER
            text _("Guia Mangá de Engenharia de Dados") font gui.text_font size 26 color DJ_CYAN

            null height 36

            textbutton _("Continuar") style "dj_action_button" xfill True action Continue()
            textbutton _("Novo Jogo") style "dj_action_button" xfill True action Start()
            textbutton _("Carregar") style "dj_action_button" xfill True action ShowMenu("load")
            textbutton _("Preferências / Idioma") style "dj_action_button" xfill True action ShowMenu("preferences")
            textbutton _("Sobre") style "dj_action_button" xfill True action ShowMenu("about")
            textbutton _("Sair") style "dj_action_button" xfill True action Quit(confirm=not main_menu)

            null height 28

            text _("Idioma / Language / 言語") size 22 color DJ_MUTED_ON_DARK
            hbox:
                spacing 10
                textbutton "PT-BR" style "dj_action_button" action Language(None)
                textbutton "EN" style "dj_action_button" action Language("english")
                textbutton "JA" style "dj_action_button" action Language("japanese")

    ## Vitrine à direita — Key Art de Yara e Lia + Card Editorial (GAP-D5)
    fixed:
        xpos 540
        ypos 0
        xsize 1380
        ysize 1080

        add Solid(DJ_DARK_SURFACE) xpos 0 ypos 0 xsize 1380 ysize 1080
        add Solid(DJ_CYAN) xpos 0 ypos 0 xsize 1380 ysize 6

        ## Sprites reais de Yara e Lia (ou placeholders se ausentes)
        add "yara smug" xpos 320 ypos 110 zoom 0.95
        add "lia excited" xpos 710 ypos 140 zoom 0.95

        ## Card editorial compacto sem cobrir os rostos das mentoras
        frame:
            xpos 48
            ypos 640
            xsize 680
            background Solid(DJ_PAPER)
            padding (42, 34)

            vbox:
                spacing 16
                text _("EDIÇÃO VERTICAL SLICE • CAPÍTULO 0") font gui.name_text_font size 22 color DJ_PINK
                text _("Nunca Venda Seu SSR!") font gui.name_text_font size 46 color DJ_INK
                text _("Open House na PixelNeko Studios: enfrente o teste relâmpago de lógica da Yara, conheça a Lia e salve o inventário de Starlight Chronicles sem saber programar ainda.") size 24 color DJ_INK_MUTED
                text ("v" + config.version) size 20 color DJ_INK_MUTED

## Estrutura base de Menus Internos -------------------------------------------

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
            null height 20

            if not main_menu:
                textbutton _("Salvar") style "dj_action_button" xfill True action ShowMenu("save")
            textbutton _("Carregar") style "dj_action_button" xfill True action ShowMenu("load")
            textbutton _("Preferências") style "dj_action_button" xfill True action ShowMenu("preferences")
            if not main_menu:
                textbutton _("Histórico") style "dj_action_button" xfill True action ShowMenu("history")
            textbutton _("Sobre") style "dj_action_button" xfill True action ShowMenu("about")
            if not main_menu:
                textbutton _("Menu Principal") style "dj_action_button" xfill True action MainMenu()
            null height 24
            textbutton _("Voltar") style "dj_action_button" xfill True action Return()

    frame:
        xpos 460
        ypos 48
        xsize 1412
        ysize 984
        background Solid(DJ_DARK_SURFACE)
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
                spacing 14
                textbutton _("<") style "dj_action_button" action FilePagePrevious()
                textbutton _("Auto") style "dj_action_button" action FilePage("auto")
                textbutton _("Rápido") style "dj_action_button" action FilePage("quick")
                for page in range(1, 6):
                    textbutton "[page]" style "dj_action_button" action FilePage(page)
                textbutton _(">") style "dj_action_button" action FilePageNext()

            grid gui.file_slot_cols gui.file_slot_rows:
                spacing 20
                xfill True

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1
                    fixed:
                        xsize 410
                        ysize 310

                        button:
                            xfill True
                            yfill True
                            background Solid(DJ_INK)
                            hover_background Solid(DJ_PANEL_HOVER_BG)
                            padding (14, 14)
                            action FileAction(slot)
                            ## Tecla Delete sobre o slot também apaga (com a mesma confirmação)
                            key "save_delete" action Confirm(_("Apagar este save? Esta ação não pode ser desfeita."), FileDelete(slot, confirm=False))

                            vbox:
                                spacing 8
                                add FileScreenshot(slot) xalign 0.5
                                text FileTime(slot, format=_("{#file_time}%d/%m/%Y %H:%M"), empty=_("Slot vazio")) size 20 color DJ_LIGHT_TEXT xalign 0.5
                                text FileSaveName(slot) size 18 color DJ_CYAN xalign 0.5

                        ## Apagar: só em slot ocupado; botão irmão (não aninhado) para não disparar o Load/Save
                        if FileLoadable(slot):
                            textbutton _("Apagar"):
                                style "dj_slot_delete_button"
                                xalign 1.0
                                yalign 1.0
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
                        textbutton _("Português (BR)") style "dj_action_button" action Language(None)
                        textbutton _("English") style "dj_action_button" action Language("english")
                        textbutton _("日本語") style "dj_action_button" action Language("japanese")

                vbox:
                    spacing 12
                    label _("Tela")
                    hbox:
                        spacing 12
                        textbutton _("Janela") style "dj_action_button" action Preference("display", "window")
                        textbutton _("Tela Cheia") style "dj_action_button" action Preference("display", "fullscreen")

            vbox:
                spacing 12
                label _("Acessibilidade & Interface")
                ## Estado escrito por extenso, não só por cor (GAP-B3)
                $ toast_state = _("Ligado") if persistent.show_affinity_toast else _("Desligado")
                $ motion_state = _("Ligado") if persistent.reduce_motion else _("Desligado")
                hbox:
                    spacing 16
                    textbutton _("Toast de Afinidade (+N ♪): [toast_state]") style "dj_action_button" action ToggleField(persistent, "show_affinity_toast")
                    textbutton _("Reduzir Movimento: [motion_state]") style "dj_action_button" action ToggleField(persistent, "reduce_motion")

            vbox:
                spacing 14
                label _("Velocidade do Texto e Volumes")

                hbox:
                    spacing 24
                    text _("Texto") xsize 180 color DJ_LIGHT_TEXT
                    bar value Preference("text speed") xsize 520

                hbox:
                    spacing 24
                    text _("Música") xsize 180 color DJ_LIGHT_TEXT
                    bar value Preference("music volume") xsize 520

                hbox:
                    spacing 24
                    text _("Efeitos") xsize 180 color DJ_LIGHT_TEXT
                    bar value Preference("sound volume") xsize 520

                hbox:
                    spacing 24
                    text _("Vozes (JA)") xsize 180 color DJ_LIGHT_TEXT
                    bar value Preference("voice volume") xsize 520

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
        background Solid(DJ_PAPER)
        padding (48, 40)

        vbox:
            spacing 32
            text _(message) font gui.name_text_font size 32 color DJ_INK xalign 0.5 text_align 0.5
            hbox:
                xalign 0.5
                spacing 24
                textbutton _("Sim") style "dj_action_button" action yes_action
                textbutton _("Não") style "dj_action_button" action no_action

screen notify(message):
    zorder 150

    frame:
        xalign 0.5
        ypos 36
        background Solid(DJ_INK)
        padding (28, 14)
        text "[message!tq]" size 26 color DJ_GOLD

    timer 2.5 action Hide("notify")

screen input(prompt):
    window:
        xalign 0.5
        yalign 0.5
        xsize 920
        background Solid(DJ_PAPER)
        padding (44, 36)

        vbox:
            spacing 20
            text prompt font gui.name_text_font size 32 color DJ_INK
            input id "input" font gui.text_font size 34 color DJ_INK

screen skip_indicator():
    zorder 100
    frame:
        xpos 24
        ypos 24
        background Solid(DJ_INK)
        padding (18, 10)
        text _("Pulando ▶▶") size 24 color DJ_GOLD
