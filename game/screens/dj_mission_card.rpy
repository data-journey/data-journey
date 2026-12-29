## Cartão de Missão (DM do NekoSlack): tudo o que o jogador precisa antes do 1º Testar.
## Abre sozinho na 1ª entrada do desafio (`should_open_mission`) e reabre pelo botão "Missão" do topo.
## Só leitura: abrir ou fechar não mexe em tentativas, dicas nem Maestria.
## Dados e resposta certa vêm do motor (`session.mission_briefing`), nunca digitados na tela.
## Spec: openspec/changes/add-challenge-mission-briefing/ · visual: openspec/changes/add-notebook-os-frame/

init python:
    from engines.core.mentors import EXPR_EXPLAINING
    from engines.data.datasets import KEY_ITEM_NAME, KEY_RARITY, KEY_SELL_GOLD

define DJ_ZORDER_MISSION_CARD = 118
define DJ_MISSION_CARD_SIZE = (1180, 1040)
define DJ_MISSION_TABLE_NAME_WIDTH = 380
define DJ_MISSION_TABLE_COLUMN_WIDTH = 170
define DJ_MISSION_PORTRAIT_SIZE = (96, 120)
define DJ_MISSION_MESSAGE_WIDTH = 960
define DJ_MISSION_RANK_RULE_WIDTH = 700

screen dj_mission_card(session, active_lang):
    modal True
    zorder DJ_ZORDER_MISSION_CARD

    $ mission = session.mission_briefing(active_lang)
    $ mentor_name = get_mentor_display_name(mission.mentor_id)
    $ close_action = [DJInvoke(mark_mission_seen, mission.challenge_id), Hide("dj_mission_card")]

    key "game_menu" activate_sound DJ_SFX_CLICK action close_action

    add Solid(DJ_SCRIM_SOFT)

    frame:
        xalign 0.5
        yalign 0.5
        xysize DJ_MISSION_CARD_SIZE
        background dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, border=2)
        padding (0, 0)

        side "t c b":
            ## Barra do app: NekoSlack • DM com a mentora
            frame:
                xfill True
                background Solid(DJ_INK)
                padding (24, 12)
                hbox:
                    spacing 12
                    text _("NekoSlack") font gui.name_text_font size 20 color DJ_CYAN
                    text "•" size 20 color DJ_MUTED_ON_DARK
                    text _("DM com [mentor_name]") font gui.name_text_font size 20 color DJ_SOFT_ON_DARK

            viewport:
                xfill True
                yfill True
                scrollbars "vertical"
                vscrollbar_base_bar Solid(DJ_DARK_SURFACE)
                vscrollbar_thumb Solid(DJ_DARK_BORDER)
                mousewheel True
                draggable True
                arrowkeys True

                frame:
                    xfill True
                    background None
                    padding (28, 20)
                    vbox:
                        xfill True
                        spacing 18

                        ## Mensagem da mentora (Missão)
                        hbox:
                            spacing 18
                            frame:
                                xysize DJ_MISSION_PORTRAIT_SIZE
                                background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=2)
                                padding (4, 4)
                                add "{} {}".format(mission.mentor_id, EXPR_EXPLAINING) at dj_bust_portrait align (0.5, 0.5)
                            vbox:
                                spacing 6
                                text mentor_name font gui.name_text_font size 24 color resolve_mentor_name_color(mission.mentor_id) substitute False
                                text mission.title font gui.name_text_font size 20 color DJ_MUTED_ON_DARK substitute False
                                text dj_message_markup(mission.situation) size 22 color DJ_LIGHT_TEXT xmaximum DJ_MISSION_MESSAGE_WIDTH

                        ## Anexo: a mochila antes do 1º teste (só nos desafios que usam a tabela)
                        if mission.rows:
                            frame:
                                xfill True
                                background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=1)
                                padding (18, 12)
                                vbox:
                                    spacing 6
                                    text _("Anexo: mochila.csv") font gui.name_text_font size 19 color DJ_CYAN
                                    hbox:
                                        frame:
                                            style "dj_cell"
                                            xsize DJ_MISSION_TABLE_NAME_WIDTH
                                            text KEY_ITEM_NAME font DJ_MONO_FONT size 19 color DJ_MUTED_ON_DARK
                                        frame:
                                            style "dj_cell"
                                            xsize DJ_MISSION_TABLE_COLUMN_WIDTH
                                            text KEY_RARITY font DJ_MONO_FONT size 19 color DJ_MUTED_ON_DARK
                                        frame:
                                            style "dj_cell"
                                            xsize DJ_MISSION_TABLE_COLUMN_WIDTH
                                            text KEY_SELL_GOLD font DJ_MONO_FONT size 19 color DJ_MUTED_ON_DARK
                                        if mission.has_expected_column:
                                            frame:
                                                style "dj_cell"
                                                xsize DJ_MISSION_TABLE_COLUMN_WIDTH
                                                text mission.expected_header font gui.name_text_font size 19 color DJ_MUTED_ON_DARK substitute False
                                    for row in mission.rows:
                                        hbox:
                                            frame:
                                                style "dj_cell"
                                                xsize DJ_MISSION_TABLE_NAME_WIDTH
                                                text row.item_name font DJ_MONO_FONT size 20 color DJ_LIGHT_TEXT substitute False
                                            frame:
                                                style "dj_cell"
                                                xsize DJ_MISSION_TABLE_COLUMN_WIDTH
                                                text row.rarity font DJ_MONO_FONT size 20 color DJ_SOFT_ON_DARK substitute False
                                            frame:
                                                style "dj_cell"
                                                xsize DJ_MISSION_TABLE_COLUMN_WIDTH
                                                text str(row.sell_gold) font DJ_MONO_FONT size 20 color DJ_SOFT_ON_DARK substitute False
                                            if mission.has_expected_column:
                                                frame:
                                                    style "dj_cell"
                                                    xsize DJ_MISSION_TABLE_COLUMN_WIDTH
                                                    text row.expected font gui.name_text_font size 20 color DJ_CYAN substitute False

                        ## Conceito novo + mini-exemplo
                        vbox:
                            spacing 8
                            text _("Conceito") font gui.name_text_font size 21 color DJ_GOLD
                            hbox:
                                spacing 22
                                frame:
                                    background Solid(DJ_DARK_SURFACE)
                                    padding (16, 10)
                                    text escape_renpy_text(mission.example) font DJ_MONO_FONT size 19 color DJ_LIGHT_TEXT
                                text dj_message_markup(mission.concept) size 21 color DJ_SOFT_ON_DARK
                            if mission.note_id is not None and mission.note_id in get_visible_notes():
                                textbutton _("Ver no Caderno"):
                                    style "dj_btn_dark"
                                    padding (14, 8)
                                    text_size 19
                                    action Show("notebook_glossary", initial_tab=DJ_TAB_CONCEPTS, in_challenge=True, initial_note_id=mission.note_id)

                        ## Controles da tela
                        vbox:
                            spacing 6
                            text _("Controles") font gui.name_text_font size 21 color DJ_GOLD
                            text mission.controls size 20 color DJ_SOFT_ON_DARK substitute False

                        ## Resultado esperado (calculado pelo motor)
                        vbox:
                            spacing 6
                            text _("Resultado esperado") font gui.name_text_font size 21 color DJ_GOLD
                            for expected_line in mission.expected_lines:
                                text dj_message_markup(expected_line) size 21 color DJ_LIGHT_TEXT

            frame:
                xfill True
                background Solid(DJ_INK)
                padding (24, 14)
                side "l r":
                    xfill True
                    text mission.rank_rule size 19 color DJ_SOFT_ON_DARK yalign 0.5 xmaximum DJ_MISSION_RANK_RULE_WIDTH substitute False
                    textbutton _("Entendi, abrir o código ►"):
                        style "dj_btn_mission"
                        action close_action

    ## Tab aqui ligaria o avanço rápido da história.
    key "toggle_skip" action NullAction()
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
