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
        "NekoSlack":
            jump dj_prototype_chat
        "Tempo livre e convite":
            jump dj_prototype_free_time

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
