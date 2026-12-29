## Atalhos do menu principal para jogar partes do Cap. 1. Só com `config.developer`, fora do pacote.
## Cada um sai quando a cena de verdade entrar em game/chapters/. Spec: openspec/changes/add-ch01-ep1/

label dj_prototypes:
    scene bg pixelneko_lobby
    menu:
        "Episódio 1.1 inteiro (mapa, café e cenas)":
            jump dj_prototype_episode_1
        "Episódio 1.2 inteiro (nomes tortos e tela vermelha)":
            jump dj_prototype_episode_2
        "Episódio 1.3 inteiro (mapa, reunião e bolo)":
            jump dj_prototype_episode_3
        "Episódio 1.4 inteiro (o fora, a academia e o convite da Lia)":
            jump dj_prototype_episode_4
        "NekoSlack":
            jump dj_prototype_chat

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
