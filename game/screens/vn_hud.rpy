## HUD Superior estilo RPG/Persona (zorder 50). O toast de afinidade vive em affinity_toast.rpy.
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

define DJ_ZORDER_HUD = 50

init python:
    if "vn_hud" not in config.overlay_screens:
        config.overlay_screens.append("vn_hud")

    def is_vn_hud_visible():
        """Retorna True somente durante cenas de diálogo sem telas modais ativas."""
        if not show_vn_hud or main_menu:
            return False
        blocking_screens = ("name_badge", "manga_panel", "laptop_challenge")
        for screen_name in blocking_screens:
            if renpy.get_screen(screen_name):
                return False
        return True

screen vn_hud():
    zorder DJ_ZORDER_HUD

    if is_vn_hud_visible():
        $ role_display = get_player_role_display()
        frame:
            xpos 0
            ypos 0
            xsize 1920
            ysize 72
            background Solid(DJ_INK_GLASS)
            padding (28, 12)

            side "l r":
                xfill True
                yalign 0.5

                ## Esquerda: Capítulo + Cargo localizado
                hbox:
                    yalign 0.5
                    spacing 18

                    frame:
                        background Solid(DJ_PINK)
                        padding (14, 6)
                        text "[current_chapter_label!t]" font gui.name_text_font size 22 color DJ_INK

                    frame:
                        background Solid(DJ_DARK_SURFACE)
                        padding (14, 6)
                        text _("Cargo: [role_display]") size 22 color DJ_CYAN

                ## Centro-Direita: Apenas mentoras já conhecidas (zero spoiler)
                hbox:
                    yalign 0.5
                    spacing 14

                    for mentor_id in known_mentors:
                        $ mentor_name = MENTOR_DISPLAY_NAMES.get(mentor_id, mentor_id.title())
                        $ mentor_rank = get_mentor_rank(mentor_id)
                        frame:
                            background Solid(DJ_DARK_SURFACE)
                            padding (14, 6)
                            text "[mentor_name] ★[mentor_rank]" font gui.name_text_font size 22 color DJ_GOLD

                    textbutton _("Caderno"):
                        style "dj_action_button"
                        text_size 22
                        action Show("notebook_glossary", initial_tab=DJ_TAB_CONCEPTS, in_challenge=False)

                    textbutton _("Config"):
                        style "dj_action_button"
                        text_size 22
                        action ShowMenu("preferences")
