## Tela do Notebook — Desafio 3 do Cap. 0: consertar `count_ssr` e `sell_total` (clicar e escolher).
## A IDE inteira vem de `dj_ide_window`; aqui ficam os 6 testes agrupados por função.
## 100% delegada ao `FixFunctionsSession` (game/engines/challenges/fix_functions/session.py).
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seção 4)

screen laptop_debug_challenge(challenge_id="ch00_fix_functions", is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = resume_or_create_session(None if dj_training_active else dj_active_session, challenge_id, is_replay)

    $ active_lang = get_active_language()
    on "show" action If(should_open_mission(challenge_id), true=Show("dj_mission_card", session=session, active_lang=active_lang))
    $ is_stale = session.has_untested_edits
    $ col_input, col_expected, col_actual = DJ_DEBUG_TABLE_COLUMNS

    key "game_menu" action resolve_challenge_escape_action(session, "laptop_debug_challenge", is_replay)

    use dj_ide_window(session, active_lang, "laptop_debug_challenge", is_replay, _("▶ RODAR TESTES")):
        vbox:
            xfill True
            spacing 0
            use dj_terminal_header([
                (__("Entrada"), col_input, False),
                (__("Esperado"), col_expected, False),
                (__("Obtido"), col_actual, False),
            ])
            for group_idx, group in enumerate(session.test_groups(active_lang)):
                $ group_done = (not is_stale) and session.last_result is not None and group.passed == group.total
                side "l r":
                    xfill True
                    ysize 32
                    text group.function_signature font DJ_MONO_FONT size 19 color DJ_IDE_ACCENT yalign 0.5 substitute False
                    text "{}/{}{}".format(group.passed, group.total, " ✓" if group_done else "") font gui.name_text_font size 19 color (DJ_IDE_SUCCESS if group_done else DJ_IDE_SOFT) yalign 0.5 substitute False

                for case_idx, case in enumerate(group.cases):
                    use dj_terminal_row(case, is_stale, (group_idx * group.total + case_idx) * DJ_ROW_ANIM_STAGGER, resolve_row_anim(session, case), session.attempts):
                        use dj_terminal_cell(case.input_text, col_input, DJ_IDE_TEXT, False)
                        use dj_terminal_cell(case.expected_text, col_expected, DJ_IDE_SOFT)
                        use dj_terminal_cell(PENDING_MARK if is_stale else case.actual_text, col_actual, resolve_actual_color(case, is_stale))
