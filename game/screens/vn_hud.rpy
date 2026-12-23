## HUD Superior — Modo Editorial Claro Puramente Informativo (zorder 50).
## Exibe apenas status (Capítulo, Cargo e mentoras já conhecidas); todos os botões
## utilitários (Caderno, Voltar, Histórico, Auto, Pular, Salvar, Carregar, Config)
## ficam centralizados na barra inferior da caixa de diálogo (`quick_menu`).
## Spec: openspec/specs/ui-ux-wireframes/spec.md

define DJ_ZORDER_HUD = 50

init python:
    if "vn_hud" not in config.overlay_screens:
        config.overlay_screens.append("vn_hud")

    def is_vn_hud_visible():
        """Retorna True somente durante cenas de diálogo sem telas modais ativas."""
        if not show_vn_hud or main_menu:
            return False
        blocking_screens = (
            "name_badge",
            "manga_panel",
            "notebook_glossary",
            "chapter_end_card",
        ) + CHALLENGE_SCREENS
        for screen_name in blocking_screens:
            if renpy.get_screen(screen_name):
                return False
        return True

screen vn_hud():
    zorder DJ_ZORDER_HUD

    if is_vn_hud_visible():
        $ role_display = get_player_role_display()
        fixed:
            xpos 0
            ypos 0
            xsize 1920
            ysize 66

            frame:
                xpos 0
                ypos 0
                xsize 1920
                ysize 63
                background Solid(DJ_PAPER_GLASS)
                padding (28, 8)

                side "l r":
                    xfill True
                    yalign 0.5

                    ## Esquerda: Capítulo + Cargo atual
                    hbox:
                        yalign 0.5
                        spacing 14

                        frame:
                            background Solid(DJ_INK)
                            padding (14, 6)
                            text "[current_chapter_label!t]" font gui.name_text_font size 20 color DJ_GOLD

                        frame:
                            background dj_bordered_box(DJ_PAPER_SHADE, DJ_PAPER_BORDER, border=1)
                            padding (14, 6)
                            text _("Cargo: [role_display]") font gui.name_text_font size 20 color DJ_INK

                    ## Direita: Apenas badges de mentoras já conhecidas (zero spoiler / zero botões duplicados)
                    hbox:
                        yalign 0.5
                        spacing 12

                        for mentor_id in known_mentors:
                            $ mentor_name = MENTOR_DISPLAY_NAMES.get(mentor_id, mentor_id.title())
                            $ mentor_rank = get_mentor_rank(mentor_id)
                            frame:
                                background dj_bordered_box(DJ_CARD, DJ_PAPER_BORDER, border=1)
                                padding (14, 6)
                                hbox:
                                    spacing 8
                                    text mentor_name font gui.name_text_font size 20 color DJ_INK substitute False
                                    text "★[mentor_rank]" font gui.name_text_font size 20 color DJ_PINK_DEEP

            ## Contorno inferior de tinta mangá
            add Solid(DJ_INK) xpos 0 ypos 63 xsize 1920 ysize 3
