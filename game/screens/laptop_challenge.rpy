## Tela do Notebook do Estagiário (Desafios Interativos — Cap. 0: Blocos Visuais)
## Modo IDE Escuro (#161B26 / #1E2636) com hierarquia clara de CTAs, cores semânticas,
## sinalização de estado `_dirty`, faixas de status por linha e acessibilidade `alt`.
## 100% delegada ao controller `BackpackFilterSession` em game/engines/challenges/backpack_filter/session.py.
## Barra superior e card da mentora vêm de dj_challenge_header / dj_mentor_card (via `use`).
## Usa zorder fixo 115 (acima de HUD 50 e chapter_end_card 105; abaixo de Caderno 120 e Guia Mangá 130).
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

init python:
    from engines.challenges.backpack_filter.rules import FILTER_FUNCTION_SIGNATURE
    from engines.data.datasets import RARITY_SSR

    DJ_RULE_LINE_HEIGHT = 66
    DJ_RULE_GUTTER_WIDTH = 44
    DJ_RULE_INDENT = 56
    DJ_RULE_KEYWORD_WIDTH = 78
    DJ_RULE_RETURN_WIDTH = 100
    DJ_RULE_CONDITION_WIDTH = 400
    DJ_RULE_ACTION_WIDTH = 240

    def resolve_row_background(row, is_stale):
        """Moldura por status; a SSR vendida ganha o destaque vermelho forte (G1)."""
        is_ssr_sold = row.fail_anim == ROW_ANIM_SSR_TRASH
        if not is_stale and row.status == STATUS_FAIL and is_ssr_sold:
            return dj_accent_box(DJ_ROW_SSR_BG, DJ_FAIL, DJ_FAIL, border=2, accent_width=6)
        return resolve_status_row_background(row.status, is_stale)

screen laptop_challenge(challenge_id="ch00_backpack_filter", is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = resume_or_create_session(None if dj_training_active else dj_active_session, challenge_id, is_replay)

    $ active_lang = get_active_language()
    on "show" action If(should_open_mission(challenge_id), true=Show("dj_mission_card", session=session, active_lang=active_lang))
    $ preview_rows = session.results.rows()
    $ col_item, col_rarity, col_expected, col_actual, col_status = DJ_FILTER_TABLE_COLUMNS

    add Solid(DJ_DARK_BG)

    vbox:
        xfill True
        yfill True
        spacing 0

        ## Barra Superior compartilhada (indicador do trio, Dica, Resetar, Fechar ✕)
        use dj_challenge_header(session, active_lang, "laptop_challenge", is_replay, _("Resetar"), _("Apagar regras?"), _("Resetar regras do filtro"))

        ## Corpo Dividido: Esquerda (Regras) | Direita (Tabela + Mentora)
        hbox:
            xfill True
            ysize DJ_IDE_BODY_HEIGHT
            spacing 0

            ## COLUNA ESQUERDA — Montador Visual de Regras IF/ELIF/ELSE
            frame:
                xsize DJ_IDE_EDITOR_WIDTH
                yfill True
                background Solid(DJ_DARK_BG)
                padding (22, 16)

                vbox:
                    xfill True
                    yfill True
                    spacing 12

                    side "l r":
                        xfill True
                        text _("REGRAS DO FILTRO (DE CIMA PARA BAIXO)") font gui.name_text_font size 21 color DJ_SOFT_ON_DARK
                        text _("Tentativas: [session.attempts]") size 20 color DJ_MUTED_ON_DARK

                    vbox:
                        spacing 0

                        ## Linha 1: assinatura da função (só leitura)
                        hbox:
                            ysize DJ_RULE_LINE_HEIGHT
                            spacing 14
                            text "1" font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK xsize DJ_RULE_GUTTER_WIDTH text_align 1.0 yalign 0.5
                            text dj_code_markup(FILTER_FUNCTION_SIGNATURE) font DJ_MONO_FONT size 24 color DJ_LIGHT_TEXT yalign 0.5

                        ## Cada regra são 2 linhas de código: a condição e o return
                        for idx in range(len(session.rules)):
                            $ rule_no = idx + 1
                            $ is_else = session.is_else_rule(idx)
                            $ is_misplaced = session.is_misplaced_else_slot(idx)
                            $ condition_code = session.condition_code(idx)
                            $ action_code = session.action_code(idx)
                            $ rule_alt = {"rule_no": rule_no, "condition": condition_code, "action": action_code}
                            $ condition_width = DJ_RULE_CONDITION_WIDTH + (DJ_RULE_KEYWORD_WIDTH if is_else else 0)
                            frame:
                                xfill True
                                background (dj_accent_box(DJ_ROW_FAIL_BG, DJ_DARK_BORDER, DJ_FAIL, border=1, accent_width=5) if is_misplaced else None)
                                padding (0, 0)

                                vbox:
                                    spacing 0

                                    frame:
                                        style "dj_cell"
                                        xfill True
                                        ysize DJ_RULE_LINE_HEIGHT
                                        side "l r":
                                            xfill True
                                            yalign 0.5
                                            hbox:
                                                yalign 0.5
                                                text str(rule_no * 2) font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK xsize DJ_RULE_GUTTER_WIDTH text_align 1.0 yalign 0.5
                                                null width DJ_RULE_INDENT + 14
                                                if not is_else:
                                                    frame:
                                                        style "dj_cell"
                                                        xsize DJ_RULE_KEYWORD_WIDTH
                                                        yalign 0.5
                                                        text dj_code_markup(session.rule_keyword(idx).lower()) font DJ_MONO_FONT size 24 color DJ_LIGHT_TEXT
                                                use dj_code_stepper(
                                                    condition_code,
                                                    condition_width,
                                                    __("Regra %(rule_no)d: condição anterior. Atual: %(condition)s") % rule_alt,
                                                    __("Regra %(rule_no)d: próxima condição. Atual: %(condition)s") % rule_alt,
                                                    DJInvoke(session.cycle_condition, idx, -1),
                                                    DJInvoke(session.cycle_condition, idx, 1),
                                                )
                                                text ":" font DJ_MONO_FONT size 24 color DJ_LIGHT_TEXT yalign 0.5
                                            hbox:
                                                spacing 8
                                                yalign 0.5
                                                textbutton "▲":
                                                    style "dj_btn_step_compact"
                                                    alt __("Mover a regra %(rule_no)d para cima") % rule_alt
                                                    sensitive (idx > 0)
                                                    action DJInvoke(session.move_up, idx)
                                                textbutton "▼":
                                                    style "dj_btn_step_compact"
                                                    alt __("Mover a regra %(rule_no)d para baixo") % rule_alt
                                                    sensitive (rule_no < len(session.rules))
                                                    action DJInvoke(session.move_down, idx)

                                    frame:
                                        style "dj_cell"
                                        xfill True
                                        ysize DJ_RULE_LINE_HEIGHT
                                        side "l r":
                                            xfill True
                                            yalign 0.5
                                            hbox:
                                                yalign 0.5
                                                text str(rule_no * 2 + 1) font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK xsize DJ_RULE_GUTTER_WIDTH text_align 1.0 yalign 0.5
                                                null width DJ_RULE_INDENT * 2 + 14
                                                frame:
                                                    style "dj_cell"
                                                    xsize DJ_RULE_RETURN_WIDTH
                                                    yalign 0.5
                                                    text dj_code_markup("return") font DJ_MONO_FONT size 24 color DJ_LIGHT_TEXT
                                                use dj_code_stepper(
                                                    action_code,
                                                    DJ_RULE_ACTION_WIDTH,
                                                    __("Regra %(rule_no)d: ação anterior. Atual: %(action)s") % rule_alt,
                                                    __("Regra %(rule_no)d: próxima ação. Atual: %(action)s") % rule_alt,
                                                    DJInvoke(session.cycle_action, idx, -1),
                                                    DJInvoke(session.cycle_action, idx, 1),
                                                )
                                            if is_misplaced:
                                                text _("✗ Mova para o final") font gui.name_text_font size 19 color DJ_FAIL yalign 0.5
                                            else:
                                                null

                    ## Único CTA sólido de alta energia da coluna esquerda
                    frame:
                        style "dj_cell"
                        yfill True
                        textbutton _("▶ TESTAR REGRAS"):
                            xfill True
                            background (dj_bordered_box(DJ_CYAN, DJ_GOLD, border=3) if session.has_untested_edits else Solid(DJ_CYAN))
                            hover_background Solid(DJ_CYAN_HOVER)
                            padding (24, 14)
                            text_font gui.name_text_font
                            text_size 26
                            text_color DJ_INK
                            text_xalign 0.5
                            action DJInvoke(session.run_tests, active_lang)
                            yalign 1.0

            ## COLUNA DIREITA — Prévia de 5 Itens + Mentora Reativa
            vbox:
                xfill True
                yfill True
                spacing 0

                ## Tabela em Tempo Real
                frame:
                    xfill True
                    ysize DJ_IDE_TERMINAL_HEIGHT
                    background Solid(DJ_TERMINAL_BG)
                    padding (24, 16)

                    vbox:
                        xfill True
                        spacing 12

                        $ total_rows = len(preview_rows)
                        side "l r":
                            xfill True
                            hbox:
                                spacing 10
                                yalign 0.5
                                ## Texto traduzível na fonte principal: a mono não tem kana/kanji (GAP-A3).
                                text _("TERMINAL • Testes") font gui.name_text_font size 21 color DJ_SOFT_ON_DARK

                            if session.has_untested_edits:
                                frame:
                                    background dj_bordered_box(DJ_WARN_BG, DJ_GOLD, border=1)
                                    padding (12, 4)
                                    text _("• REGRAS ALTERADAS — RETESTE") font gui.name_text_font size 19 color DJ_GOLD
                            elif session.has_structural_order_error:
                                frame:
                                    background dj_bordered_box(DJ_DANGER_BG, DJ_FAIL, border=1)
                                    padding (12, 4)
                                    text _("✗ ORDEM INVÁLIDA (ELSE NO TOPO)") font gui.name_text_font size 19 color DJ_LIGHT_TEXT
                            else:
                                text _("[session.results.passed_count]/[total_rows] passaram") font gui.name_text_font size 21 color (DJ_PASS if session.can_complete else DJ_SOFT_ON_DARK)

                        ## Cabeçalho da tabela (larguras em DJ_FILTER_TABLE_COLUMNS)
                        frame:
                            xfill True
                            background None
                            padding (18, 0, 12, 0)
                            hbox:
                                spacing 10
                                frame:
                                    style "dj_cell"
                                    xsize col_item
                                    text _("Item") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    style "dj_cell"
                                    xsize col_rarity
                                    text "rarity" font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    style "dj_cell"
                                    xsize col_expected
                                    text _("Esperado") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    style "dj_cell"
                                    xsize col_actual
                                    text _("Obtido") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    style "dj_cell"
                                    xsize col_status
                                    text _("Status") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK

                        add Solid(DJ_DARK_BORDER) ysize 2

                        for row_idx, row in enumerate(preview_rows):
                            $ badge_icon, badge_token, badge_color = format_status_parts(row.status, session.has_untested_edits)
                            $ row_anim = session.results.row_anim(row) if (not persistent.reduce_motion) else ROW_ANIM_NONE
                            $ row_tf = resolve_row_transform(row_anim, row_idx * DJ_ROW_ANIM_STAGGER, session.attempts)
                            $ row_bg = resolve_row_background(row, session.has_untested_edits)
                            $ actual_color = DJ_FAIL if (row_anim == ROW_ANIM_SSR_TRASH and not session.has_untested_edits) else (DJ_MUTED_ON_DARK if session.has_untested_edits else DJ_LIGHT_TEXT)
                            frame at row_tf:
                                xfill True
                                ysize resolve_table_row_height(len(preview_rows))
                                background row_bg
                                padding (18, 4, 12, 4)
                                hbox:
                                    spacing 10
                                    yalign 0.5
                                    frame:
                                        style "dj_cell"
                                        xsize col_item
                                        text row.item_name font DJ_MONO_FONT size 20 color DJ_LIGHT_TEXT substitute False
                                    frame:
                                        style "dj_cell"
                                        xsize col_rarity
                                        text row.rarity font DJ_MONO_FONT size 20 color (DJ_GOLD if row.rarity == RARITY_SSR else DJ_CYAN) substitute False
                                    frame:
                                        style "dj_cell"
                                        xsize col_expected
                                        text row.expected_action font DJ_MONO_FONT size 20 color DJ_SOFT_ON_DARK substitute False
                                    frame:
                                        style "dj_cell"
                                        xsize col_actual
                                        text row.actual_action font DJ_MONO_FONT size 20 color actual_color substitute False
                                    frame:
                                        style "dj_cell"
                                        xsize col_status
                                        hbox:
                                            spacing 6
                                            text badge_icon font gui.name_text_font size 20 color badge_color substitute False
                                            text badge_token font DJ_MONO_FONT size 20 color badge_color substitute False

                ## Card da Mentora Reativa + Entregar (compartilhado pelo trio)
                use dj_mentor_card(session, active_lang)

        use dj_os_taskbar

    key "game_menu" action resolve_challenge_close_action("laptop_challenge", is_replay)

    ## Roda do mouse/PageUp não pode recriar a sessão e apagar o progresso (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
