## Leitor de Painéis Estilo Guia Mangá (conectado ao MangaDeckSession)
## Página de quadrinho colorido sem barras pretas laterais (enquadramento 16:9 exato com borda tinta).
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
    $ mentor_accent = DJ_PINK_DEEP if slide["mentor_id"] == "yara" else DJ_GOLD_DEEP
    $ portrait_tag = "{} {}".format(slide["mentor_id"], slide["mentor_expression"])

    add Solid(DJ_SCRIM_STRONG)

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1520
        ysize 1000
        background dj_bordered_box(DJ_PAPER, DJ_INK, border=4)
        padding (34, 24)

        vbox:
            spacing 12
            xfill True
            yfill True

            ## Cabeçalho editorial de página de mangá
            side "l r":
                xfill True
                yalign 0.5

                hbox:
                    spacing 14
                    yalign 0.5
                    frame:
                        background Solid(DJ_INK)
                        padding (16, 7)
                        text _("GUIA MANGÁ") font gui.name_text_font size 20 color DJ_GOLD
                    text slide["heading"] font gui.name_text_font size 30 color DJ_INK yalign 0.5 substitute False

                hbox:
                    yalign 0.5
                    spacing 14
                    frame:
                        background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=1)
                        padding (14, 6)
                        text _("Página [deck.page_number] / [deck.total_pages]") font gui.name_text_font size 21 color DJ_PINK_DEEP
                    if is_overlay:
                        textbutton _("Fechar ✕"):
                            style "dj_btn_editorial"
                            padding (16, 8)
                            text_size 20
                            alt _("Fechar Guia Mangá")
                            action Hide("manga_panel")

            add Solid(DJ_INK) ysize 4

            ## Moldura 16:9 justa ao painel ilustrado (1280x720 * 0.80 = 1024x576; zero barras pretas!)
            frame:
                xalign 0.5
                xsize 1040
                ysize 592
                background dj_bordered_box(DJ_PAPER, DJ_INK, border=4)
                padding (8, 8)
                add slide["image_tag"] xalign 0.5 yalign 0.5 zoom 0.80

            ## Balão / Faixa de comentário da mentora em estilo mangá + navegação
            frame:
                xfill True
                ysize 236
                background dj_accent_box(DJ_CARD, DJ_INK, mentor_accent, border=3, accent_width=8)
                padding (28, 16, 20, 16)

                hbox:
                    xfill True
                    yfill True
                    spacing 20

                    frame:
                        xsize 124
                        ysize 196
                        yalign 0.5
                        background dj_bordered_box(DJ_PAPER_SHADE, DJ_INK, border=2)
                        padding (6, 6)
                        add portrait_tag at dj_mini_portrait xalign 0.5 yalign 0.5

                    ## `side "c b"` reserva o rodapé dos botões primeiro e entrega o resto ao viewport
                    side "c b":
                        xfill True
                        yfill True
                        spacing 8

                        viewport:
                            xfill True
                            yfill True
                            scrollbars "vertical"
                            mousewheel True
                            vbox:
                                xfill True
                                spacing 6
                                text mentor_display font gui.name_text_font size 25 color mentor_accent substitute False
                                text slide["caption"] size 24 color DJ_INK substitute False

                        side "l r":
                            xfill True

                            textbutton _("◄ Anterior"):
                                style "dj_btn_editorial"
                                padding (20, 10)
                                text_size 22
                                sensitive (not deck.is_first)
                                action DJInvoke(deck.prev_page)

                            if not deck.is_last:
                                textbutton _("Próximo ►"):
                                    style "dj_btn_primary"
                                    padding (22, 10)
                                    text_size 22
                                    action DJInvoke(deck.next_page)
                            elif is_overlay:
                                textbutton _("Fechar Painel ✓"):
                                    style "dj_btn_primary"
                                    padding (22, 10)
                                    text_size 22
                                    action Hide("manga_panel")
                            else:
                                textbutton _("Concluir Leitura ✓"):
                                    style "dj_btn_primary"
                                    padding (22, 10)
                                    text_size 22
                                    action Return(True)

    if is_overlay:
        key "K_ESCAPE" action Hide("manga_panel")

    ## Roda do mouse/PageUp não pode recriar a sessão e apagar o progresso (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
