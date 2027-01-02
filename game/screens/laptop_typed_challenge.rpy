## Tela do Notebook — desafios de escrever um pedaço por linha (Cap. 1), digitando ou com blocos.
## A IDE inteira vem de `dj_ide_window`; aqui ficam "Esperado" e "Saiu" de cada teste e a frase do erro.
## 100% delegada à Session do desafio (game/engines/core/typed_editor.py).
## Spec: openspec/changes/add-typed-editor-prototype/proposal.md

init python:
    from engines.challenges.shared.named_function_engine import NamedFunctionSession
    from engines.core.typed_output import first_error, shown_actual, shown_expected
    from engines.screenplay.python_errors import describe_error


    def dj_bind_names(session, name, function_name):
        """O teste e os blocos usam o nome do crachá e, do 1.8 em diante, o da função que ele batizou."""
        session.set_player_name(name)
        if isinstance(session, NamedFunctionSession):
            session.set_function_name(function_name)
        return session

    def describe_first_error(rows, is_stale, language):
        """Frase do primeiro erro do Python, com o número da linha; None sem erro na tela."""
        error = first_error(rows, is_stale)
        if error is None:
            return None
        sentence = describe_error(error, language)
        if error.line_no is None:
            return sentence
        return __("Linha %(line_no)d: %(error)s") % {"line_no": error.line_no, "error": sentence}

screen laptop_typed_challenge(challenge_id, is_replay=False):
    modal True
    zorder DJ_ZORDER_LAPTOP_CHALLENGE

    default session = dj_bind_names(resume_or_create_session(None if dj_training_active else dj_active_session, challenge_id, is_replay), player_name, ch01_function_name)

    $ active_lang = get_active_language()
    on "show" action If(should_open_mission(challenge_id), true=Show("dj_mission_card", session=session, active_lang=active_lang))
    $ is_stale = session.has_untested_edits
    $ rows = session.results.rows()
    $ error_text = describe_first_error(rows, is_stale, active_lang)
    $ traceback_lines = session.traceback_lines()
    $ col_case, col_expected, col_actual = DJ_TYPED_TABLE_COLUMNS

    key "game_menu" activate_sound DJ_SFX_CLICK action resolve_challenge_escape_action(session, "laptop_typed_challenge", is_replay)

    use dj_ide_window(session, active_lang, "laptop_typed_challenge", is_replay, _("▶ TESTAR")):
        vbox:
            xfill True
            spacing 2
            use dj_terminal_header([
                (__("Teste"), col_case, False),
                (__("Esperado"), col_expected, False),
                (__("Saiu"), col_actual, False),
            ])
            for row_idx, row in enumerate(rows):
                use dj_terminal_row(row, is_stale, row_idx * DJ_TRACE_ANIM_STAGGER, resolve_row_anim(session, row), session.attempts):
                    use dj_terminal_cell(session.case_labels[row.case_id][active_lang], col_case, DJ_IDE_SOFT, False)
                    use dj_terminal_cell(shown_expected(row, is_stale), col_expected, DJ_IDE_SOFT)
                    use dj_terminal_cell(shown_actual(row, is_stale) or PENDING_MARK, col_actual, resolve_actual_color(row, is_stale))
            $ full_value = GetTooltip()
            if full_value:
                null height 8
                text escape_renpy_text(full_value) font DJ_CODE_FONT size DJ_TERMINAL_TEXT_SIZE color DJ_IDE_TEXT
            elif traceback_lines:
                null height 8
                for traceback_line in traceback_lines:
                    text escape_renpy_text(traceback_line) font DJ_CODE_FONT size 19 color DJ_IDE_ERROR
            elif error_text:
                null height 8
                text escape_renpy_text(error_text) font gui.name_text_font size 20 color DJ_IDE_ERROR
