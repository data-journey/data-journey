## Caderno do Estagiário (Sobreposição Modal em 3 Abas — zorder 120)
## Regra crítica: SEMPRE aberto via Show("notebook_glossary", ...) e fechado via Hide("notebook_glossary"),
## nunca ShowMenu(...), preservando 100% do rascunho quando aberto durante um desafio.
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

define DJ_ZORDER_GLOSSARY = 120
define DJ_TAB_CONCEPTS = "concepts"
define DJ_TAB_BONDS = "bonds"
define DJ_TAB_CHALLENGES = "challenges"

init python:
    from engines.progression import MAX_BOND_RANK, RANK_A, RANK_B, RANK_S

    def get_rank_badge_color(rank):
        """Retorna a cor oficial da paleta para Maestria S / A / B."""
        rank_colors = {
            RANK_S: DJ_GOLD,
            RANK_A: DJ_CYAN,
            RANK_B: DJ_LIGHT_TEXT,
        }
        return rank_colors.get(rank, DJ_LIGHT_TEXT)

screen notebook_glossary(initial_tab=DJ_TAB_CONCEPTS, in_challenge=False):
    modal True
    zorder DJ_ZORDER_GLOSSARY

    default active_tab = initial_tab
    default selected_note_id = None

    $ active_lang = get_active_language()
    $ unlocked_entries = DEFAULT_GLOSSARY.list_unlocked(unlocked_notes)
    $ current_note_id = selected_note_id if (selected_note_id in unlocked_notes) else (unlocked_entries[0].note_id if unlocked_entries else None)

    add Solid(DJ_SCRIM)

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1560
        ysize 920
        background Solid(DJ_PAPER)
        padding (40, 32)

        vbox:
            spacing 20
            xfill True
            yfill True

            ## Cabeçalho + Abas + Fechar
            side "l r":
                xfill True
                yalign 0.5

                text _("CADERNO DO ESTAGIÁRIO") font gui.name_text_font size 36 color DJ_INK yalign 0.5

                hbox:
                    yalign 0.5
                    spacing 12

                    textbutton _("Conceitos"):
                        style "dj_action_button"
                        text_size 24
                        selected (active_tab == DJ_TAB_CONCEPTS)
                        action SetScreenVariable("active_tab", DJ_TAB_CONCEPTS)

                    textbutton _("Vínculos & Perfil"):
                        style "dj_action_button"
                        text_size 24
                        selected (active_tab == DJ_TAB_BONDS)
                        action SetScreenVariable("active_tab", DJ_TAB_BONDS)

                    textbutton _("Desafios & Maestria"):
                        style "dj_action_button"
                        text_size 24
                        selected (active_tab == DJ_TAB_CHALLENGES)
                        action SetScreenVariable("active_tab", DJ_TAB_CHALLENGES)

                    textbutton _("Fechar ✕"):
                        style "dj_action_button"
                        text_size 24
                        action Hide("notebook_glossary")

            add Solid(DJ_INK) ysize 4

            ## ABA 1 — Conceitos (Guia Mangá)
            if active_tab == DJ_TAB_CONCEPTS:
                if not unlocked_entries:
                    frame:
                        xfill True
                        yfill True
                        background Solid(DJ_PAPER_SHADE)
                        padding (40, 40)
                        text _("Nenhum conceito desbloqueado ainda. Avance pela mentoria do Guia Mangá para preencher seu Caderno!") size 28 color DJ_INK_MUTED xalign 0.5 yalign 0.5
                else:
                    hbox:
                        xfill True
                        yfill True
                        spacing 24

                        ## Lista de conceitos desbloqueados
                        frame:
                            xsize 460
                            yfill True
                            background Solid(DJ_DARK_BG)
                            padding (20, 20)

                            vbox:
                                spacing 12
                                text _("Conceitos Desbloqueados") font gui.name_text_font size 24 color DJ_GOLD
                                for entry in unlocked_entries:
                                    $ rendered_item = DEFAULT_GLOSSARY.render_entry(entry.note_id, active_lang)
                                    textbutton rendered_item["title"]:
                                        style "dj_action_button"
                                        xfill True
                                        text_size 22
                                        selected (current_note_id == entry.note_id)
                                        action SetScreenVariable("selected_note_id", entry.note_id)

                        ## Detalhe do conceito selecionado
                        if current_note_id is not None:
                            $ detail = DEFAULT_GLOSSARY.render_entry(current_note_id, active_lang)
                            $ detail_arc = detail["arc"]
                            frame:
                                xfill True
                                yfill True
                                background Solid(DJ_CARD)
                                padding (32, 28)

                                vbox:
                                    spacing 20
                                    xfill True

                                    text _("ARCO [detail_arc]") font gui.name_text_font size 20 color DJ_PINK
                                    text detail["title"] font gui.name_text_font size 34 color DJ_INK substitute False
                                    text detail["summary"] size 26 color DJ_INK_MUTED substitute False

                                    frame:
                                        xfill True
                                        background Solid(DJ_DARK_BG)
                                        padding (24, 20)
                                        vbox:
                                            spacing 10
                                            text _("Padrão Conceitual") font gui.name_text_font size 20 color DJ_CYAN
                                            text detail["key_syntax"] font DJ_MONO_FONT size 24 color DJ_LIGHT_TEXT substitute False

                                    textbutton _("Rever Painéis do Guia Mangá"):
                                        style "dj_action_button"
                                        action Show("manga_panel", note_id=current_note_id, is_overlay=True)

            ## ABA 2 — Vínculos & Perfil
            elif active_tab == DJ_TAB_BONDS:
                $ role_display = get_player_role_display()
                vbox:
                    spacing 22
                    xfill True
                    yfill True

                    frame:
                        xfill True
                        background Solid(DJ_DARK_BG)
                        padding (28, 22)
                        side "l r":
                            xfill True
                            vbox:
                                spacing 6
                                text player_name font gui.name_text_font size 36 color DJ_GOLD substitute False
                                text _("Cargo atual: [role_display]") size 24 color DJ_CYAN
                            text "[current_chapter_label!t]" font gui.name_text_font size 22 color DJ_PINK yalign 0.5

                    if not known_mentors:
                        text _("Você ainda não conheceu ninguém do time de dados.") size 26 color DJ_INK_MUTED
                    else:
                        hbox:
                            spacing 24
                            xfill True

                            for mentor_id in known_mentors:
                                $ m_name = MENTOR_DISPLAY_NAMES.get(mentor_id, mentor_id.title())
                                $ m_points = affinity_points.get(mentor_id, 0)
                                $ m_rank = get_mentor_rank(mentor_id)
                                $ m_title = get_mentor_rank_title(mentor_id)
                                $ m_remaining = DEFAULT_PROGRESSION.points_to_next_rank(m_points)
                                $ m_bar_value, m_bar_range = DEFAULT_PROGRESSION.rank_progress(m_points)
                                frame:
                                    xsize 460
                                    background Solid(DJ_CARD)
                                    padding (24, 22)

                                    vbox:
                                        spacing 12
                                        side "l r":
                                            xfill True
                                            text m_name font gui.name_text_font size 32 color DJ_INK substitute False
                                            text "★[m_rank] / [MAX_BOND_RANK]" font gui.name_text_font size 28 color DJ_PINK

                                        text m_title font gui.name_text_font size 24 color DJ_INK_MUTED substitute False
                                        text _("Pontos de vínculo: [m_points]") size 22 color DJ_INK

                                        ## Barra até o próximo Rank (GAP-B4)
                                        bar:
                                            value StaticValue(m_bar_value, m_bar_range)
                                            xfill True
                                            ysize 14
                                            left_bar Solid(DJ_PINK)
                                            right_bar Solid(DJ_DARK_BORDER)
                                            thumb None

                                        if m_remaining is None:
                                            text _("Vínculo máximo alcançado!") font gui.name_text_font size 22 color DJ_GOLD
                                        else:
                                            text _("Faltam [m_remaining] pts para o próximo Rank") size 21 color DJ_INK_MUTED

                                        add Solid(DJ_DARK_BORDER) ysize 2

                                        if m_rank >= 1:
                                            text _("Bond Event Rank 1 desbloqueado • disponível no Cap. 1") size 20 color DJ_CYAN_DEEP
                                        else:
                                            text _("Interaja nos capítulos para desbloquear Bond Events") size 20 color DJ_INK_MUTED

            ## ABA 3 — Desafios & Maestria
            elif active_tab == DJ_TAB_CHALLENGES:
                if not challenge_mastery:
                    frame:
                        xfill True
                        yfill True
                        background Solid(DJ_PAPER_SHADE)
                        padding (40, 40)
                        text _("Nenhum desafio concluído ainda. Resolva seu primeiro desafio no Notebook do Estagiário!") size 28 color DJ_INK_MUTED xalign 0.5 yalign 0.5
                else:
                    vbox:
                        spacing 16
                        xfill True
                        yfill True

                        if in_challenge:
                            text _("Conclua ou feche o desafio atual antes de iniciar um replay.") size 22 color DJ_PINK

                        for cid, record in challenge_mastery.items():
                            $ c_title = DEFAULT_REGISTRY.get(cid).get_title(active_lang) if DEFAULT_REGISTRY.has(cid) else cid
                            $ c_rank = record.get("rank", RANK_B)
                            $ c_awarded = record.get("affinity_awarded", 0)
                            $ c_cap = DEFAULT_PROGRESSION.max_challenge_affinity()
                            $ c_color = get_rank_badge_color(c_rank)

                            frame:
                                xfill True
                                background Solid(DJ_DARK_BG)
                                padding (26, 20)

                                side "l r":
                                    xfill True
                                    yalign 0.5

                                    vbox:
                                        spacing 6
                                        text c_title font gui.name_text_font size 28 color DJ_LIGHT_TEXT substitute False
                                        text _("Afinidade recebida neste desafio: +[c_awarded] / [c_cap] (anti-farm ativo)") size 20 color DJ_MUTED_ON_DARK

                                    hbox:
                                        yalign 0.5
                                        spacing 14

                                        if c_rank == RANK_S:
                                            frame:
                                                background Solid(DJ_GOLD)
                                                padding (16, 10)
                                                text _("★ SELO SSR") font gui.name_text_font size 24 color DJ_INK

                                        frame:
                                            background Solid(DJ_DARK_SURFACE)
                                            padding (20, 10)
                                            text _("RANK [c_rank]") font gui.name_text_font size 28 color c_color

                                        if not in_challenge:
                                            textbutton _("Rejogar"):
                                                style "dj_action_button"
                                                action [
                                                    Hide("notebook_glossary"),
                                                    Show("laptop_challenge", challenge_id=cid, is_replay=True),
                                                ]

    key "K_ESCAPE" action Hide("notebook_glossary")
