## Tela de Finalização do Capítulo 0 / Demo ("Fim da Demo — Continua no Cap. 1")
## Página editorial cheia em estilo encerramento de volume de mangá (modal, zorder 105).
## Lê Maestria e Vínculos AO VIVO para refletir imediatamente upgrades obtidos via Replay.
## Pilha zorder: chapter_end_card (105) < laptop_challenge replay (115) < Caderno (120) < Guia Mangá (130) < Toast (140).
## Spec: openspec/specs/ui-ux-wireframes/spec.md

define DJ_ZORDER_CHAPTER_END_CARD = 105

init python:
    from engines.progression.services.bond import DEFAULT_BOND, MAX_BOND_RANK
    from engines.progression.services.mastery import DEFAULT_MASTERY, RANK_A, RANK_B, RANK_S

    def format_end_card_mastery_tip(live_rank, remaining_affinity):
        """Retorna feedback contextual de Maestria e gancho honesto de replay para Rank S."""
        if live_rank == RANK_S:
            return _("Resolvido sem dicas! Selo SSR garantido no Caderno.")
        if live_rank == RANK_A:
            return _("Ótima lógica! Rejogue sem usar dicas para conquistar o Rank S (★ SELO SSR).")
        if remaining_affinity > 0:
            return _("Primeiro bug superado! Rejogue sem a cola final para subir de Rank e ganhar +%(pts)d de afinidade restante.") % {"pts": remaining_affinity}
        return _("Primeiro bug superado! Rejogue sem a cola final para conquistar o Rank S.")

screen chapter_end_card(chapter_title, challenge_id="ch00_backpack_filter", next_chapter_title=None):
    modal True
    zorder DJ_ZORDER_CHAPTER_END_CARD

    $ role_display = get_player_role_display()
    $ live_record = challenge_mastery.get(challenge_id, {})
    $ live_rank = live_record.get("rank", RANK_B)
    $ live_awarded = int(live_record.get("affinity_awarded", 0))
    $ max_cap = DEFAULT_MASTERY.max_challenge_affinity()
    $ remaining_affinity = max(0, max_cap - live_awarded)
    $ mastery_tip = format_end_card_mastery_tip(live_rank, remaining_affinity)
    $ rank_color = get_rank_badge_color(live_rank)
    $ unlocked_count = len(unlocked_notes)
    $ next_title_display = next_chapter_title or _("Capítulo 1: Café, Gambiarras e Seu Primeiro Script Python!")

    ## Fundo real da PixelNeko Studios com lavagem editorial clara
    add "bg pixelneko_lobby"
    add Solid(DJ_LOBBY_END_WASH)

    ## Elenco comemorando à direita, ancorado na base dentro dos 1920px (sem cortar o punho da Lia)
    add "yara happy" xpos 1030 yalign 1.0 zoom 0.88
    add "lia excited" xpos 1346 yalign 1.0 zoom 0.88

    ## Página Editorial Principal à esquerda
    frame at dj_toast_fade:
        xpos 44
        yalign 0.5
        xsize 1000
        ysize 920
        background dj_accent_box(DJ_PAPER, DJ_INK, DJ_PINK_DEEP, border=3, accent_width=10)
        padding (44, 24, 34, 24)

        vbox:
            spacing 12
            xfill True
            yfill True

            ## Cabeçalho — Selo Honesto de Fim da Demo
            side "l r":
                xfill True
                yalign 0.5

                frame:
                    background Solid(DJ_INK)
                    padding (16, 7)
                    text _("FIM DA DEMO • CAPÍTULO 0 CONCLUÍDO") font gui.name_text_font size 19 color DJ_GOLD

                text ("v" + config.version) font gui.name_text_font size 18 color DJ_INK_MUTED yalign 0.5

            vbox:
                spacing 4
                text "[chapter_title!t]" font gui.name_text_font size 36 color DJ_INK
                hbox:
                    spacing 12
                    text player_name font gui.name_text_font size 22 color DJ_INK substitute False
                    text "•" font gui.name_text_font size 22 color DJ_INK_MUTED
                    text _("Cargo: [role_display]") font gui.name_text_font size 22 color DJ_CYAN_DEEP

            add Solid(DJ_INK) ysize 3

            ## Miolo em 2 colunas: Maestria Técnica (esq.) + Vínculos (dir.)
            hbox:
                xfill True
                spacing 14

                ## Coluna Esquerda — Maestria & Caderno (ao vivo)
                frame:
                    xsize 450
                    ysize 314
                    background dj_bordered_box(DJ_CARD, DJ_PAPER_BORDER, border=2)
                    padding (20, 16)

                    vbox:
                        spacing 10
                        xfill True

                        text _("MAESTRIA TÉCNICA") font gui.name_text_font size 18 color DJ_PINK_DEEP

                        hbox:
                            spacing 10
                            yalign 0.5
                            frame:
                                background Solid(DJ_INK)
                                padding (16, 7)
                                text _("RANK [live_rank]") font gui.name_text_font size 24 color rank_color

                            if live_rank == RANK_S:
                                frame:
                                    background dj_bordered_box(DJ_GOLD_PALE, DJ_GOLD_DEEP, border=2)
                                    padding (12, 7)
                                    text _("★ SELO SSR") font gui.name_text_font size 20 color DJ_GOLD_DEEP

                        text mastery_tip size 19 color DJ_INK substitute False

                        add Solid(DJ_PAPER_BORDER) ysize 2

                        text _("Caderno: [unlocked_count] conceito(s) registrado(s)") font gui.name_text_font size 18 color DJ_CYAN_DEEP

                ## Coluna Direita — Vínculos & Gancho dos Bond Events (ao vivo com scroll para futuros arcos)
                frame:
                    xfill True
                    ysize 314
                    background dj_bordered_box(DJ_CARD, DJ_PAPER_BORDER, border=2)
                    padding (20, 16)

                    vbox:
                        spacing 10
                        xfill True
                        yfill True

                        text _("VÍNCULOS • PIXELNEKO") font gui.name_text_font size 18 color DJ_PINK_DEEP

                        viewport:
                            xfill True
                            yfill True
                            scrollbars "vertical"
                            mousewheel True

                            vbox:
                                spacing 10
                                xfill True

                                for mentor_id in known_mentors:
                                    $ m_name = MENTOR_DISPLAY_NAMES.get(mentor_id, mentor_id.title())
                                    $ m_points = affinity_points.get(mentor_id, 0)
                                    $ m_rank = get_mentor_rank(mentor_id)
                                    $ m_remaining = DEFAULT_BOND.points_to_next_rank(m_points)
                                    $ m_bar_value, m_bar_range = DEFAULT_BOND.rank_progress(m_points)

                                    frame:
                                        xfill True
                                        background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=1)
                                        padding (14, 9)

                                        vbox:
                                            spacing 5
                                            xfill True

                                            side "l r":
                                                xfill True
                                                text m_name font gui.name_text_font size 21 color DJ_INK substitute False
                                                text "★[m_rank] / [MAX_BOND_RANK]" font gui.name_text_font size 20 color DJ_PINK_DEEP

                                            bar:
                                                value StaticValue(m_bar_value, m_bar_range)
                                                xfill True
                                                ysize 10
                                                left_bar Solid(DJ_PINK_DEEP)
                                                right_bar Solid(DJ_BAR_TRACK_LIGHT)
                                                thumb None

                                            if m_rank >= 1:
                                                text _("♪ Bond Event 1 desbloqueado • Cap. 1") font gui.name_text_font size 16 color DJ_CYAN_DEEP
                                            elif m_remaining is not None:
                                                text _("Faltam [m_remaining] pts para o próximo Rank") size 16 color DJ_INK_MUTED

            ## Teaser do Capítulo 1 — Em Desenvolvimento
            frame:
                xfill True
                background dj_accent_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, DJ_CYAN_DEEP, border=2, accent_width=6)
                padding (26, 14, 18, 14)

                vbox:
                    spacing 5
                    xfill True
                    text _("PRÓXIMO EPISÓDIO • EM DESENVOLVIMENTO") font gui.name_text_font size 17 color DJ_CYAN_DEEP
                    text "[next_title_display!t]" font gui.name_text_font size 22 color DJ_INK
                    text _("Obrigado por jogar a Demo! Salve seu progresso para continuar amanhã às 9h na PixelNeko Studios.") size 18 color DJ_INK_MUTED

            ## Ações Diretas (grid 2x2 simétrico — legíveis em PT-BR / EN / JA, sem saída abrupta)
            grid 2 2:
                xfill True
                spacing 14

                if live_rank != RANK_S:
                    textbutton _("▶ Rejogar por Rank S"):
                        style "dj_btn_primary"
                        xfill True
                        text_xalign 0.5
                        action Show(screen_for_challenge(challenge_id), challenge_id=challenge_id, is_replay=True)
                else:
                    textbutton _("Rejogar Desafio"):
                        style "dj_btn_editorial"
                        xfill True
                        text_xalign 0.5
                        action Show(screen_for_challenge(challenge_id), challenge_id=challenge_id, is_replay=True)

                textbutton _("Abrir Caderno"):
                    style ("dj_btn_primary" if live_rank == RANK_S else "dj_btn_editorial")
                    xfill True
                    text_xalign 0.5
                    action Show("notebook_glossary", initial_tab=DJ_TAB_CONCEPTS, in_challenge=False)

                textbutton _("Salvar Progresso"):
                    style "dj_btn_editorial"
                    xfill True
                    text_xalign 0.5
                    action ShowMenu("save")

                textbutton _("Voltar ao Menu Principal"):
                    style "dj_btn_editorial"
                    xfill True
                    text_xalign 0.5
                    action Return(True)

    ## Impede que o scroll do mouse tire o jogador da tela final por acidente.
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
