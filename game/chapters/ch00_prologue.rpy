## Capítulo 0 — Prólogo (Stub da Fase 2B)
## O roteiro completo em 4 batidas será implementado na Fase 3/4 conforme beat-sheet.md.

label ch00_prologue:
    $ current_chapter_label = "CAP. 0 • OPEN HOUSE"

    scene bg pixelneko_lobby with dissolve

    narrator "Bem-vindo ao esqueleto técnico da Fase 2B de Data Journey!"
    narrator "A estrutura base de estado, placeholders, i18n (PT-BR/EN/JA) e o motor do Filtro de Mochila estão prontos."

    $ introduce_mentor("yara")
    show yara smug at center, hop with dissolve
    $ play_voice_tag("yara", "hmph")
    yara "Hmph... O projeto abriu sem quebrar. Agora vamos ver se você sobrevive à Fase 3."

    $ introduce_mentor("lia")
    show lia excited at right, hop with dissolve
    $ play_voice_tag("lia", "greet")
    lia "Yaho~! Esqueleto rodando liso! Próximo passo: telas do Guia Mangá e Notebook do Estagiário!"

    return
