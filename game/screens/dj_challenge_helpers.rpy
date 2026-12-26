## Helpers compartilhados pelas 3 telas de desafio do Notebook (Cap. 0 em diante).
## Só mapeiam estado do motor → cor/moldura/transform; nenhuma regra de jogo mora aqui.
## Spec: openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/ui-wireframes.md (seção 1.1)

define DJ_ZORDER_LAPTOP_CHALLENGE = 115
## Sair do treino sem concluir. Não use Return(None): o Ren'Py devolve True, e o treino contaria como Rank S.
define DJ_TRAINING_LEFT = False

init python:
    from engines.challenges.shared.code_display import highlight_code_line, inline_code_markup
    from engines.core.contracts import MIN_HINT_TIER, NO_HINT, ROW_ANIM_FAIL, ROW_ANIM_NONE, ROW_ANIM_PASS, ROW_ANIM_SSR_TRASH, STATUS_FAIL, STATUS_PASS, STATUS_SKIPPED
    from engines.core.mentor_panel import PANEL_TONE_ERROR, PANEL_TONE_HINT, PANEL_TONE_PASS, PANEL_TONE_STALE
    from engines.core.mentors import MENTOR_YARA, SCAFFOLD_HINT_TIER

    DJ_ROW_ANIM_STAGGER = 0.05
    DJ_TRACE_ANIM_STAGGER = 0.12
    DJ_TRIO_DASH_SIZE = (28, 8)

    DJ_TABLE_ROW_HEIGHT = 44
    DJ_TABLE_ROW_HEIGHT_COMPACT = 36
    DJ_TABLE_COMPACT_FROM_ROWS = 6

    def resolve_table_row_height(row_count):
        """Altura da linha da tabela de testes: compacta a partir de 6 itens, para caber no painel."""
        if row_count >= DJ_TABLE_COMPACT_FROM_ROWS:
            return DJ_TABLE_ROW_HEIGHT_COMPACT
        return DJ_TABLE_ROW_HEIGHT

    def resolve_row_transform(row_anim, row_delay, run_id):
        """Mapeia o tag de feedback do motor para o transform ATL correspondente (G1)."""
        if row_anim == ROW_ANIM_SSR_TRASH:
            return dj_row_ssr_trash(row_delay, run_id)
        if row_anim == ROW_ANIM_PASS:
            return dj_row_pass(row_delay, run_id)
        if row_anim == ROW_ANIM_FAIL:
            return dj_row_fail(row_delay, run_id)
        return dj_row_static

    def resolve_status_row_background(status, is_stale):
        """Moldura semântica (faixa lateral + tint) de uma linha de teste por status."""
        if is_stale:
            return dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, border=1)
        if status == STATUS_PASS:
            return dj_accent_box(DJ_ROW_PASS_BG, DJ_DARK_BORDER, DJ_PASS, border=1, accent_width=5)
        if status == STATUS_FAIL:
            return dj_accent_box(DJ_ROW_FAIL_BG, DJ_DARK_BORDER, DJ_FAIL, border=1, accent_width=5)
        return dj_bordered_box(DJ_DARK_BG, DJ_DARK_BORDER, border=1)

    def resolve_mentor_panel_background(tone):
        """Retorna moldura do card da mentora com faixa lateral coerente com o estado atual."""
        tone_accents = {
            PANEL_TONE_ERROR: DJ_FAIL,
            PANEL_TONE_HINT: DJ_CYAN,
            PANEL_TONE_PASS: DJ_PASS,
            PANEL_TONE_STALE: DJ_GOLD,
        }
        accent = tone_accents.get(tone, DJ_DARK_BORDER)
        return dj_accent_box(DJ_INK, DJ_DARK_BORDER, accent, border=2, accent_width=8)

    def resolve_mentor_name_color(mentor_id):
        """Rosa para a Yara, dourado para a Lia (mesma regra da tela 1)."""
        return DJ_PINK if mentor_id == MENTOR_YARA else DJ_GOLD

    def resolve_challenge_close_action(screen_name, is_replay):
        """Esc / clique direito num desafio: fecha o replay, sai do treino ou, na história, abre o menu do jogo."""
        if is_replay:
            return Hide(screen_name)
        if dj_training_active:
            return Return(DJ_TRAINING_LEFT)
        return DJ_OPEN_GAME_MENU

    def format_hint_button_label(session):
        """Retorna rótulo honesto indicando próximo nível de dica e impacto no Rank B."""
        if session.max_hint_tier == NO_HINT:
            return _("Dica 1/3")
        if session.max_hint_tier == MIN_HINT_TIER:
            return _("Dica 2/3")
        if session.max_hint_tier == SCAFFOLD_HINT_TIER:
            return _("Dica 3/3 (Rank B)")
        return _("Rever Dica 3/3")

    def format_status_parts(status, is_stale):
        """Retorna tripla (símbolo_MPLUS, token_EN_mono, cor) combinando ícone + cor."""
        if is_stale:
            return ("•", "PENDING", DJ_MUTED_ON_DARK)
        if status == STATUS_PASS:
            return ("✓", "PASS", DJ_PASS)
        if status == STATUS_FAIL:
            return ("✗", "FAIL", DJ_FAIL)
        if status == STATUS_SKIPPED:
            return ("✗", "SKIPPED", DJ_FAIL)
        return ("•", "PENDING", DJ_MUTED_ON_DARK)

    def format_trio_dash_colors(sequence_index, sequence_total):
        """Cores dos traços do indicador do trio: feitos verde, atual ciano, próximos borda."""
        colors = []
        for position in range(1, sequence_total + 1):
            if position < sequence_index:
                colors.append(DJ_PASS)
            elif position == sequence_index:
                colors.append(DJ_CYAN)
            else:
                colors.append(DJ_DARK_BORDER)
        return colors

    def dj_code_markup(code_line):
        """Linha de código escapada para Ren'Py, com palavras-chave em rosa e textos em dourado."""
        return highlight_code_line(code_line, DJ_PINK, DJ_GOLD)

    def dj_message_markup(message):
        """Fala/enunciado escapado para Ren'Py; trechos `assim` viram fonte mono."""
        return inline_code_markup(message, DJ_MONO_FONT)
