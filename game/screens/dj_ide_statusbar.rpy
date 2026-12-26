## Barra de status do NekoCode: linha do cursor, edições e tentativas (usada via `use`).
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

screen dj_ide_statusbar(session):
    $ cursor_line_no = session.cursor_line_no
    $ edited_count = session.edited_count
    frame:
        xfill True
        ysize DJ_IDE_STATUSBAR_HEIGHT
        background Solid(DJ_IDE_PANEL)
        padding (20, 0)

        side "l r":
            xfill True
            yalign 0.5
            hbox:
                spacing 32
                text _("Linha [cursor_line_no]") size 18 color DJ_IDE_MUTED
                text _("Linhas editadas: [edited_count]") size 18 color DJ_IDE_MUTED
            hbox:
                spacing 32
                text _("Tentativas: [session.attempts]") size 18 color DJ_IDE_MUTED
                text "Python" size 18 color DJ_IDE_MUTED
                text "UTF-8" size 18 color DJ_IDE_MUTED
