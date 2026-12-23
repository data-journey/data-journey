## Leitor de Painéis Estilo Guia Mangá (conectado ao MangaDeckSession)
## Regra anti-vazamento: `is_overlay=True` fecha EXCLUSIVAMENTE com Hide("manga_panel").
## Usa zorder fixo 130 (acima de laptop 115 e Caderno 120; abaixo de toast 140 e confirm 200).
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

define DJ_ZORDER_MANGA_PANEL = 130

screen manga_panel(note_id="algo_if_else", is_overlay=False):
    modal True
    zorder DJ_ZORDER_MANGA_PANEL

    default deck = MangaDeckSession(DEFAULT_GLOSSARY.get(note_id))

    $ active_lang = get_active_language()
    $ slide = deck.current_slide_view(active_lang)
    $ mentor_display = MENTOR_DISPLAY_NAMES.get(slide["mentor_id"], slide["mentor_id"].title())
    $ portrait_tag = "{} {}".format(slide["mentor_id"], slide["mentor_expression"])

    add Solid(DJ_SCRIM_STRONG)

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1520
        ysize 980
        background Solid(DJ_PAPER)
        padding (36, 28)

        vbox:
            spacing 14
            xfill True
            yfill True

            ## Cabeçalho editorial
            side "l r":
                xfill True
                yalign 0.5

                hbox:
                    spacing 14
                    yalign 0.5
                    frame:
                        background Solid(DJ_INK)
                        padding (16, 8)
                        text _("GUIA MANGÁ") font gui.name_text_font size 22 color DJ_GOLD
                    text slide["heading"] font gui.name_text_font size 32 color DJ_INK yalign 0.5 substitute False

                hbox:
                    yalign 0.5
                    spacing 16
                    text _("Página [deck.page_number] / [deck.total_pages]") font gui.name_text_font size 24 color DJ_PINK yalign 0.5
                    if is_overlay:
                        textbutton _("Fechar ✕"):
                            style "dj_action_button"
                            text_size 22
                            action Hide("manga_panel")

            add Solid(DJ_INK) ysize 3

            ## Painel ilustrado central (1280x720 escalado proporcionalmente para caber limpo)
            frame:
                xalign 0.5
                xsize 1280
                ysize 560
                background Solid(DJ_INK)
                padding (8, 8)
                add slide["image_tag"] xalign 0.5 yalign 0.5 zoom 0.75

            ## Rodapé com mini-retrato da mentora + legenda + navegação
            ## Altura para 2 linhas de legenda no idioma mais longo + navegação (GAP-B2).
            frame:
                xfill True
                ysize 260
                background Solid(DJ_DARK_BG)
                padding (24, 18)

                hbox:
                    xfill True
                    yfill True
                    spacing 22

                    frame:
                        xsize 130
                        ysize 224
                        background Solid(DJ_DARK_SURFACE)
                        padding (8, 6)
                        add portrait_tag at dj_mini_portrait xalign 0.5 yalign 0.5

                    fixed:
                        xfill True
                        yfill True

                        vbox:
                            xfill True
                            spacing 10
                            text mentor_display font gui.name_text_font size 26 color DJ_GOLD substitute False
                            text slide["caption"] size 25 color DJ_LIGHT_TEXT substitute False

                        side "l r":
                            xfill True
                            yalign 1.0

                            textbutton _("◄ Anterior"):
                                style "dj_action_button"
                                text_size 24
                                sensitive (not deck.is_first)
                                action DJInvoke(deck.prev_page)

                            if not deck.is_last:
                                textbutton _("Próximo ►"):
                                    style "dj_action_button"
                                    text_size 24
                                    action DJInvoke(deck.next_page)
                            elif is_overlay:
                                textbutton _("Fechar Painel ✓"):
                                    style "dj_action_button"
                                    text_size 24
                                    action Hide("manga_panel")
                            else:
                                textbutton _("Concluir Leitura ✓"):
                                    style "dj_action_button"
                                    text_size 24
                                    action Return(True)

    if is_overlay:
        key "K_ESCAPE" action Hide("manga_panel")

    ## Roda do mouse/PageUp não pode recriar a sessão e apagar o progresso (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
