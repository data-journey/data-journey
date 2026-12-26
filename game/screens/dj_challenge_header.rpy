## Barra de título do NekoCode: projeto à esquerda, ferramentas do desafio à direita (usada via `use`).
## Missão, Caderno, Dica, Restaurar (com confirmação) e Fechar/Sair, em botões sem moldura, como no Zed.
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

screen dj_challenge_header(session, active_lang, screen_name, is_replay):
    default confirm_reset = False

    $ hint_btn_style = "dj_btn_ide_warning" if session.max_hint_tier == SCAFFOLD_HINT_TIER else "dj_btn_ide"

    frame:
        xfill True
        ysize DJ_IDE_TITLE_HEIGHT
        background Solid(DJ_IDE_PANEL)
        padding (18, 0, 10, 0)

        side "l r":
            xfill True
            yalign 0.5
            hbox:
                spacing 14
                yalign 0.5
                text "NekoCode" font gui.name_text_font size 20 color DJ_IDE_TEXT yalign 0.5
                text "starlight-chronicles" size 19 color DJ_IDE_MUTED yalign 0.5

            hbox:
                spacing 4
                yalign 0.5

                textbutton _("Missão"):
                    style "dj_btn_ide"
                    alt _("Reabrir o Cartão de Missão")
                    action Show("dj_mission_card", session=session, active_lang=active_lang)

                textbutton _("Caderno"):
                    style "dj_btn_ide"
                    action Show("notebook_glossary", initial_tab=DJ_TAB_CONCEPTS, in_challenge=True)

                textbutton format_hint_button_label(session):
                    style hint_btn_style
                    sensitive session.can_request_hint
                    action DJInvoke(session.request_hint, active_lang)

                ## Restaurar pede confirmação na própria barra; confirmar usa estilo destrutivo (GAP-E1).
                if confirm_reset:
                    textbutton _("Restaurar original?"):
                        style "dj_btn_ide_danger"
                        alt _("Restaurar código original")
                        action [DJInvoke(session.reset_draft), SetScreenVariable("confirm_reset", False)]
                    textbutton _("Cancelar"):
                        style "dj_btn_ide"
                        action SetScreenVariable("confirm_reset", False)
                else:
                    textbutton _("Restaurar"):
                        style "dj_btn_ide"
                        alt _("Restaurar código original")
                        action SetScreenVariable("confirm_reset", True)

                if is_replay:
                    textbutton _("Fechar ✕"):
                        style "dj_btn_ide"
                        alt _("Fechar replay do desafio")
                        action resolve_challenge_close_action(screen_name, is_replay)
                elif dj_training_active:
                    textbutton _("Sair do treino ✕"):
                        style "dj_btn_ide"
                        alt _("Sair do desafio de treino sem salvar")
                        action resolve_challenge_close_action(screen_name, is_replay)
