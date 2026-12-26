## Tela do Notebook — Desafio 1 do Cap. 0 (e treino): filtro IF/ELIF/ELSE em Python.
## A IDE inteira vem de `dj_ide_window`; aqui ficam só as colunas do terminal.
## 100% delegada ao `BackpackFilterSession` (game/engines/challenges/backpack_filter/session.py).
## Usa zorder fixo 115 (acima de HUD 50 e chapter_end_card 105; abaixo de Caderno 120 e Guia Mangá 130).
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

init python:
    from engines.data.datasets import RARITY_SSR

screen laptop_challenge(challenge_id="ch00_backpack_filter", is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = resume_or_create_session(None if dj_training_active else dj_active_session, challenge_id, is_replay)

    $ active_lang = get_active_language()
    on "show" action If(should_open_mission(challenge_id), true=Show("dj_mission_card", session=session, active_lang=active_lang))
    $ is_stale = session.has_untested_edits
    $ col_item, col_rarity, col_expected, col_actual = DJ_FILTER_TABLE_COLUMNS
    $ order_warning = _("✗ ORDEM INVÁLIDA (ELSE VAI NO FIM)") if session.has_structural_order_error else None

    key "game_menu" activate_sound DJ_SFX_CLICK action resolve_challenge_escape_action(session, "laptop_challenge", is_replay)

    use dj_ide_window(session, active_lang, "laptop_challenge", is_replay, _("▶ TESTAR REGRAS"), order_warning):
        vbox:
            xfill True
            spacing 2
            use dj_terminal_header([
                (__("Item"), col_item, False),
                ("rarity", col_rarity, True),
                (__("Esperado"), col_expected, False),
                (__("Obtido"), col_actual, False),
            ])
            for row_idx, row in enumerate(session.results.rows()):
                use dj_terminal_row(row, is_stale, row_idx * DJ_ROW_ANIM_STAGGER, resolve_row_anim(session, row), session.attempts):
                    use dj_terminal_cell(row.item_name, col_item, DJ_IDE_TEXT)
                    use dj_terminal_cell(row.rarity, col_rarity, DJ_IDE_WARNING if row.rarity == RARITY_SSR else DJ_IDE_ACCENT)
                    use dj_terminal_cell(row.expected_action, col_expected, DJ_IDE_SOFT)
                    use dj_terminal_cell(PENDING_MARK if is_stale else row.actual_action, col_actual, resolve_actual_color(row, is_stale))
