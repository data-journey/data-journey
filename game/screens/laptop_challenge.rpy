## Tela do Notebook do Estagiário (Desafios Interativos — Cap. 0: Blocos Visuais)
## Modo IDE Escuro (#161B26 / #1E2636) com hierarquia clara de CTAs, cores semânticas,
## sinalização de estado `_dirty`, faixas de status por linha e acessibilidade `alt`.
## 100% delegada ao controller `BackpackFilterSession` em game/engines/challenges/backpack_filter/session.py.
## Barra superior e card da mentora vêm de dj_challenge_header / dj_mentor_card (via `use`).
## Usa zorder fixo 115 (acima de HUD 50 e chapter_end_card 105; abaixo de Caderno 120 e Guia Mangá 130).
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

init python:
    from engines.challenges.backpack_filter.rules import KEYWORD_ELSE, RULE_ACTION, RULE_CONDITION
    from engines.challenges.backpack_filter.session import BackpackFilterSession
    from engines.data.datasets import ACTION_KEEP, ACTION_LOCK_SSR, RARITY_SSR

    def resolve_row_background(row, is_stale):
        """Moldura por status; a SSR vendida ganha o destaque vermelho forte (G1)."""
        is_ssr_sold = row.fail_anim == ROW_ANIM_SSR_TRASH
        if not is_stale and row.status == STATUS_FAIL and is_ssr_sold:
            return dj_accent_box(DJ_ROW_SSR_BG, DJ_FAIL, DJ_FAIL, border=2, accent_width=6)
        return resolve_status_row_background(row.status, is_stale)

    def resolve_action_color(action_token):
        """Aplica cor semântica às ações do filtro sem diluir o ouro SSR."""
        if action_token == ACTION_LOCK_SSR:
            return DJ_GOLD
        if action_token == ACTION_KEEP:
            return DJ_CYAN
        return DJ_SOFT_ON_DARK

screen laptop_challenge(challenge_id="ch00_backpack_filter", is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = BackpackFilterSession(DEFAULT_REGISTRY.get(challenge_id), is_replay=is_replay)

    $ active_lang = get_active_language()
    on "show" action If(should_open_mission(challenge_id), true=Show("dj_mission_card", session=session, active_lang=active_lang))
    $ preview_rows = session.results.rows()

    add Solid(DJ_DARK_BG)

    vbox:
        xpos 36
        ypos 24
        xsize 1848
        ysize 1032
        spacing 16

        ## Barra Superior compartilhada (indicador do trio, Dica, Resetar, Fechar ✕)
        use dj_challenge_header(session, active_lang, "laptop_challenge", is_replay, _("Resetar"), _("Apagar regras?"), _("Resetar regras do filtro"))

        ## Corpo Dividido: Esquerda (Regras) | Direita (Tabela + Mentora)
        hbox:
            xfill True
            yfill True
            spacing 20

            ## COLUNA ESQUERDA — Montador Visual de Regras IF/ELIF/ELSE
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
                        text _("REGRAS DO FILTRO (DE CIMA PARA BAIXO)") font gui.name_text_font size 21 color DJ_SOFT_ON_DARK
                        text _("Tentativas: [session.attempts]") size 20 color DJ_MUTED_ON_DARK

                    for idx, rule in enumerate(session.rules):
                        $ slot_num = idx + 1
                        $ kw = session.rule_keyword(idx)
                        $ is_misplaced = session.is_misplaced_else_slot(idx)
                        $ slot_bg = dj_bordered_box(DJ_ROW_FAIL_BG, DJ_FAIL, border=2) if is_misplaced else dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, border=1)
                        $ kw_bg = Solid(DJ_DANGER_BG) if is_misplaced else dj_bordered_box(DJ_DARK_SURFACE, (DJ_PINK if kw == KEYWORD_ELSE else DJ_CYAN), border=1)
                        $ kw_color = DJ_LIGHT_TEXT if is_misplaced else (DJ_PINK if kw == KEYWORD_ELSE else DJ_CYAN)
                        frame:
                            xfill True
                            background slot_bg
                            padding (18, 12)

                            vbox:
                                spacing 9
                                xfill True

                                ## Linha 1: Palavra-chave contida + Ordem ▲ ▼
                                side "l r":
                                    xfill True
                                    yalign 0.5

                                    hbox:
                                        spacing 12
                                        yalign 0.5
                                        frame:
                                            background kw_bg
                                            padding (12, 5)
                                            text "[slot_num]. [kw]" font DJ_MONO_FONT size 21 color kw_color
                                        if is_misplaced:
                                            text _("✗ Mova para o final") font gui.name_text_font size 19 color DJ_FAIL yalign 0.5

                                    hbox:
                                        spacing 8
                                        textbutton "▲":
                                            style "dj_btn_step"
                                            alt _("Mover regra para cima")
                                            sensitive (idx > 0)
                                            action DJInvoke(session.move_up, idx)
                                        textbutton "▼":
                                            style "dj_btn_step"
                                            alt _("Mover regra para baixo")
                                            sensitive (idx < len(session.rules) - 1)
                                            action DJInvoke(session.move_down, idx)

                                ## Linha 2: Condição ◀ [cond] ▶ (larguras fixas somam 770px exatos)
                                hbox:
                                    yalign 0.5
                                    spacing 10

                                    frame:
                                        xsize 112
                                        background None
                                        padding (0, 0)
                                        yalign 0.5
                                        text _("Condição:") size 20 color DJ_MUTED_ON_DARK
                                    textbutton "◀":
                                        style "dj_btn_step"
                                        alt _("Condição anterior")
                                        action DJInvoke(session.cycle_condition, idx, -1)
                                    frame:
                                        xsize 524
                                        background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=1)
                                        padding (14, 10)
                                        text rule[RULE_CONDITION] font DJ_MONO_FONT size 22 color DJ_LIGHT_TEXT xalign 0.5 substitute False
                                    textbutton "▶":
                                        style "dj_btn_step"
                                        alt _("Próxima condição")
                                        action DJInvoke(session.cycle_condition, idx, 1)

                                ## Linha 3: Ação ◀ [action] ▶ (alinhado no pixel com Condição)
                                hbox:
                                    yalign 0.5
                                    spacing 10

                                    frame:
                                        xsize 112
                                        background None
                                        padding (0, 0)
                                        yalign 0.5
                                        text _("Ação:") size 20 color DJ_MUTED_ON_DARK
                                    textbutton "◀":
                                        style "dj_btn_step"
                                        alt _("Ação anterior")
                                        action DJInvoke(session.cycle_action, idx, -1)
                                    frame:
                                        xsize 524
                                        background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=1)
                                        padding (14, 10)
                                        text rule[RULE_ACTION] font DJ_MONO_FONT size 22 color resolve_action_color(rule[RULE_ACTION]) xalign 0.5 substitute False
                                    textbutton "▶":
                                        style "dj_btn_step"
                                        alt _("Próxima ação")
                                        action DJInvoke(session.cycle_action, idx, 1)

                    ## Único CTA sólido de alta energia da coluna esquerda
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

            ## COLUNA DIREITA — Prévia de 5 Itens + Mentora Reativa
            vbox:
                xfill True
                yfill True
                spacing 18

                ## Tabela em Tempo Real
                frame:
                    xfill True
                    ysize 494
                    background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=2)
                    padding (24, 20)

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
                                text _("TESTE EM TEMPO REAL •") font gui.name_text_font size 21 color DJ_CYAN
                                text "TABLE: items" font DJ_MONO_FONT size 21 color DJ_MUTED_ON_DARK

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
                                text _("[session.results.passed_count]/[total_rows] passaram") font DJ_MONO_FONT size 21 color (DJ_PASS if session.can_complete else DJ_SOFT_ON_DARK)

                        ## Cabeçalho da tabela (células de largura fixa: 296 | 90 | 144 | 144 | 170)
                        frame:
                            xfill True
                            background None
                            padding (18, 0, 12, 0)
                            hbox:
                                spacing 10
                                frame:
                                    xsize 296
                                    background None
                                    padding (0, 0)
                                    text _("Item") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    xsize 90
                                    background None
                                    padding (0, 0)
                                    text "rarity" font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    xsize 144
                                    background None
                                    padding (0, 0)
                                    text _("Esperado") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    xsize 144
                                    background None
                                    padding (0, 0)
                                    text _("Saída") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK
                                frame:
                                    xsize 170
                                    background None
                                    padding (0, 0)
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
                                        xsize 296
                                        background None
                                        padding (0, 0)
                                        text row.item_name font DJ_MONO_FONT size 20 color DJ_LIGHT_TEXT substitute False
                                    frame:
                                        xsize 90
                                        background None
                                        padding (0, 0)
                                        text row.rarity font DJ_MONO_FONT size 20 color (DJ_GOLD if row.rarity == RARITY_SSR else DJ_CYAN) substitute False
                                    frame:
                                        xsize 144
                                        background None
                                        padding (0, 0)
                                        text row.expected_action font DJ_MONO_FONT size 20 color DJ_SOFT_ON_DARK substitute False
                                    frame:
                                        xsize 144
                                        background None
                                        padding (0, 0)
                                        text row.actual_action font DJ_MONO_FONT size 20 color actual_color substitute False
                                    frame:
                                        xsize 170
                                        background None
                                        padding (0, 0)
                                        hbox:
                                            spacing 6
                                            text badge_icon font gui.name_text_font size 20 color badge_color substitute False
                                            text badge_token font DJ_MONO_FONT size 20 color badge_color substitute False

                ## Card da Mentora Reativa + Entregar (compartilhado pelo trio)
                use dj_mentor_card(session, active_lang)

    if is_replay:
        key "K_ESCAPE" action Hide("laptop_challenge")

    ## Roda do mouse/PageUp não pode recriar a sessão e apagar o progresso (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
