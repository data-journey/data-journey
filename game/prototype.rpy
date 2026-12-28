## Atalho do menu principal para o protótipo do editor digitado. Só com `config.developer`, fora do pacote.
## Sai quando o episódio 1.1 entrar em game/chapters/. Spec: openspec/changes/add-typed-editor-prototype/

label dj_prototype_greeting:
    scene bg pixelneko_data_room
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_LIA]
    call dj_run_challenge("ch01_greeting_label") from after_ch01_greeting_label
    "Fim do protótipo. Rank [last_challenge_rank]."
    return
