## Pedaço de código trocável dentro de uma linha do editor: ◄ [valor] ► (usado via `use`).
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

screen dj_code_stepper(code, width, previous_alt, next_alt, previous_action, next_action):
    hbox:
        yalign 0.5
        textbutton "◄":
            style "dj_btn_step_compact"
            alt previous_alt
            action previous_action
        frame:
            xsize width
            ysize DJ_STEPPER_HEIGHT
            yalign 0.5
            background dj_bordered_box(DJ_DARK_SURFACE, DJ_DARK_BORDER, border=1)
            padding (12, 0)
            text dj_code_markup(code) font DJ_MONO_FONT size 23 color DJ_LIGHT_TEXT align (0.5, 0.5)
        textbutton "►":
            style "dj_btn_step_compact"
            alt next_alt
            action next_action
