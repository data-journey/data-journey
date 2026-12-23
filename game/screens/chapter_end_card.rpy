## Card de Encerramento de Capítulo (não modal, zorder 40 — abaixo do HUD)
## Mostra o resumo (Cargo, Maestria, vínculos) fora da caixa do narrador (GAP-E4).
## Não é modal: HUD, Caderno e Salvar continuam utilizáveis durante a pausa final.

define DJ_ZORDER_CHAPTER_END_CARD = 40

screen chapter_end_card(chapter_title, role_display, mastery_rank):
    zorder DJ_ZORDER_CHAPTER_END_CARD

    frame:
        xalign 0.5
        ypos 150
        xsize 1100
        background Solid(DJ_PAPER)
        padding (48, 36)

        vbox:
            spacing 18
            xfill True

            text _("FIM DO CAPÍTULO 0") font gui.name_text_font size 24 color DJ_PINK
            text "[chapter_title!t]" font gui.name_text_font size 44 color DJ_INK

            add Solid(DJ_INK) ysize 3

            side "l r":
                xfill True
                text _("Cargo: [role_display]") font gui.name_text_font size 28 color DJ_INK
                frame:
                    background Solid(DJ_INK)
                    padding (18, 8)
                    text _("RANK [mastery_rank]") font gui.name_text_font size 28 color get_rank_badge_color(mastery_rank)

            hbox:
                spacing 16
                for mentor_id in known_mentors:
                    $ mentor_name = MENTOR_DISPLAY_NAMES.get(mentor_id, mentor_id.title())
                    $ mentor_rank = get_mentor_rank(mentor_id)
                    frame:
                        background Solid(DJ_CARD)
                        padding (18, 8)
                        text "[mentor_name] ★[mentor_rank]" font gui.name_text_font size 26 color DJ_PINK substitute False

            text _("Abra o Caderno no topo para rever os painéis, conferir vínculos, rejogar o desafio por Rank S ou salvar.") size 22 color DJ_INK_MUTED
