## Painel do projeto: os arquivos reais do capítulo e o progresso neles (usado via `use`).
## Fora da história (treino e replay) aparece só o arquivo aberto.
## Só leitura e sem cara de botão: a história decide qual arquivo está aberto.
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

screen dj_project_panel(session, project_files):
    $ sequence = session.sequence_position

    frame:
        xsize DJ_IDE_PROJECT_WIDTH
        yfill True
        background Solid(DJ_IDE_PANEL)
        padding (0, 0)

        vbox:
            xfill True
            spacing 0

            frame:
                style "dj_cell"
                xfill True
                ysize DJ_IDE_TAB_HEIGHT
                xpadding 18
                if sequence is not None and len(project_files) > 1:
                    $ seq_index, seq_total = sequence
                    text _("DESAFIO [seq_index] DE [seq_total]") font gui.name_text_font size 18 color DJ_IDE_MUTED yalign 0.5
                elif session.is_replay:
                    text _("REPLAY") font gui.name_text_font size 18 color DJ_IDE_MUTED yalign 0.5
                elif not dj_training_active:
                    text _("PROJETO") font gui.name_text_font size 18 color DJ_IDE_MUTED yalign 0.5
                else:
                    text _("TREINO") font gui.name_text_font size 18 color DJ_IDE_MUTED yalign 0.5

            text "starlight-chronicles/" size 19 color DJ_IDE_TEXT xoffset 18
            null height 8

            for project_file in project_files:
                $ file_mark, file_color = DJ_PROJECT_FILE_LOOKS[project_file.state]
                frame:
                    style "dj_cell"
                    xfill True
                    ysize DJ_PROJECT_ROW_HEIGHT
                    background (Solid(DJ_IDE_SELECTED) if project_file.is_open else None)
                    padding (38, 0, 16, 0)
                    side "l r":
                        xfill True
                        yalign 0.5
                        text project_file.name font DJ_MONO_FONT size 18 color file_color yalign 0.5 substitute False
                        text file_mark font gui.name_text_font size 18 color file_color yalign 0.5 substitute False
