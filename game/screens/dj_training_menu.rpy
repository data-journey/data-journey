## Menu "Desafios" (modo treino) — aberto pelo menu principal com Show("dj_training_menu").
## Refaz desafios fora da história: grava o melhor Rank em persistent e paga até +2 com a mentora
## do desafio, entregues 1 vez por save quando o jogador continua ou começa um jogo.
## Lógica 100% em game/engines/training.py (TrainingService); esta tela só lista e chama.

define DJ_ZORDER_TRAINING_MENU = 110
define DJ_TRAINING_MENU_WIDTH = 1240

init python:
    from engines.item_code import MENTOR_LIA, MENTOR_YARA
    from engines.training import (
        ENTRY_BEST_RANK,
        ENTRY_CHALLENGE_ID,
        ENTRY_MAX_POINTS,
        ENTRY_MENTOR_ID,
        ENTRY_POINTS_EARNED,
        ENTRY_TITLE,
    )

    TRAINING_MENTOR_COLORS = {MENTOR_YARA: DJ_PINK_DEEP, MENTOR_LIA: DJ_GOLD_DEEP}

    def resolve_training_mentor_color(mentor_id):
        """Cor do nome da mentora sobre papel claro (tons escuros para contraste AA)."""
        return TRAINING_MENTOR_COLORS.get(mentor_id, DJ_CYAN_DEEP)

screen dj_training_menu():
    modal True
    zorder DJ_ZORDER_TRAINING_MENU

    $ active_lang = get_active_language()
    $ is_unlocked = bool(persistent.dj_training_unlocked)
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
                    text _("Refaça desafios fora da história e ganhe pontos com a mentora de cada um.") size 22 color DJ_INK_MUTED
                textbutton _("Voltar") style "dj_btn_editorial" yalign 0.0 action Hide("dj_training_menu")

            text _("Cada desafio dá até +2 pontos, 1 vez por save. Eles entram quando você continua ou começa um jogo.") size 20 color DJ_CYAN_DEEP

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
                $ row_mentor_name = MENTOR_DISPLAY_NAMES.get(row_mentor, row_mentor.title())
                $ row_points = "+{}/+{}".format(row[ENTRY_POINTS_EARNED], row[ENTRY_MAX_POINTS])
                frame:
                    xfill True
                    ysize 76
                    background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=1)
                    padding (20, 10)

                    hbox:
                        yalign 0.5
                        spacing 20
                        text row[ENTRY_TITLE] font gui.name_text_font size 23 color DJ_INK xsize 560 yalign 0.5 substitute False
                        text _("com [row_mentor_name]") font gui.name_text_font size 21 color resolve_training_mentor_color(row_mentor) xsize 150 yalign 0.5
                        frame:
                            xsize 110
                            yalign 0.5
                            background Solid(DJ_INK)
                            padding (8, 4)
                            if row_rank:
                                text _("RANK [row_rank]") font gui.name_text_font size 19 color get_rank_badge_color(row_rank) xalign 0.5
                            else:
                                text "—" font gui.name_text_font size 19 color DJ_LIGHT_TEXT xalign 0.5
                        text row_points font DJ_MONO_FONT size 21 color DJ_INK_MUTED xsize 90 yalign 0.5 substitute False
                        textbutton _("Jogar ▶"):
                            style "dj_btn_primary"
                            yalign 0.5
                            sensitive is_unlocked
                            alt _("Jogar este desafio de treino")
                            action DJInvoke(renpy.call_in_new_context, "dj_training_run", row[ENTRY_CHALLENGE_ID])

            if dj_training_last_rank:
                text _("Último treino: RANK [dj_training_last_rank]") font gui.name_text_font size 22 color DJ_CYAN_DEEP

    key "game_menu" action Hide("dj_training_menu")
