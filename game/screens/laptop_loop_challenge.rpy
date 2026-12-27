## Tela do Notebook — Desafio 2 do Cap. 0 (e treino): laço `for` com acumulador (`sell_total(items)`).
## A IDE inteira vem de `dj_ide_window`; aqui ficam o rastro item por item e o total devolvido.
## 100% delegada ao `LoopSumSession` (game/engines/challenges/loop_sum/session.py).
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seção 3)

init python:
    from engines.data.datasets import RARITY_SSR
    from engines.screenplay.ui_labels import ENTERED_LABELS, ENTERED_NO, ENTERED_YES

    def format_entered_label(matched, is_stale, language):
        """Coluna "Entrou?": sim / não; vazio enquanto não rodou."""
        if is_stale or matched is None:
            return ""
        return ENTERED_LABELS[ENTERED_YES if matched else ENTERED_NO][language]

    def format_total_value(value, is_stale):
        """Total exibido no rastro; `—` quando a volta não rodou ou o código mudou."""
        if is_stale or value is None:
            return PENDING_MARK
        return str(value)

screen laptop_loop_challenge(challenge_id="ch00_loop_sum", is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = resume_or_create_session(None if dj_training_active else dj_active_session, challenge_id, is_replay)

    $ active_lang = get_active_language()
    on "show" action If(should_open_mission(challenge_id), true=Show("dj_mission_card", session=session, active_lang=active_lang))
    $ is_stale = session.has_untested_edits
    $ summary = session.total_summary()
    $ col_item, col_rarity, col_entered, col_expected, col_actual = DJ_LOOP_TABLE_COLUMNS

    key "game_menu" activate_sound DJ_SFX_CLICK action resolve_challenge_escape_action(session, "laptop_loop_challenge", is_replay)

    use dj_ide_window(session, active_lang, "laptop_loop_challenge", is_replay, _("▶ TESTAR LAÇO")):
        vbox:
            xfill True
            spacing 2
            use dj_terminal_header([
                (__("Item"), col_item, False),
                ("rarity", col_rarity, True),
                (__("Entrou?"), col_entered, False),
                (__("Esperado"), col_expected, False),
                (__("Obtido"), col_actual, False),
            ])
            for row_idx, row in enumerate(session.results.rows()):
                use dj_terminal_row(row, is_stale, row_idx * DJ_TRACE_ANIM_STAGGER, resolve_row_anim(session, row), session.attempts):
                    use dj_terminal_cell(row.item_name, col_item, DJ_IDE_TEXT)
                    use dj_terminal_cell(row.rarity, col_rarity, DJ_IDE_WARNING if row.rarity == RARITY_SSR else DJ_IDE_ACCENT)
                    use dj_terminal_cell(format_entered_label(row.matched, is_stale, active_lang), col_entered, DJ_IDE_SOFT, False)
                    use dj_terminal_cell(format_total_value(row.expected_total, False), col_expected, DJ_IDE_SOFT)
                    use dj_terminal_cell(format_total_value(row.actual_total, is_stale), col_actual, resolve_actual_color(row, is_stale))

            ## O teste que decide: total devolvido x esperado
            add Solid(DJ_IDE_BORDER) ysize 2
            use dj_terminal_row(summary, is_stale):
                use dj_terminal_cell(__("TOTAL DEVOLVIDO"), DJ_LOOP_TOTAL_LABEL_WIDTH, DJ_IDE_TEXT, False)
                use dj_terminal_cell(format_total_value(summary.expected, False), col_expected, DJ_IDE_SOFT)
                use dj_terminal_cell(format_total_value(summary.actual, is_stale), col_actual, resolve_actual_color(summary, is_stale))
