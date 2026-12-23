## Toast Dedicado de Afinidade (+N ♪), zorder 140, não modal
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

define DJ_ZORDER_AFFINITY_TOAST = 140
define DJ_TOAST_DURATION_SECONDS = 2.5

screen affinity_toast(message):
    zorder DJ_ZORDER_AFFINITY_TOAST

    ## Com movimento reduzido, apenas fade (GAP-B3).
    frame at (dj_toast_fade if persistent.reduce_motion else dj_toast_slide):
        xalign 0.98
        ypos 96
        background Solid(DJ_INK)
        padding (26, 14)

        hbox:
            spacing 12
            add Solid(DJ_PINK) xsize 6 ysize 30 yalign 0.5
            text message font gui.name_text_font size 28 color DJ_GOLD yalign 0.5 substitute False

    timer DJ_TOAST_DURATION_SECONDS action Hide("affinity_toast")
