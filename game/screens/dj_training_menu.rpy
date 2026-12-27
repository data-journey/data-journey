## Menu "Desafios" (modo treino) — aberto pelo menu principal com Show("dj_training_menu").
## Refaz desafios fora da história: grava o melhor Rank em persistent. Só os treinos extras pagam (até +2
## com a mentora do desafio), entregues 1 vez por save, só depois do Prólogo (G3A-D4).
## Lógica 100% em game/engines/progression/services/training.py (TrainingService); esta tela só lista e chama.

define DJ_ZORDER_TRAINING_MENU = 110
define DJ_TRAINING_MENU_WIDTH = 1320

init python:
    from engines.core.mentors import MENTOR_LIA, MENTOR_YARA
    from engines.progression.services.training import ENTRY_BEST_RANK, ENTRY_CHALLENGE_ID, ENTRY_MAX_POINTS, ENTRY_MENTOR_ID, ENTRY_POINTS_EARNED, ENTRY_TITLE

    TRAINING_MENTOR_COLORS = {MENTOR_YARA: DJ_PINK_DEEP, MENTOR_LIA: DJ_GOLD_DEEP}

    def resolve_training_mentor_color(mentor_id):
        """Cor do nome da mentora sobre papel claro (tons escuros para contraste AA)."""
        return TRAINING_MENTOR_COLORS.get(mentor_id, DJ_CYAN_DEEP)

screen dj_training_menu():
    modal True
    zorder DJ_ZORDER_TRAINING_MENU

    $ active_lang = get_active_language()
    $ is_unlocked = bool(persistent.dj_training_unlocked)
    $ col_title, col_mentor, col_rank, col_points = DJ_TRAINING_LIST_COLUMNS
    $ training_rows = DEFAULT_TRAINING.entries(dict(persistent.dj_training_mastery or {}), active_lang)

    add Solid(DJ_SCRIM_SOFT)

    frame:
        xalign 0.5
        yalign 0.5
        xsize DJ_TRAINING_MENU_WIDTH
        background dj_bordered_box(DJ_PAPER, DJ_INK, border=3)
        padding (48, 36)

        vbox:
            xfill True
            spacing 20

            side "l r":
                xfill True
                vbox:
                    spacing 6
                    text _("DESAFIOS • TREINO") font gui.name_text_font size 40 color DJ_INK
                    text _("Refaça desafios fora da história e suba de Rank.") size 22 color DJ_INK_MUTED
                textbutton _("Voltar") style "dj_btn_editorial" yalign 0.0 action Hide("dj_training_menu")

            text _("Cada treino extra dá até +2 pontos, 1 vez por save. Eles entram nos saves que já terminaram o Prólogo.") size 20 color DJ_CYAN_DEEP

            add Solid(DJ_PAPER_BORDER) ysize 2

            if not is_unlocked:
                frame:
                    xfill True
                    background dj_bordered_box(DJ_GOLD_PALE, DJ_GOLD_DEEP, border=2)
                    padding (24, 18)
                    text _("Termine o Prólogo para liberar os desafios de treino.") font gui.name_text_font size 24 color DJ_INK

            for row in training_rows:
                $ row_rank = row[ENTRY_BEST_RANK]
                $ row_mentor = row[ENTRY_MENTOR_ID]
                $ row_mentor_name = get_mentor_display_name(row_mentor)
                ## Os desafios da história já pagaram na história: aqui só o Rank muda.
                $ row_points = "+{}/+{}".format(row[ENTRY_POINTS_EARNED], row[ENTRY_MAX_POINTS]) if row[ENTRY_MAX_POINTS] else "—"
                frame:
                    xfill True
                    ysize 76
                    ## Branco, não DJ_PAPER_SHADE: o dourado do nome da Lia só passa em AA sobre fundo claro.
                    background dj_bordered_box(DJ_CARD, DJ_PAPER_BORDER, border=2)
                    padding (20, 10)

                    hbox:
                        yalign 0.5
                        spacing 20
                        frame:
                            style "dj_cell"
                            xsize col_title
                            yalign 0.5
                            text row[ENTRY_TITLE] font gui.name_text_font size 22 color DJ_INK substitute False
                        frame:
                            style "dj_cell"
                            xsize col_mentor
                            yalign 0.5
                            text _("com [row_mentor_name]") font gui.name_text_font size 21 color resolve_training_mentor_color(row_mentor)
                        frame:
                            xsize col_rank
                            yalign 0.5
                            background Solid(DJ_INK)
                            padding (8, 4)
                            if row_rank:
                                text _("RANK [row_rank]") font gui.name_text_font size 19 color get_rank_badge_color(row_rank) xalign 0.5
                            else:
                                text "—" font gui.name_text_font size 19 color DJ_LIGHT_TEXT xalign 0.5
                        frame:
                            style "dj_cell"
                            xsize col_points
                            yalign 0.5
                            text row_points font DJ_MONO_FONT size 21 color DJ_INK_MUTED substitute False
                        textbutton _("Jogar ►"):
                            style "dj_btn_primary_compact"
                            yalign 0.5
                            sensitive is_unlocked
                            alt __("Jogar o treino %(title)s, com %(mentor)s. Melhor Rank: %(rank)s") % {"title": row[ENTRY_TITLE], "mentor": row_mentor_name, "rank": row_rank or __("nenhum")}
                            action DJInvoke(renpy.call_in_new_context, "dj_training_run", row[ENTRY_CHALLENGE_ID])

            if dj_training_last_rank:
                text _("Último treino: RANK [dj_training_last_rank]") font gui.name_text_font size 22 color DJ_CYAN_DEEP

    key "game_menu" activate_sound DJ_SFX_CLICK action Hide("dj_training_menu")

    ## Roda do mouse/PageUp não pode voltar a história por baixo desta tela (GAP-A2).
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
