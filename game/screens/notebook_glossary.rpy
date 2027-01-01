## Caderno do Estagiário (Sobreposição Modal em 4 Abas — Modo Editorial Claro, zorder 120)
## Regra crítica: SEMPRE aberto via Show("notebook_glossary", ...) e fechado via Hide("notebook_glossary"),
## nunca ShowMenu(...), preservando 100% do rascunho quando aberto durante um desafio.
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

define DJ_ZORDER_GLOSSARY = 120
define DJ_TAB_CONCEPTS = "concepts"
define DJ_TAB_BONDS = "bonds"
define DJ_TAB_CHALLENGES = "challenges"
define DJ_TAB_RECAP = "recap"

init python:
    from itertools import groupby

    from engines.progression.services.bond import DEFAULT_BOND, MAX_BOND_RANK
    from engines.progression.services.mastery import DEFAULT_MASTERY, RANK_A, RANK_B, RANK_S
    from engines.story.free_time import BondEventStatus, bond_event_status, next_bond_event

    DJ_BOND_STATUS_TEXTS = {
        BondEventStatus.ACCEPTED: _("Convite aceito: a cena já vem"),
        BondEventStatus.INVITING: _("Convite esperando no tempo livre"),
        BondEventStatus.LATER: _("Próximo Bond Event desbloqueado: chega nos próximos episódios"),
        BondEventStatus.LOCKED: _("O próximo Bond Event abre no próximo Rank"),
        BondEventStatus.ALL_SEEN: _("Todos os Bond Events vistos"),
    }

    def dj_entries_by_arc(entries):
        """Os conceitos em grupos (arco, lista), na ordem do catálogo."""
        return [(arc, list(group)) for arc, group in groupby(entries, key=lambda entry: entry.arc)]

    def dj_list_position(note_ids, note_id):
        """Posição (0.0 a 1.0) do item numa lista com rolagem."""
        last = len(note_ids) - 1
        return note_ids.index(note_id) / float(last) if last > 0 and note_id in note_ids else 0.0

    def get_rank_badge_color(rank):
        """Retorna a cor oficial da paleta para Maestria S / A / B sobre badge escuro (DJ_INK)."""
        rank_colors = {
            RANK_S: DJ_GOLD,
            RANK_A: DJ_CYAN,
            RANK_B: DJ_LIGHT_TEXT,
        }
        return rank_colors.get(rank, DJ_LIGHT_TEXT)

screen notebook_glossary(initial_tab=DJ_TAB_CONCEPTS, in_challenge=False, initial_note_id=None):
    modal True
    zorder DJ_ZORDER_GLOSSARY

    default active_tab = initial_tab
    default selected_note_id = initial_note_id

    $ active_lang = get_active_language()
    $ visible_notes = get_visible_notes()
    $ unlocked_entries = DEFAULT_GLOSSARY.list_unlocked(visible_notes)
    $ current_note_id = selected_note_id if (selected_note_id in visible_notes) else (unlocked_entries[0].note_id if unlocked_entries else None)

    add Solid(DJ_SCRIM)

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1560
        ysize 920
        background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
        padding (40, 32)

        vbox:
            spacing 20
            xfill True
            yfill True

            ## Cabeçalho + Abas Editoriais + Fechar
            side "l r":
                xfill True
                yalign 0.5

                text _("CADERNO DO ESTAGIÁRIO") font gui.name_text_font size 28 color DJ_INK yalign 0.5

                hbox:
                    yalign 0.5
                    spacing 10

                    textbutton _("Conceitos"):
                        style "dj_btn_tab"
                        selected (active_tab == DJ_TAB_CONCEPTS)
                        action SetScreenVariable("active_tab", DJ_TAB_CONCEPTS)

                    ## O treino abre sem save: vínculo e Maestria apareceriam zerados.
                    if not dj_training_active:
                        textbutton _("Vínculos & Perfil"):
                            style "dj_btn_tab"
                            selected (active_tab == DJ_TAB_BONDS)
                            action SetScreenVariable("active_tab", DJ_TAB_BONDS)

                        textbutton _("Desafios & Maestria"):
                            style "dj_btn_tab"
                            selected (active_tab == DJ_TAB_CHALLENGES)
                            action SetScreenVariable("active_tab", DJ_TAB_CHALLENGES)

                        textbutton _("Onde eu parei"):
                            style "dj_btn_tab"
                            selected (active_tab == DJ_TAB_RECAP)
                            action SetScreenVariable("active_tab", DJ_TAB_RECAP)

                    textbutton _("Fechar ✕"):
                        style "dj_btn_editorial"
                        text_size 23
                        alt _("Fechar Caderno")
                        action Hide("notebook_glossary")

            add Solid(DJ_INK) ysize 3

            ## ABA 1 — Conceitos (Guia Mangá)
            if active_tab == DJ_TAB_CONCEPTS:
                if not unlocked_entries:
                    frame:
                        xfill True
                        yfill True
                        background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=2)
                        padding (40, 40)
                        text _("Nenhum conceito desbloqueado ainda. Avance pela mentoria do Guia Mangá para preencher seu Caderno!") size 28 color DJ_INK_MUTED xalign 0.5 yalign 0.5
                else:
                    hbox:
                        xfill True
                        yfill True
                        spacing 24

                        ## Lista de conceitos desbloqueados (Editorial claro)
                        frame:
                            xsize 450
                            yfill True
                            background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=2)
                            padding (20, 20)

                            vbox:
                                spacing 12
                                text _("Conceitos Desbloqueados") font gui.name_text_font size 23 color DJ_INK
                                add Solid(DJ_PAPER_BORDER) ysize 2
                                ## Abre com o conceito escolhido à vista
                                viewport:
                                    xfill True
                                    yfill True
                                    yinitial dj_list_position([entry.note_id for entry in unlocked_entries], current_note_id)
                                    scrollbars "vertical"
                                    mousewheel True
                                    draggable True

                                    vbox:
                                        spacing 12
                                        xfill True
                                        for arc, arc_entries in dj_entries_by_arc(unlocked_entries):
                                            $ detail_arc = arc
                                            text _("ARCO [detail_arc]") font gui.name_text_font size 20 color DJ_PINK_DEEP
                                            for entry in arc_entries:
                                                $ rendered_item = DEFAULT_GLOSSARY.render_entry(entry.note_id, active_lang)
                                                textbutton dj_message_markup(rendered_item.title):
                                                    style "dj_btn_tab"
                                                    xfill True
                                                    text_size 22
                                                    selected (current_note_id == entry.note_id)
                                                    action SetScreenVariable("selected_note_id", entry.note_id)

                        ## Detalhe do conceito selecionado
                        if current_note_id is not None:
                            $ detail = DEFAULT_GLOSSARY.render_entry(current_note_id, active_lang)
                            $ detail_arc = detail.arc
                            frame:
                                xfill True
                                yfill True
                                background dj_bordered_box(DJ_CARD, DJ_PAPER_BORDER, border=2)
                                padding (32, 28)

                                vbox:
                                    spacing 20
                                    xfill True

                                    text _("ARCO [detail_arc]") font gui.name_text_font size 20 color DJ_PINK_DEEP
                                    text dj_message_markup(detail.title) font gui.name_text_font size 34 color DJ_INK
                                    text dj_message_markup(detail.summary) size 26 color DJ_INK_MUTED

                                    ## Bloco de sintaxe/código propositalmente escuro (IDE)
                                    frame:
                                        xfill True
                                        background dj_bordered_box(DJ_DARK_BG, DJ_INK, border=2)
                                        padding (24, 20)
                                        vbox:
                                            spacing 10
                                            text _("Padrão Conceitual") font gui.name_text_font size 20 color DJ_CYAN
                                            text escape_renpy_text(detail.key_syntax) font DJ_MONO_FONT size 24 color DJ_LIGHT_TEXT

                                    textbutton _("Rever Painéis do Guia Mangá"):
                                        style "dj_btn_primary"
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
                        background dj_accent_box(DJ_PAPER_SHADE, DJ_INK, DJ_CYAN_DEEP, border=2, accent_width=8)
                        padding (34, 20, 26, 20)
                        side "l r":
                            xfill True
                            vbox:
                                spacing 6
                                text player_name font gui.name_text_font size 36 color DJ_INK substitute False
                                text _("Cargo atual: [role_display]") font gui.name_text_font size 23 color DJ_CYAN_DEEP
                            frame:
                                background Solid(DJ_INK)
                                padding (14, 8)
                                yalign 0.5
                                text "[current_chapter_label!t]" font gui.name_text_font size 21 color DJ_GOLD

                    if not known_mentors:
                        text _("Você ainda não conheceu ninguém do time de dados.") size 26 color DJ_INK_MUTED
                    else:
                        vpgrid:
                            cols 2
                            spacing 24
                            xfill True
                            yfill True
                            scrollbars "vertical"
                            mousewheel True
                            draggable True

                            for mentor_id in known_mentors:
                                $ m_name = get_mentor_display_name(mentor_id)
                                $ m_points = affinity_points.get(mentor_id, 0)
                                $ m_rank = get_mentor_rank(mentor_id)
                                $ m_title = get_mentor_rank_title(mentor_id)
                                $ m_remaining = DEFAULT_BOND.points_to_next_rank(m_points)
                                $ m_bar_value, m_bar_range = DEFAULT_BOND.rank_progress(m_points)
                                frame:
                                    xsize 722
                                    background dj_bordered_box(DJ_CARD, DJ_PAPER_BORDER, border=2)
                                    padding (24, 22)

                                    vbox:
                                        spacing 12
                                        side "l r":
                                            xfill True
                                            text m_name font gui.name_text_font size 32 color DJ_INK substitute False
                                            text "★[m_rank] / [MAX_BOND_RANK]" font gui.name_text_font size 28 color DJ_PINK_DEEP

                                        text m_title font gui.name_text_font size 24 color DJ_INK_MUTED substitute False
                                        text _("Pontos de vínculo: [m_points]") size 22 color DJ_INK

                                        ## Barra com preenchimento mais escuro/vivo que o trilho claro (WCAG)
                                        bar:
                                            value StaticValue(m_bar_value, m_bar_range)
                                            xfill True
                                            ysize 14
                                            left_bar Solid(DJ_PINK_DEEP)
                                            right_bar Solid(DJ_BAR_TRACK_LIGHT)
                                            thumb None

                                        if m_remaining is None:
                                            text _("Vínculo máximo alcançado!") font gui.name_text_font size 22 color DJ_GOLD_DEEP
                                        else:
                                            text _("Faltam [m_remaining] pts para o próximo Rank") size 21 color DJ_INK_MUTED

                                        add Solid(DJ_PAPER_BORDER) ysize 2

                                        $ bond_status = bond_event_status(mentor_id, available_bond_events, completed_bond_events, dj_episode_id, EPISODES)
                                        if dj_bond_tonight and dj_bond_tonight == next_bond_event(mentor_id, available_bond_events, completed_bond_events):
                                            $ bond_status = BondEventStatus.ACCEPTED
                                        text DJ_BOND_STATUS_TEXTS[bond_status] size 20 color (DJ_CYAN_DEEP if bond_status is BondEventStatus.INVITING else DJ_INK_MUTED)

            ## ABA 4 — Onde eu parei
            elif active_tab == DJ_TAB_RECAP:
                frame:
                    xfill True
                    yfill True
                    background dj_bordered_box(DJ_CARD, DJ_PAPER_BORDER, border=2)
                    padding (40, 34)
                    use dj_recap_lines

            ## ABA 3 — Desafios & Maestria
            elif active_tab == DJ_TAB_CHALLENGES:
                if not challenge_mastery:
                    frame:
                        xfill True
                        yfill True
                        background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=2)
                        padding (40, 40)
                        text _("Nenhum desafio concluído ainda. Resolva seu primeiro desafio no Notebook do Estagiário!") size 28 color DJ_INK_MUTED xalign 0.5 yalign 0.5
                else:
                    viewport:
                        xfill True
                        yfill True
                        scrollbars "vertical"
                        mousewheel True
                        draggable True

                        vbox:
                            spacing 16
                            xfill True

                            if in_challenge:
                                text _("Conclua ou feche o desafio atual antes de iniciar um replay.") font gui.name_text_font size 22 color DJ_PINK_DEEP

                            for cid, record in challenge_mastery.items():
                                $ c_has_engine = DEFAULT_REGISTRY.has(cid)
                                $ c_title = DEFAULT_REGISTRY.get(cid).get_title(active_lang) if c_has_engine else cid
                                $ c_awards_affinity = DEFAULT_REGISTRY.awards_affinity(cid)
                                $ c_rank = record.get(KEY_RANK, RANK_B)
                                $ c_awarded = record.get(KEY_AFFINITY_AWARDED, 0)
                                $ c_cap = DEFAULT_MASTERY.max_challenge_affinity()
                                $ c_color = get_rank_badge_color(c_rank)

                                frame:
                                    xfill True
                                    background dj_bordered_box(DJ_CARD, DJ_PAPER_BORDER, border=2)
                                    padding (26, 20)

                                    side "l r":
                                        xfill True
                                        yalign 0.5

                                        vbox:
                                            spacing 6
                                            text c_title font gui.name_text_font size 28 color DJ_INK substitute False
                                            if c_awards_affinity:
                                                text _("Afinidade recebida neste desafio: +[c_awarded] de [c_cap]") size 20 color DJ_INK_MUTED
                                            else:
                                                text _("Desafio de prática do capítulo • vale para Maestria e ★ SELO SSR") size 20 color DJ_INK_MUTED

                                        hbox:
                                            yalign 0.5
                                            spacing 14

                                            if c_rank == RANK_S:
                                                frame:
                                                    background dj_bordered_box(DJ_GOLD_PALE, DJ_GOLD_DEEP, border=2)
                                                    padding (16, 10)
                                                    text _("★ SELO SSR") font gui.name_text_font size 22 color DJ_GOLD_DEEP

                                            frame:
                                                background Solid(DJ_INK)
                                                padding (20, 10)
                                                text _("RANK [c_rank]") font gui.name_text_font size 26 color c_color

                                            if not in_challenge:
                                                textbutton _("Rejogar"):
                                                    style "dj_btn_primary"
                                                    alt __("Rejogar %(title)s. Rank atual: %(rank)s") % {"title": c_title, "rank": c_rank}
                                                    action [
                                                        Hide("notebook_glossary"),
                                                        Show(screen_for_challenge(cid), challenge_id=cid, is_replay=True),
                                                    ]

    key "game_menu" activate_sound DJ_SFX_CLICK action Hide("notebook_glossary")

    ## Roda do mouse/PageUp não pode voltar a história por baixo desta tela (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
