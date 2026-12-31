## As 3 linhas do resumo, iguais no aviso de volta e no Caderno.
## Spec: openspec/changes/add-return-recap/proposal.md

screen dj_recap_lines():
    $ active_lang = get_active_language()
    $ recap = RECAPS[dj_episode_id]

    vbox:
        spacing 26
        for heading, line_text in (
            (_("O que aconteceu"), resolve_localized(recap.happened, active_lang)),
            (_("O que eu quero agora"), resolve_localized(recap.wants, active_lang)),
            (_("Convites"), dj_recap_invite_text()),
        ):
            vbox:
                spacing 6
                text heading font gui.name_text_font size 24 color DJ_PINK_DEEP
                text line_text size 30 color DJ_INK substitute False
