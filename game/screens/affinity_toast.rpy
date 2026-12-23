## Toast Dedicado de Afinidade (+N ♪), zorder 140, não modal
## Spec: openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-ui-screens/spec.md

define DJ_ZORDER_AFFINITY_TOAST = 140
define DJ_TOAST_DURATION_SECONDS = 2.5

screen affinity_toast(message):
    zorder DJ_ZORDER_AFFINITY_TOAST

    ## Com movimento reduzido, apenas fade (GAP-B3); ancorado com exatidão na direita.
    frame at (dj_toast_fade if persistent.reduce_motion else dj_toast_slide):
        xpos 1888
        xanchor 1.0
        ypos 86
        background dj_accent_box(DJ_INK, DJ_GOLD, DJ_PINK, border=2, accent_width=8)
        padding (30, 14, 22, 14)

        text message font gui.name_text_font size 26 color DJ_GOLD yalign 0.5 substitute False

    timer DJ_TOAST_DURATION_SECONDS action Hide("affinity_toast")
