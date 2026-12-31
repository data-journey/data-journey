## Barra de tarefas do PixelNeko OS: rodapé fixo das telas de desafio (usada via `use`).
## Estática de propósito: o relógio marca a hora da cena e não anda; nada clicável, nenhuma sensação de tempo-limite.
## Spec: openspec/changes/add-notebook-os-frame/proposal.md

screen dj_os_taskbar(clock):
    frame:
        xfill True
        ysize DJ_IDE_TASKBAR_HEIGHT
        background Solid(DJ_DARK_BG)
        padding (20, 0)

        side "l r":
            xfill True
            yalign 0.5
            hbox:
                spacing 26
                text "PixelNeko OS" font gui.name_text_font size 19 color DJ_IDE_TEXT
                text "NekoCode" size 19 color DJ_IDE_SOFT
            text clock size 19 color DJ_IDE_SOFT
