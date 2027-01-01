## Atalhos do menu principal para jogar partes do Cap. 1. Só com `config.developer`, fora do pacote.
## Cada um sai quando a cena de verdade entrar em game/chapters/. Spec: openspec/changes/add-ch01-ep1/

label dj_prototypes:
    scene bg pixelneko_lobby
    menu:
        "Mapa andável (as quatro no estúdio)":
            jump dj_prototype_map
        "Episódio 1.1 inteiro (mapa, café e cenas)":
            jump dj_prototype_episode_1
        "Episódio 1.2 inteiro (nomes tortos e tela vermelha)":
            jump dj_prototype_episode_2
        "Episódio 1.3 inteiro (mapa, reunião e bolo)":
            jump dj_prototype_episode_3
        "Episódio 1.4 inteiro (o fora, a academia e o convite da Lia)":
            jump dj_prototype_episode_4
        "Episódio 1.5 inteiro (café da quarta, o Top 3 e o Zeca)":
            jump dj_prototype_episode_5
        "Episódio 1.6 inteiro (a luz que apaga e os 968)":
            jump dj_prototype_episode_6
        "Episódio 1.7 inteiro (café da quinta, o vento e o varal)":
            jump dj_prototype_episode_7
        "Episódio 1.8 inteiro (a função dele, a sexta e a persiana)":
            jump dj_prototype_episode_8
        "Episódio 1.9 inteiro (os 40 mil, o elevador e o dia zero)":
            jump dj_prototype_episode_9
        "Episódio 2.1 inteiro (a tela vermelha e as 611)":
            jump dj_prototype_episode_2_1
        "Episódio 2.2 inteiro (o post-it e o Zeca)":
            jump dj_prototype_episode_2_2

## Só o mapa, com as quatro passeando no estúdio para conferir os bonecos. Trabalho volta a este menu.
define DJ_PROTOTYPE_STUDIO_PEOPLE = (
    Person("yara", ((300, 580), (780, 580))),
    Person("lia", ((1080, 480), (1500, 480), (1500, 580), (1080, 580))),
    Person("iris", ((640, 880), (640, 680), (820, 680), (820, 880))),
    Person("maya", ((1090, 880), (1300, 880), (1300, 680), (1090, 680))),
)

label dj_prototype_map:
    call dj_run_city_morning("ch01_ep1", "ch01_cafe_monday", studio_people=DJ_PROTOTYPE_STUDIO_PEOPLE) from after_dj_prototype_map
    jump dj_prototypes

## O 1.1 sem passar pelo Cap. 0: dá o crachá e as duas mentoras que o Cap. 0 daria.
label dj_prototype_episode_1:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    jump ch01_ep1

## O 1.2 direto, com o que o 1.1 já teria ensinado no Caderno.
label dj_prototype_episode_2:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["variable_text", "f_string"]
    jump ch01_ep2

label dj_prototype_episode_3:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["variable_text", "f_string", "text_methods", "read_error"]
    jump ch01_ep3

## Com os 2 pontos da Lia que o 1.2 pode ter dado: no tempo livre, o cartão dela mostra a ★ do convite.
label dj_prototype_episode_4:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["algo_if_else", "variable_text", "f_string", "text_methods", "read_error", "types_int", "comparison"]
    $ add_affinity("lia", 2)
    jump ch01_ep4

## Com o convite da Lia ainda em aberto, como quem disse "hoje não" no 1.4.
label dj_prototype_episode_5:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["algo_if_else", "variable_text", "f_string", "text_methods", "read_error", "types_int", "comparison", "and_or_not"]
    $ add_affinity("lia", 2)
    jump ch01_ep5

label dj_prototype_episode_6:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["algo_if_else", "loop_accumulator", "variable_text", "f_string", "text_methods", "read_error", "types_int", "comparison", "and_or_not", "list_index", "slice"]
    $ add_affinity("lia", 2)
    jump ch01_ep6

label dj_prototype_episode_7:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["algo_if_else", "loop_accumulator", "variable_text", "f_string", "text_methods", "read_error", "types_int", "comparison", "and_or_not", "list_index", "slice", "append"]
    $ add_affinity("lia", 2)
    jump ch01_ep7

label dj_prototype_episode_8:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["algo_if_else", "loop_accumulator", "testing_debugging", "variable_text", "f_string", "text_methods", "read_error", "types_int", "comparison", "and_or_not", "list_index", "slice", "append", "dict", "list_of_dicts"]
    $ add_affinity("lia", 2)
    jump ch01_ep8

label dj_prototype_episode_9:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["algo_if_else", "loop_accumulator", "testing_debugging", "variable_text", "f_string", "text_methods", "read_error", "types_int", "comparison", "and_or_not", "list_index", "slice", "append", "dict", "list_of_dicts", "function", "scope"]
    $ add_affinity("lia", 2)
    $ add_affinity("yara", 2)
    $ ch01_function_name = CH01_FUNCTION_COUNT
    $ ch01_bad_news = CH01_BAD_NEWS_DIRECT
    jump ch01_ep9

label dj_prototype_episode_2_1:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["algo_if_else", "loop_accumulator", "testing_debugging", "variable_text", "f_string", "text_methods", "read_error", "types_int", "comparison", "and_or_not", "list_index", "slice", "append", "dict", "list_of_dicts", "function", "scope"]
    $ set_player_role(CH01_ROLE_INTERN)
    $ add_affinity("lia", 2)
    $ add_affinity("yara", 2)
    $ ch01_function_name = CH01_FUNCTION_COUNT
    jump ch02_ep1

label dj_prototype_episode_2_2:
    scene bg pixelneko_lobby
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ unlocked_notes = ["algo_if_else", "loop_accumulator", "testing_debugging", "variable_text", "f_string", "text_methods", "read_error", "types_int", "comparison", "and_or_not", "list_index", "slice", "append", "dict", "list_of_dicts", "function", "scope"]
    $ set_player_role(CH01_ROLE_INTERN)
    $ add_affinity("lia", 2)
    $ add_affinity("yara", 2)
    $ ch01_function_name = CH01_FUNCTION_COUNT
    jump ch02_ep2
