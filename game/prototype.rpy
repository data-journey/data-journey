## Atalho do menu principal para o protótipo do editor digitado. Só com `config.developer`, fora do pacote.
## Sai quando o episódio 1.1 entrar em game/chapters/. Spec: openspec/changes/add-typed-editor-prototype/

label dj_prototypes:
    scene bg pixelneko_lobby
    menu:
        "Desafio 1.1 A (digitar código)":
            jump dj_prototype_greeting
        "Roda de perguntas":
            jump dj_prototype_questions
        "NekoSlack":
            jump dj_prototype_chat
        "Tempo livre e convite":
            jump dj_prototype_free_time
        "Mapa, café e episódios de teste 1.1 e 1.2":
            jump ch01_ep1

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
    call dj_run_city_morning("ch01_ep1", "ch01_cafe_monday") from after_ch01_ep1_morning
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

## Conversas do 1.1 e do 1.4 (e a ação do 1.5) no NekoSlack, com o texto de story-script/dialogue/.
label dj_prototype_chat:
    scene bg pixelneko_lobby
    $ quick_menu = True
    $ show_vn_hud = True
    show lia neutral at left
    "O NekoSlack apita. Minha conta de visitante sumiu. No lugar dela tem um nome. O meu."
    $ dj_open_chat("general")
    chat_bento "Temos gente nova! 🎉 Bem-vindo, VISITOR! 🚀"
    menu:
        "Oi! É [player_name]. Consertei hoje cedo.":
            chat_bento "Adorei! Que nome diferente era aquele! 😄"
            show lia grin
            lia "Ele quis dizer 'bem-vindo'. Eu acho."
        "Obrigado! Feliz de estar aqui!":
            chat_bento "A gente também, VISITOR! 💛"
            show lia neutral
            lia "Ele digita com o polegar e com o coração. Com o olho, nunca."
        "Obrigado! Ass.: ex-VISITOR":
            "A Lia reage com um gatinho. A Yara reage com um ponto."
            mc "Dá pra reagir com um ponto?"
            show lia neutral
            lia "Só ela consegue."
    $ dj_open_chat("general")
    chat_lia "gente, chegaram duzentas respostas da campanha antiga"
    chat_gamer "eu só fui dormir"
    chat_gamer "EU TAVA NO DENTISTA"
    chat_gamer "eu só fui dormir (2)"
    menu:
        "Bom dia! O erro foi nosso.":
            chat_gamer "que educado. ja posso voltar a dormir?"
            chat_lia "ele pediu autorização!! alguém autoriza"
        "O sistema exagerou. A gente conversou com ele.":
            chat_gamer "e ele falou o que?"
            chat_yara "Que vai pensar antes."
        "Eu também recebi. Doeu aqui também.":
            chat_gamer "tmj irmao. forca"
            chat_bento "Quem mandou o estagiário embora?! 😱"
            chat_yara "Ele mesmo."
    $ dj_open_chat("dora")
    chat_dora "Amei! Dá pra ser menos retângulo?"
    menu:
        "Posso arredondar os cantos.":
            chat_dora "Isso! Um retângulo que perdoou alguém 💛"
        "Mandar uma foto do gato de papelão." (is_action=True):
            chat_dora "ISSO. ERA ISSO."
    $ dj_close_chat()
    "Fim do protótipo. Abra o Histórico: a conversa está lá."
    return

## Tempo livre do 1.4, com o texto de story-script/dialogue/ch01-ep4.md. O convite e o Bond Event são provisórios:
## as falas definitivas entram em game/chapters/, e estes 2 labels saem daqui.
define dj_prototype_places = (
    FreeTimePlace(_("Sala de servidores"), "yara", "dj_prototype_servers"),
    FreeTimePlace(_("Copa"), "lia", "dj_prototype_pantry"),
)

label dj_prototype_free_time:
    scene bg pixelneko_lobby
    $ quick_menu = True
    $ show_vn_hud = True
    $ dj_episode_id = "ch01_ep4"
    $ add_affinity("lia", 2)
    call dj_spend_free_time("O fim do expediente", "dj_prototype_places") from dj_after_prototype_free_time
    scene bg pixelneko_lobby
    "Fim do episódio 1.4. Se o convite foi aceito, a cena vem agora."
    call dj_play_bond_event from dj_after_prototype_bond
    scene bg pixelneko_lobby
    "Episódio 1.5. Convite não aceito continua no cartão."
    $ dj_episode_id = "ch01_ep5"
    call dj_spend_free_time("Depois das 14h12", "dj_prototype_places") from dj_after_prototype_free_time_2
    call dj_play_bond_event from dj_after_prototype_bond_2
    "Fim do protótipo."
    return

label dj_prototype_servers:
    scene bg pixelneko_data_room
    show yara neutral
    "Vou atrás de um cabo. A Yara está sentada no chão, atrás de uma fileira de máquinas, com o celular na mão e o som quase no zero."
    "Quase. Eu reconheço essa musiquinha em qualquer lugar. É a da vitória."
    show yara blush
    yara "É um teste de carga."
    return

label dj_prototype_pantry:
    show lia neutral
    "A Lia está sentada no balcão, com um copo em cada mão. Um deles é meu. Ela não diz qual."
    lia "Eu tenho uma teoria. Dormir é fazer login em outro servidor."
    return

label lia_bond_1_invite:
    lia "(Convite provisório) Hoje, depois do expediente, na copa. Vem?"
    menu:
        "Vou.":
            return True
        "Hoje não dá.":
            return False

label lia_bond_1:
    scene bg pixelneko_lobby
    show lia grin
    lia "(Bond Event provisório) Pizza fria é um prato que se come sozinha."
    return
