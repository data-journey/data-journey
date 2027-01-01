## Helpers compartilhados pelas 3 telas de desafio do Notebook (Cap. 0 em diante).
## Só mapeiam estado do motor → cor/moldura/transform; nenhuma regra de jogo mora aqui.
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seção 1.1)

define DJ_ZORDER_LAPTOP_CHALLENGE = 115
## Sair do treino sem concluir. Não use Return(None): o Ren'Py devolve True, e o treino contaria como Rank S.
define DJ_TRAINING_LEFT = False

init python:
    from engines.challenges.shared.code_display import CodeColors, code_spans, escape_renpy_text, highlight_code_line, inline_code_markup
    from engines.core.contracts import MAX_HINT_TIER, NO_HINT, PENDING_MARK, ROW_ANIM_FAIL, ROW_ANIM_NONE, ROW_ANIM_PASS, ROW_ANIM_SSR_TRASH, STATUS_FAIL, STATUS_PASS, STATUS_SKIPPED
    from engines.core.exit_route import ExitRoute, needs_exit_confirmation, resolve_exit_route
    from engines.core.mentor_panel import PANEL_TONE_ERROR, PANEL_TONE_HINT, PANEL_TONE_PASS, PANEL_TONE_STALE
    from engines.core.mentors import MENTOR_YARA, SCAFFOLD_HINT_TIER

    from engines.registry import FILE_BESIDE, FILE_DONE, FILE_OPEN, FILE_UPCOMING, list_project_files

    DJ_CODE_COLORS = CodeColors(keyword=DJ_IDE_KEYWORD, string=DJ_IDE_STRING, function=DJ_IDE_FUNCTION, number=DJ_IDE_NUMBER, comment=DJ_IDE_MUTED)
    DJ_ROW_ANIM_STAGGER = 0.05
    DJ_TRACE_ANIM_STAGGER = 0.12

    def resolve_row_transform(row_anim, row_delay, run_id):
        """Mapeia o tag de feedback do motor para o transform ATL correspondente (G1)."""
        if row_anim == ROW_ANIM_SSR_TRASH:
            return dj_row_ssr_trash(row_delay, run_id)
        if row_anim == ROW_ANIM_PASS:
            return dj_row_pass(row_delay, run_id)
        if row_anim == ROW_ANIM_FAIL:
            return dj_row_fail(row_delay, run_id)
        return dj_row_static

    def resolve_row_anim(session, row):
        """Tag de animação da linha logo após o teste; nenhuma com "Reduzir movimento"."""
        return ROW_ANIM_NONE if persistent.reduce_motion else session.results.row_anim(row)

    def resolve_terminal_row_background(row, is_stale):
        """Terminal é texto puro; só a SSR vendida ganha fundo vermelho (G1)."""
        is_ssr_sold = getattr(row, "fail_anim", ROW_ANIM_NONE) == ROW_ANIM_SSR_TRASH
        if is_ssr_sold and row.status == STATUS_FAIL and not is_stale:
            return Solid(DJ_IDE_ERROR_BG)
        return None

    def resolve_actual_color(row, is_stale):
        """Cor do valor obtido: apagada sem resultado, vermelha no erro."""
        if is_stale or row.status == STATUS_SKIPPED:
            return DJ_IDE_MUTED
        return DJ_IDE_ERROR if row.status == STATUS_FAIL else DJ_IDE_TEXT

    ## Marca e cor de cada arquivo no painel do projeto (`engines.registry.ProjectFile`)
    DJ_PROJECT_FILE_LOOKS = {
        FILE_DONE: ("✓", DJ_IDE_SUCCESS),
        FILE_OPEN: ("●", DJ_IDE_TEXT),
        FILE_UPCOMING: ("", DJ_IDE_MUTED),
        FILE_BESIDE: ("", DJ_IDE_MUTED),
    }
    DJ_MENTOR_TONE_COLORS = {
        PANEL_TONE_ERROR: DJ_IDE_ERROR,
        PANEL_TONE_HINT: DJ_IDE_ACCENT,
        PANEL_TONE_PASS: DJ_IDE_SUCCESS,
        PANEL_TONE_STALE: DJ_IDE_WARNING,
    }

    def resolve_mentor_tone_color(tone):
        """Cor da moldura do retrato: erro, dica, acerto ou edição pendente."""
        return DJ_MENTOR_TONE_COLORS.get(tone, DJ_IDE_BORDER)

    def resolve_mentor_name_color(mentor_id):
        """Rosa para a Yara, dourado para a Lia (mesma regra da tela 1)."""
        return DJ_PINK if mentor_id == MENTOR_YARA else DJ_GOLD

    def resolve_challenge_close_action(session, screen_name, is_replay):
        """Fecha o replay ou sai do treino (confirma se há algo a perder); na história, abre o menu do jogo."""
        route = resolve_exit_route(is_replay, dj_training_active)
        leave_action = {
            ExitRoute.CLOSE_REPLAY: Hide(screen_name),
            ExitRoute.LEAVE_TRAINING: Return(DJ_TRAINING_LEFT),
            ExitRoute.OPEN_GAME_MENU: DJ_OPEN_GAME_MENU,
        }[route]
        if not needs_exit_confirmation(route, session.has_progress):
            return leave_action
        return Confirm(_("Sair sem entregar? O que você fez neste desafio será perdido."), leave_action)

    def resolve_challenge_escape_action(session, screen_name, is_replay):
        """Esc / clique direito: fecha primeiro o seletor de versões; só depois age sobre a tela."""
        if session.open_line_id is not None:
            return DJInvoke(session.close_line_picker)
        return resolve_challenge_close_action(session, screen_name, is_replay)

    def format_hint_button_label(session):
        """Retorna rótulo honesto indicando próximo nível de dica e impacto no Rank B."""
        numbers = {"tier": min(session.max_hint_tier + 1, MAX_HINT_TIER), "total": MAX_HINT_TIER}
        if session.max_hint_tier == MAX_HINT_TIER:
            return __("Rever Dica %(tier)d/%(total)d") % numbers
        if numbers["tier"] == MAX_HINT_TIER:
            return __("Dica %(tier)d/%(total)d (Rank B)") % numbers
        return __("Dica %(tier)d/%(total)d") % numbers

    def dj_announce_result(session, language):
        """Leitor de tela: o foco continua em TESTAR, então o placar e a reação precisam ser falados."""
        score = __("%(passed)d de %(total)d testes passaram.") % {"passed": session.results.passed_count, "total": session.results.case_count}
        reaction = escape_renpy_text(session.mentor_panel.content(language)[2])
        renpy.display.tts.speak(score + " " + reaction, translate=False)

    def format_status_parts(status, is_stale):
        """Retorna tripla (símbolo_MPLUS, token_EN_mono, cor) combinando ícone + cor."""
        if is_stale:
            return ("•", "PENDING", DJ_IDE_MUTED)
        if status == STATUS_PASS:
            return ("✓", "PASS", DJ_IDE_SUCCESS)
        if status == STATUS_FAIL:
            return ("✗", "FAIL", DJ_IDE_ERROR)
        if status == STATUS_SKIPPED:
            return ("–", "SKIPPED", DJ_IDE_MUTED)
        return ("•", "PENDING", DJ_IDE_MUTED)

    def dj_code_markup(code_line):
        """Linha de código escapada para Ren'Py e colorida como no editor."""
        return highlight_code_line(code_line, DJ_CODE_COLORS)

    def dj_message_markup(message):
        """Fala/enunciado escapado para Ren'Py; trechos `assim` viram fonte mono."""
        return inline_code_markup(message, DJ_MONO_FONT)

    def dj_dialogue_filter(text):
        """Falas e escolhas da história: trechos `assim` também viram fonte mono, sem as crases."""
        return code_spans(text, DJ_MONO_FONT)

    config.say_menu_text_filter = dj_dialogue_filter
