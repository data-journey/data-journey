## "Onde eu parei": abre sozinho no load depois de 3 dias sem jogar; as mesmas linhas ficam no Caderno.
## Spec: openspec/changes/add-return-recap/proposal.md

define DJ_ZORDER_RECAP = 150

init -1 python:
    import time

    from engines.screenplay.recaps import RECAPS
    from engines.story.recap import is_back_after_days

    def dj_mark_played(save_json=None):
        """Anota a última vez que ele jogou: a cada save (o jogo também salva a cada escolha e ao fechar) e a cada load."""
        persistent.dj_last_played = time.time()

    config.save_json_callbacks.append(dj_mark_played)

    def dj_recap_invite_text():
        """A linha do convite: aceito para hoje, esperando no tempo livre ou nenhum."""
        if dj_bond_tonight:
            return __("Aceitei um convite para o fim do dia.")
        inviting = [mentor_id for mentor_id in known_mentors if dj_waiting_invite(mentor_id)]
        if not inviting:
            return __("Nenhum convite esperando.")
        names = ", ".join(get_mentor_display_name(mentor_id) for mentor_id in inviting)
        return __("Convite esperando no tempo livre: %s.") % names

label after_load:
    if is_back_after_days(persistent.dj_last_played, time.time()):
        show screen dj_recap
    $ dj_mark_played()
    return

screen dj_recap():
    modal True
    zorder DJ_ZORDER_RECAP

    add Solid(DJ_SCRIM)

    frame:
        align (0.5, 0.5)
        xsize 1180
        background dj_accent_box(DJ_PAPER, DJ_INK, DJ_PINK_DEEP, border=3, accent_width=12)
        padding (72, 48, 60, 48)

        vbox:
            xfill True
            spacing 30
            text _("Onde eu parei") font gui.name_text_font size 42 color DJ_INK
            use dj_recap_lines
            textbutton _("Continuar"):
                style "dj_btn_primary"
                xalign 1.0
                action Hide("dj_recap")

    key ["K_SPACE", "K_RETURN", "K_KP_ENTER"] action Hide("dj_recap")
    key "game_menu" activate_sound DJ_SFX_CLICK action Hide("dj_recap")
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
