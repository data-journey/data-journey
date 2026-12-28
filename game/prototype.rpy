## Atalho do menu principal para o protótipo do editor digitado. Só com `config.developer`, fora do pacote.
## Sai quando o episódio 1.1 entrar em game/chapters/. Spec: openspec/changes/add-typed-editor-prototype/

label dj_prototype_greeting:
    scene bg pixelneko_data_room
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ known_mentors = [CH00_MENTOR_LIA]
    call dj_run_challenge("ch01_greeting_label") from after_ch01_greeting_label
    "Fim do protótipo. Rank [last_challenge_rank]."
    return

## Roda de perguntas do 1.1 (maior do capítulo), com o texto de story-script/dialogue/ch01-ep1.md.
define dj_prototype_lia_wheel = QuestionWheel(
    Question("python", "Antes de tudo: o que é Python?", "dj_prototype_q_python", opens=("answers",)),
    Question("answers", "E ele responde como?", "dj_prototype_q_answers"),
    Question("store", "Como assim, guardar um nome?", "dj_prototype_q_store", opens=("swap", "quotes")),
    Question("swap", "E se eu trocar o que tem no pote?", "dj_prototype_q_swap"),
    Question("quotes", "Pra que servem as aspas?", "dj_prototype_q_quotes"),
    Question("yara", "Como é trabalhar com a Yara?", "dj_prototype_q_yara", opens=("good",)),
    Question("good", "E isso é bom?", "dj_prototype_q_good"),
    Question("lia", "E você? O que faz quando não tá salvando visitante?", "dj_prototype_q_lia"),
    Question("ctrl_v", "E o tal do Ctrl+V?", "dj_prototype_q_ctrl_v"),
)

label dj_prototype_questions:
    scene bg pixelneko_lobby
    $ quick_menu = True
    show lia neutral at left
    call dj_ask_questions("dj_prototype_lia_wheel", "Vamos digitar") from dj_after_prototype_wheel
    lia "Agora a melhor parte! Faz ele falar!"
    menu:
        "Hello, PixelNeko":
            lia "Clássico! O prédio não respondeu, mas ele é tímido!"
        "help":
            lia "Sincero. Eu começo o dia assim também."
    "Fim do protótipo. Abra o Histórico: as perguntas e a escolha estão lá."
    return

label dj_prototype_q_python:
    show lia explaining
    lia "É dar ordem pro computador por escrito! Ele lê de cima pra baixo e faz igualzinho ao que você escreveu!"
    mc "E não ao que eu quis dizer?"
    show lia panic
    lia "Nunca! É a maior dor da minha vida!"
    return

label dj_prototype_q_answers:
    show lia explaining
    lia "Com `print`! É a boca do programa! O que você puser ali, ele fala na tela!"
    show lia neutral
    lia "Na tela. Eu esperei vinte minutos do lado da impressora. Pra você não precisar."
    return

label dj_prototype_q_store:
    show lia explaining
    lia "Variável é etiqueta em pote! Você escreve o nome no pote e ninguém come o seu iogurte!"
    mc "Funciona?"
    show lia grin
    lia "Comem. Mas aí é crime!"
    return

label dj_prototype_q_swap:
    show lia excited
    lia "Pode! A etiqueta fica, o recheio muda! Hoje iogurte, amanhã pudim!"
    show lia neutral
    lia "...Bate uma culpa. Mas pode."
    return

label dj_prototype_q_quotes:
    show lia explaining
    lia "Com aspas é texto. Sem aspas, o Python acha que é a etiqueta de um pote e sai procurando!"
    show lia grin
    lia "Se não achar, ele grita. Mas isso é a aula das duas da tarde!"
    return

label dj_prototype_q_yara:
    show lia neutral
    lia "Sabe chefão que não tem segunda fase? A primeira já é a segunda."
    narrator "Ela olha pra porta. Depois pro teto. Depois pro copo."
    show lia grin
    lia "Mas ela lê tudo o que eu escrevo. Ninguém lia antes."
    return

label dj_prototype_q_good:
    show lia neutral
    lia "É ótimo!"
    narrator "Demorou um segundo a mais do que uma resposta da Lia costuma demorar."
    return

label dj_prototype_q_lia:
    show lia excited
    lia "Jogo Starlight! Eu saio do jogo às seis e entro no jogo às seis e dez!"
    mc "Então a gente já pode ter caído na mesma raid."
    show lia grin
    lia "Se alguém te curou sem querer, mirando no chefe, fui eu!"
    return

label dj_prototype_q_ctrl_v:
    show lia panic
    lia "Olha a hora! Oito e cinquenta! Como o tempo voa quando a gente muda de assunto!"
    mc "Você olhou pro pulso. Você não usa relógio."
    lia "É mental!"
    return

## Dois episódios de mentira, para testar a passagem do Cap. 0 e os saves. Saem quando o 1.1 entrar em chapters/.
label ch01_ep1:
    call dj_run_episode_opening("ch01_ep1") from after_ch01_ep1
    scene bg pixelneko_lobby
    $ dj_prototype_points = "Yara {}, Lia {}".format(affinity_points["yara"], affinity_points["lia"])
    "Episódio de teste 1.1. Nome: [player_name]. Pontos ao chegar: [dj_prototype_points]."
    $ add_affinity("lia", 1)
    lia "Ganhei 1 ponto! Se você carregar o save do episódio, ele some e volta. Não dobra!"
    jump ch01_ep2

label ch01_ep2:
    call dj_run_episode_opening("ch01_ep2") from after_ch01_ep2
    scene bg pixelneko_data_room
    "Episódio de teste 1.2. Fim por aqui: abra Carregar, página Episódios."
    return
