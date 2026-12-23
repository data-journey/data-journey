## Tela do Notebook do Estagiário (Desafios Interativos — Cap. 0: Blocos Visuais)
## 100% delegada ao controller `BackpackFilterSession` em game/engines/backpack_filter_engine.py.
## Usa zorder fixo 115 (acima de HUD 50 e quick_menu 100; abaixo de Caderno 120 e Guia Mangá 130).
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

define DJ_ZORDER_LAPTOP_CHALLENGE = 115

init python:
    from engines.backpack_filter_engine import (
        BackpackFilterSession,
        KEYWORD_ELSE,
        ROW_ANIM_FAIL,
        ROW_ANIM_NONE,
        ROW_ANIM_PASS,
        ROW_ANIM_SSR_TRASH,
        STATUS_FAIL,
        STATUS_PASS,
    )
    from engines.datasets import RARITY_SSR

    DJ_ROW_ANIM_STAGGER = 0.05

    def resolve_row_transform(row_anim, row_delay, run_id):
        """Mapeia o tag de feedback do motor para o transform ATL correspondente (G1)."""
        if row_anim == ROW_ANIM_SSR_TRASH:
            return dj_row_ssr_trash(row_delay, run_id)
        if row_anim == ROW_ANIM_PASS:
            return dj_row_pass(row_delay, run_id)
        if row_anim == ROW_ANIM_FAIL:
            return dj_row_fail(row_delay, run_id)
        return dj_row_static

    def format_hint_button_label(session):
        """Retorna rótulo honesto indicando próximo nível de dica e impacto no Rank B."""
        if session.max_hint_tier == 0:
            return _("Dica 1/3")
        if session.max_hint_tier == 1:
            return _("Dica 2/3")
        if session.max_hint_tier == 2:
            return _("Dica 3/3 (Rank B)")
        return _("Rever Dica 3/3")

    def format_status_badge(status):
        """Retorna par (texto_acessivel, cor) combinando símbolo + cor para daltonismo."""
        if status == STATUS_PASS:
            return ("✓ PASS", DJ_PASS)
        if status == STATUS_FAIL:
            return ("✗ FAIL", DJ_FAIL)
        return ("• PENDING", DJ_MUTED_ON_DARK)

    def complete_replay_challenge(session):
        """Aplica pontuação anti-farm no modo replay e fecha apenas a sobreposição (nunca Return)."""
        if not session.can_complete:
            return
        payload = session.build_completion_payload()
        record_challenge_completion(
            payload["challenge_id"],
            session.engine.definition.effective_reward_mentors,
            payload["max_hint_tier"],
        )
        renpy.hide_screen("laptop_challenge")

screen laptop_challenge(challenge_id="ch00_backpack_filter", is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = BackpackFilterSession(DEFAULT_REGISTRY.get(challenge_id), is_replay=is_replay)
    default confirm_reset = False

    $ active_lang = get_active_language()
    $ title_text = session.engine.get_title(active_lang)
    $ prompt_text = session.engine.get_prompt(active_lang)
    $ preview_rows = session.preview_rows()
    $ mentor_id, mentor_expr, mentor_msg = session.active_mentor_panel(active_lang)
    $ mentor_name = MENTOR_DISPLAY_NAMES.get(mentor_id, mentor_id.title())
    $ portrait_tag = "{} {}".format(mentor_id, mentor_expr)
    $ should_shake = session.should_shake_mentor and (not persistent.reduce_motion)

    add Solid(DJ_DARK_BG)

    vbox:
        xpos 36
        ypos 24
        xsize 1848
        ysize 1032
        spacing 16

        ## Barra Superior do Notebook
        frame:
            xfill True
            background Solid(DJ_INK)
            padding (24, 16)

            vbox:
                spacing 10
                xfill True

                side "l r":
                    xfill True
                    yalign 0.5

                    hbox:
                        spacing 14
                        yalign 0.5
                        frame:
                            background Solid(DJ_CYAN)
                            padding (12, 6)
                            text _("NOTEBOOK") font gui.name_text_font size 20 color DJ_INK
                        text title_text font gui.name_text_font size 28 color DJ_LIGHT_TEXT yalign 0.5 substitute False

                    hbox:
                        yalign 0.5
                        spacing 12

                        textbutton _("Caderno"):
                            style "dj_action_button"
                            text_size 22
                            action Show("notebook_glossary", initial_tab=DJ_TAB_CONCEPTS, in_challenge=True)

                        textbutton format_hint_button_label(session):
                            style "dj_action_button"
                            text_size 22
                            action DJInvoke(session.request_hint, active_lang)

                        ## Resetar pede confirmação na própria barra; cancelar mantém o rascunho (GAP-E1).
                        if confirm_reset:
                            textbutton _("Apagar regras?"):
                                style "dj_action_button"
                                text_size 22
                                action [DJInvoke(session.reset_rules), SetScreenVariable("confirm_reset", False)]
                            textbutton _("Cancelar"):
                                style "dj_action_button"
                                text_size 22
                                action SetScreenVariable("confirm_reset", False)
                        else:
                            textbutton _("Resetar"):
                                style "dj_action_button"
                                text_size 22
                                action SetScreenVariable("confirm_reset", True)

                        if is_replay:
                            textbutton _("Fechar Replay ✕"):
                                style "dj_action_button"
                                text_size 22
                                action Hide("laptop_challenge")

                text prompt_text size 22 color DJ_SOFT_ON_DARK substitute False

        ## Corpo Dividido: Esquerda (Regras) | Direita (Tabela + Mentora)
        hbox:
            xfill True
            yfill True
            spacing 20

            ## COLUNA ESQUERDA — Montador Visual de Regras IF/ELIF/ELSE
            frame:
                xsize 850
                yfill True
                background Solid(DJ_DARK_SURFACE)
                padding (24, 22)

                vbox:
                    xfill True
                    yfill True
                    spacing 18

                    side "l r":
                        xfill True
                        text _("REGRAS DO FILTRO (DE CIMA PARA BAIXO)") font gui.name_text_font size 22 color DJ_GOLD
                        text _("Tentativas: [session.attempts]") size 20 color DJ_MUTED_ON_DARK

                    for idx, rule in enumerate(session.rules):
                        $ slot_num = idx + 1
                        $ kw = session.rule_keyword(idx)
                        frame:
                            xfill True
                            background Solid(DJ_DARK_BG)
                            padding (18, 16)

                            vbox:
                                spacing 12
                                xfill True

                                ## Linha 1: Palavra-chave + Ordem ▲ ▼
                                side "l r":
                                    xfill True
                                    yalign 0.5

                                    frame:
                                        background Solid(DJ_PINK if kw == KEYWORD_ELSE else DJ_CYAN)
                                        padding (12, 4)
                                        text "[slot_num]. [kw]" font DJ_MONO_FONT size 22 color DJ_INK

                                    hbox:
                                        spacing 8
                                        textbutton "▲":
                                            style "dj_action_button"
                                            text_size 20
                                            sensitive (idx > 0)
                                            action DJInvoke(session.move_up, idx)
                                        textbutton "▼":
                                            style "dj_action_button"
                                            text_size 20
                                            sensitive (idx < len(session.rules) - 1)
                                            action DJInvoke(session.move_down, idx)

                                ## Linha 2: Condição ◀ [cond] ▶
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    spacing 10

                                    text _("Condição:") size 20 color DJ_MUTED_ON_DARK xsize 110 yalign 0.5
                                    textbutton "◀":
                                        style "dj_action_button"
                                        text_size 20
                                        action DJInvoke(session.cycle_condition, idx, -1)
                                    frame:
                                        xfill True
                                        background Solid(DJ_DARK_SURFACE)
                                        padding (14, 10)
                                        text rule["condition"] font DJ_MONO_FONT size 22 color DJ_LIGHT_TEXT xalign 0.5 substitute False
                                    textbutton "▶":
                                        style "dj_action_button"
                                        text_size 20
                                        action DJInvoke(session.cycle_condition, idx, 1)

                                ## Linha 3: Ação ◀ [action] ▶
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    spacing 10

                                    text _("Ação:") size 20 color DJ_MUTED_ON_DARK xsize 110 yalign 0.5
                                    textbutton "◀":
                                        style "dj_action_button"
                                        text_size 20
                                        action DJInvoke(session.cycle_action, idx, -1)
                                    frame:
                                        xfill True
                                        background Solid(DJ_DARK_SURFACE)
                                        padding (14, 10)
                                        text rule["action"] font DJ_MONO_FONT size 22 color DJ_GOLD xalign 0.5 substitute False
                                    textbutton "▶":
                                        style "dj_action_button"
                                        text_size 20
                                        action DJInvoke(session.cycle_action, idx, 1)

                    null height 4

                    textbutton _("▶ TESTAR REGRAS"):
                        xfill True
                        background Solid(DJ_CYAN)
                        hover_background Solid(DJ_CYAN_HOVER)
                        padding (24, 18)
                        text_font gui.name_text_font
                        text_size 28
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
                    ysize 490
                    background Solid(DJ_DARK_SURFACE)
                    padding (24, 20)

                    vbox:
                        xfill True
                        spacing 12

                        $ total_rows = len(preview_rows)
                        side "l r":
                            xfill True
                            hbox:
                                spacing 10
                                ## Texto traduzível na fonte principal: a mono não tem kana/kanji (GAP-A3).
                                text _("TESTE EM TEMPO REAL •") font gui.name_text_font size 22 color DJ_CYAN
                                text "TABLE: items" font DJ_MONO_FONT size 22 color DJ_CYAN
                            text "[session.passed_count]/[total_rows] PASS" font DJ_MONO_FONT size 22 color (DJ_PASS if session.can_complete else DJ_GOLD)

                        ## Cabeçalho da tabela
                        hbox:
                            xfill True
                            spacing 10
                            text _("Item") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 290
                            text "rarity" font DJ_MONO_FONT size 20 color DJ_MUTED_ON_DARK xsize 90
                            text _("Esperado") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 145
                            text _("Saída") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 145
                            text _("Status") font gui.name_text_font size 20 color DJ_MUTED_ON_DARK xsize 150

                        add Solid(DJ_DARK_BORDER) ysize 2

                        for row_idx, row in enumerate(preview_rows):
                            $ badge_text, badge_color = format_status_badge(row["status"])
                            $ row_anim = session.row_feedback_anim(row) if (not persistent.reduce_motion) else ROW_ANIM_NONE
                            $ row_tf = resolve_row_transform(row_anim, row_idx * DJ_ROW_ANIM_STAGGER, session.attempts)
                            $ actual_color = DJ_FAIL if row_anim == ROW_ANIM_SSR_TRASH else DJ_LIGHT_TEXT
                            frame at row_tf:
                                xfill True
                                background Solid(DJ_DARK_BG)
                                padding (10, 10)
                                hbox:
                                    xfill True
                                    spacing 10
                                    text row["item_name"] font DJ_MONO_FONT size 20 color DJ_LIGHT_TEXT xsize 290 substitute False
                                    text row["rarity"] font DJ_MONO_FONT size 20 color (DJ_GOLD if row["rarity"] == RARITY_SSR else DJ_CYAN) xsize 90 substitute False
                                    text row["expected_action"] font DJ_MONO_FONT size 20 color DJ_SOFT_ON_DARK xsize 145 substitute False
                                    text row["actual_action"] font DJ_MONO_FONT size 20 color actual_color xsize 145 substitute False
                                    text badge_text font DJ_MONO_FONT size 20 color badge_color xsize 150 substitute False

                ## Card da Mentora Reativa + Botão Concluir
                frame:
                    xfill True
                    yfill True
                    background Solid(DJ_INK)
                    padding (24, 20)

                    hbox:
                        xfill True
                        yfill True
                        spacing 22

                        if should_shake:
                            frame at dj_mentor_shake:
                                xsize 140
                                ysize 210
                                background Solid(DJ_DARK_SURFACE)
                                padding (8, 8)
                                add portrait_tag at dj_mini_portrait xalign 0.5 yalign 0.5
                        else:
                            frame:
                                xsize 140
                                ysize 210
                                background Solid(DJ_DARK_SURFACE)
                                padding (8, 8)
                                add portrait_tag at dj_mini_portrait xalign 0.5 yalign 0.5

                        ## `fixed` permite ancorar a linha do Concluir no rodapé (GAP-B1).
                        fixed:
                            xfill True
                            yfill True

                            vbox:
                                xfill True
                                spacing 12

                                side "l r":
                                    xfill True
                                    text mentor_name font gui.name_text_font size 28 color DJ_GOLD substitute False
                                    if session.showing_hint:
                                        text _("DICA [session.max_hint_tier]/3") font gui.name_text_font size 22 color DJ_CYAN
                                    else:
                                        null

                                text mentor_msg size 24 color DJ_LIGHT_TEXT substitute False

                            side "l r":
                                xfill True
                                yalign 1.0

                                if session.can_complete:
                                    text _("Maestria atual: RANK [session.last_result.mastery_rank]") font gui.name_text_font size 22 color DJ_PASS yalign 0.5
                                else:
                                    null

                                if is_replay:
                                    textbutton _("Concluir Replay ✓"):
                                        background Solid(DJ_PASS)
                                        insensitive_background Solid(DJ_DARK_BORDER)
                                        padding (26, 14)
                                        text_font gui.name_text_font
                                        text_size 24
                                        text_color DJ_INK
                                        text_insensitive_color DJ_MUTED_ON_DARK
                                        sensitive session.can_complete
                                        action DJInvoke(complete_replay_challenge, session)
                                else:
                                    textbutton _("Concluir ✓"):
                                        background Solid(DJ_PASS)
                                        insensitive_background Solid(DJ_DARK_BORDER)
                                        padding (26, 14)
                                        text_font gui.name_text_font
                                        text_size 24
                                        text_color DJ_INK
                                        text_insensitive_color DJ_MUTED_ON_DARK
                                        sensitive session.can_complete
                                        action Return(session.build_completion_payload() if session.can_complete else None)

    if is_replay:
        key "K_ESCAPE" action Hide("laptop_challenge")

    ## Roda do mouse/PageUp não pode recriar a sessão e apagar o progresso (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
