## Tela do Notebook — Desafio 2 do Cap. 0: laço `for` com acumulador (`sell_total(items)`).
## Esquerda: código de 8 linhas fixas (só leitura) + 4 ajustes ◀ ▶ (S1–S4) + Testar.
## Direita: rastro item por item (Entrou? / Obtido / Esperado) + total devolvido; card da mentora.
## 100% delegada ao `LoopSumSession` (game/engines/challenges/loop_sum/session.py).
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seção 3)

init python:
    from engines.challenges.loop_sum.session import LoopSumSession
    from engines.data.datasets import RARITY_SSR

    def resolve_loop_code_line_background(session, line, focus_slot):
        """Fundo da linha de código: erro marcado > alvo da dica 3 > foco do ajuste > nenhum."""
        slot_id = line.slot_id
        if slot_id is None:
            return None
        is_live_line = not line.is_ghost
        if is_live_line and session.is_flagged_slot(slot_id):
            return dj_accent_box(DJ_ROW_FAIL_BG, DJ_DARK_BORDER, DJ_FAIL, border=1, accent_width=5)
        if is_live_line and session.hint_target_slot_id == slot_id:
            return dj_accent_box(DJ_DARK_SELECTED, DJ_DARK_BORDER, DJ_CYAN, border=1, accent_width=5)
        if slot_id == focus_slot:
            return Solid(DJ_DARK_SELECTED)
        return None

    def format_entered_parts(matched, is_stale):
        """Coluna "Entrou?": ✓ ciano (entrou no if), — (não entrou), vazio (não rodou)."""
        if is_stale or matched is None:
            return ("", DJ_MUTED_ON_DARK)
        if matched:
            return ("✓", DJ_CYAN)
        return ("—", DJ_MUTED_ON_DARK)

    def format_total_value(value, is_stale):
        """Total exibido no rastro; `—` quando a volta não rodou ou o código mudou."""
        if is_stale or value is None:
            return "—"
        return str(value)

screen laptop_loop_challenge(challenge_id="ch00_loop_sum", is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = LoopSumSession(DEFAULT_REGISTRY.get(challenge_id), is_replay=is_replay)
    default focus_slot = None

    $ active_lang = get_active_language()
    on "show" action If(should_open_mission(challenge_id), true=Show("dj_mission_card", session=session, active_lang=active_lang))
    $ is_stale = session.has_untested_edits
    $ trace_rows = session.results.rows()
    $ summary = session.total_summary()

    add Solid(DJ_DARK_BG)

    vbox:
        xpos 36
        ypos 24
        xsize 1848
        ysize 1032
        spacing 16

        use dj_challenge_header(session, active_lang, "laptop_loop_challenge", is_replay, _("Resetar"), _("Apagar ajustes?"), _("Resetar ajustes do laço"))

        hbox:
            xfill True
            yfill True
            spacing 20

            ## COLUNA ESQUERDA — Código (só leitura) + Ajustes S1–S4
            frame:
                xsize 850
                yfill True
                background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=2)
                padding (22, 18)

                vbox:
                    xfill True
                    yfill True
                    spacing 12

                    side "l r":
                        xfill True
                        text _("MONTE O LAÇO") font gui.name_text_font size 21 color DJ_SOFT_ON_DARK
                        text _("Tentativas: [session.attempts]") size 20 color DJ_MUTED_ON_DARK

                    ## Painel de código: 8 linhas fixas; S1/S4 mudam de linha sem mexer no layout.
                    frame:
                        xfill True
                        background dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, border=1)
                        padding (16, 14)

                        vbox:
                            xfill True
                            spacing 0
                            text session.file_label font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK ysize 28 substitute False

                            for line in session.code_lines():
                                $ line_bg = resolve_loop_code_line_background(session, line, focus_slot)
                                $ is_flagged = (not line.is_ghost) and line.slot_id is not None and session.is_flagged_slot(line.slot_id)
                                frame:
                                    xfill True
                                    ysize 40
                                    background line_bg
                                    padding (0, 6, 8, 6)

                                    side "l r":
                                        xfill True
                                        yalign 0.5

                                        hbox:
                                            spacing 12
                                            yalign 0.5
                                            text str(line.line_no) font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK xsize 44 text_align 1.0
                                            text dj_code_markup(line.code) font DJ_MONO_FONT size 22 color DJ_LIGHT_TEXT

                                        if line.slot_id is not None:
                                            hbox:
                                                spacing 8
                                                yalign 0.5
                                                if is_flagged:
                                                    text "✗" font gui.name_text_font size 20 color DJ_FAIL yalign 0.5
                                                frame:
                                                    background dj_bordered_box(DJ_DARK_SURFACE, (DJ_DARK_BORDER if line.is_ghost else DJ_CYAN), border=1)
                                                    padding (8, 2)
                                                    text session.slot_tag(line.slot_id) font gui.name_text_font size 16 color (DJ_MUTED_ON_DARK if line.is_ghost else DJ_CYAN) substitute False
                                        else:
                                            null

                    ## Painel de ajustes: uma linha por slot, ◀ [valor] ▶ (clicar no valor também avança)
                    vbox:
                        xfill True
                        spacing 10

                        for slot_id in session.slot_ids:
                            $ slot_label = session.slot_label(slot_id, active_lang)
                            $ slot_value = session.slot_display(slot_id, active_lang)
                            hbox:
                                spacing 10
                                ysize 52

                                frame:
                                    xsize 56
                                    yalign 0.5
                                    background dj_bordered_box(DJ_DARK_SURFACE, DJ_CYAN, border=1)
                                    padding (8, 4)
                                    text session.slot_tag(slot_id) font gui.name_text_font size 16 color DJ_CYAN xalign 0.5 substitute False
                                frame:
                                    xsize 200
                                    yalign 0.5
                                    background None
                                    padding (0, 0)
                                    text slot_label size 20 color DJ_MUTED_ON_DARK substitute False
                                textbutton "◀":
                                    style "dj_btn_step"
                                    xsize 48
                                    yalign 0.5
                                    alt _("Opção anterior: [slot_label]")
                                    hovered SetScreenVariable("focus_slot", slot_id)
                                    unhovered SetScreenVariable("focus_slot", None)
                                    action DJInvoke(session.cycle_slot, slot_id, -1)
                                button:
                                    xsize 414
                                    yalign 0.5
                                    background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=1)
                                    hover_background dj_bordered_box(DJ_DARK_HOVER, DJ_CYAN, border=1)
                                    padding (14, 10)
                                    alt _("Próxima opção: [slot_label]")
                                    hovered SetScreenVariable("focus_slot", slot_id)
                                    unhovered SetScreenVariable("focus_slot", None)
                                    action DJInvoke(session.cycle_slot, slot_id, 1)
                                    if slot_value.is_code:
                                        text dj_code_markup(slot_value.text) font DJ_MONO_FONT size 22 color DJ_LIGHT_TEXT xalign 0.5
                                    else:
                                        text slot_value.text size 21 color DJ_LIGHT_TEXT xalign 0.5 substitute False
                                textbutton "▶":
                                    style "dj_btn_step"
                                    xsize 48
                                    yalign 0.5
                                    alt _("Próxima opção: [slot_label]")
                                    hovered SetScreenVariable("focus_slot", slot_id)
                                    unhovered SetScreenVariable("focus_slot", None)
                                    action DJInvoke(session.cycle_slot, slot_id, 1)

                    textbutton _("▶ TESTAR LAÇO"):
                        xfill True
                        background (dj_bordered_box(DJ_CYAN, DJ_GOLD, border=3) if is_stale else Solid(DJ_CYAN))
                        hover_background Solid(DJ_CYAN_HOVER)
                        padding (24, 14)
                        text_font gui.name_text_font
                        text_size 26
                        text_color DJ_INK
                        text_xalign 0.5
                        action DJInvoke(session.run_tests, active_lang)

            ## COLUNA DIREITA — Rastro por item + Mentora
            vbox:
                xfill True
                yfill True
                spacing 18

                frame:
                    xfill True
                    ysize 494
                    background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=2)
                    padding (24, 20)

                    vbox:
                        xfill True
                        spacing 8

                        side "l r":
                            xfill True
                            hbox:
                                spacing 10
                                yalign 0.5
                                text _("TESTE EM TEMPO REAL •") font gui.name_text_font size 21 color DJ_CYAN
                                text "TABLE: items" font DJ_MONO_FONT size 21 color DJ_MUTED_ON_DARK

                            if is_stale:
                                frame:
                                    background dj_bordered_box(DJ_WARN_BG, DJ_GOLD, border=1)
                                    padding (12, 4)
                                    text _("• CÓDIGO ALTERADO — RETESTE") font gui.name_text_font size 19 color DJ_GOLD
                            else:
                                text _("[session.results.passed_count]/[session.results.case_count] passaram") font DJ_MONO_FONT size 21 color (DJ_PASS if session.can_complete else DJ_SOFT_ON_DARK)

                        ## Cabeçalho (240 | 80 | 130 | 130 | 130 | 140)
                        frame:
                            xfill True
                            background None
                            padding (18, 0, 12, 0)
                            hbox:
                                spacing 10
                                text _("Item") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 240
                                text "rarity" font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK xsize 80
                                text _("Entrou?") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 130
                                text _("Obtido") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 130
                                text _("Esperado") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 130
                                text _("Status") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 140

                        add Solid(DJ_DARK_BORDER) ysize 2

                        for row_idx, row in enumerate(trace_rows):
                            $ badge_icon, badge_token, badge_color = format_status_parts(row.status, is_stale)
                            $ entered_icon, entered_color = format_entered_parts(row.matched, is_stale)
                            $ row_anim = session.results.row_anim(row) if (not persistent.reduce_motion) else ROW_ANIM_NONE
                            $ row_tf = resolve_row_transform(row_anim, row_idx * DJ_TRACE_ANIM_STAGGER, session.attempts)
                            $ is_skipped = (not is_stale) and row.status == STATUS_SKIPPED
                            $ name_color = DJ_MUTED_ON_DARK if is_skipped else DJ_LIGHT_TEXT
                            $ actual_color = DJ_MUTED_ON_DARK if (is_stale or is_skipped) else (DJ_FAIL if row.status == STATUS_FAIL else DJ_LIGHT_TEXT)
                            frame at row_tf:
                                xfill True
                                ysize resolve_table_row_height(len(trace_rows))
                                background resolve_status_row_background(row.status, is_stale or is_skipped)
                                padding (18, 4, 12, 4)
                                hbox:
                                    spacing 10
                                    yalign 0.5
                                    text row.item_name font DJ_MONO_FONT size 20 color name_color xsize 240 substitute False
                                    text row.rarity font DJ_MONO_FONT size 20 color (DJ_GOLD if row.rarity == RARITY_SSR else DJ_CYAN) xsize 80 substitute False
                                    text entered_icon font gui.name_text_font size 20 color entered_color xsize 130 substitute False
                                    text format_total_value(row.actual_total, is_stale) font DJ_MONO_FONT size 20 color actual_color xsize 130 substitute False
                                    text format_total_value(row.expected_total, False) font DJ_MONO_FONT size 20 color DJ_SOFT_ON_DARK xsize 130 substitute False
                                    hbox:
                                        spacing 6
                                        xsize 140
                                        text badge_icon font gui.name_text_font size 20 color badge_color substitute False
                                        text badge_token font DJ_MONO_FONT size 20 color badge_color substitute False

                        ## Linha de total: o teste que decide (Total obtido x Esperado)
                        $ total_icon, total_token, total_color = format_status_parts(summary.status, is_stale)
                        frame:
                            xfill True
                            ysize 56
                            background dj_accent_box(DJ_INK, DJ_DARK_BORDER, (DJ_DARK_BORDER if is_stale else total_color), border=2, accent_width=6)
                            padding (18, 10, 12, 10)
                            hbox:
                                spacing 10
                                yalign 0.5
                                text _("TOTAL DEVOLVIDO") font gui.name_text_font size 20 color DJ_SOFT_ON_DARK xsize 470
                                text format_total_value(summary.actual, is_stale) font DJ_MONO_FONT size 22 color (DJ_MUTED_ON_DARK if is_stale else total_color) xsize 130 substitute False
                                text format_total_value(summary.expected, False) font DJ_MONO_FONT size 22 color DJ_SOFT_ON_DARK xsize 130 substitute False
                                hbox:
                                    spacing 6
                                    xsize 140
                                    text total_icon font gui.name_text_font size 20 color total_color substitute False
                                    text total_token font DJ_MONO_FONT size 20 color total_color substitute False

                use dj_mentor_card(session, active_lang)

    if is_replay:
        key "K_ESCAPE" action Hide("laptop_loop_challenge")

    ## Roda do mouse/PageUp não pode recriar a sessão e apagar o progresso (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
