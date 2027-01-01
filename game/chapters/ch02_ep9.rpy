## Capítulo 2, episódio 2.9 — Boa, Lia
## Texto: openspec/specs/story-script/dialogue/ch02-ep9.md. Spec: openspec/changes/add-ch02-ep7-to-ep9/proposal.md

## De quem ele disse que foi a ideia (o save guarda em ch02_credit)
define CH02_CREDIT_LIA = "lia"
define CH02_CREDIT_EVIDENCE = "evidence"
define CH02_CREDIT_FLOOR = "floor"
## Pontos fixos da Lia no "Boa, Lia": todo jogador recebe, sem escolha
define CH02_LIA_FIXED_POINTS = 2

define ch02_ep9_yara_wheel = QuestionWheel(
    Question("why_stop", "Por que é bom o programa parar de propósito?", "ch02_ep9_q_why_stop", opens=("versus_try",)),
    Question("versus_try", "E qual é a diferença pro `try`?", "ch02_ep9_q_versus_try"),
    Question("wrong_number", "Você já publicou um número errado?", "ch02_ep9_q_wrong_number"),
    Question("tell_dora", "A gente avisa a Dora?", "ch02_ep9_q_tell_dora"),
    Question("nobody_sees", "E se ninguém fosse reparar nas 340?", "ch02_ep9_q_nobody_sees"),
)

define ch02_ep9_lia_wheel = QuestionWheel(
    Question("the_second", "Como você pensou em olhar o segundo?", "ch02_ep9_q_the_second", opens=("per_second",)),
    Question("per_second", "E como a gente conta por segundo?", "ch02_ep9_q_per_second"),
    Question("say_again", "Quer que eu repita as duas palavras?", "ch02_ep9_q_say_again"),
    Question("bot_gains", "O que um bot ganha com isso?", "ch02_ep9_q_bot_gains"),
    Question("would_delete", "Você ia mesmo apagar?", "ch02_ep9_q_would_delete"),
)

define ch02_ep9_places = (
    FreeTimePlace(_("Copa"), "lia", "ch02_ep9_break_room"),
    FreeTimePlace(_("Lobby"), "yara", "ch02_ep9_lobby"),
)

## Batidas do log de tempo do playtest
define CH02_EP9_BEAT_REFUSE = "2.9 O script disse não (desafio A)"
define CH02_EP9_BEAT_SECOND = "2.9 O segundo (desafio B)"
define CH02_EP9_BEAT_CREDIT = "2.9 Boa, Lia"
define CH02_EP9_BEAT_HOOK = "2.9 Tampa, tempo livre e gancho"

label ch02_ep9:
    call dj_run_episode_opening("ch02_ep9") from after_ch02_ep9
    $ dj_playtest.start_chapter(CH02_EP9_BEAT_REFUSE)
    $ dj_play_bgm(DJ_BGM_INCIDENT)

    ## CENA 1 — Um número bonito
    scene bg pixelneko_data_room with dissolve
    "Sexta, cinco da tarde. Toda sexta, às cinco, este andar prende a respiração. Hoje ele tem motivo."
    "Trezentas e quarenta contas a mais. Procurei o erro o dia inteiro. Encontrei dois meus, um da Lia e nenhum que some 340."
    $ dj_open_chat("general")
    chat_bento "HOJE TEM RELATÓRIO DA VIRADA!!! 🚀 faltam CINCO semanas!!! eu já contei pra todo mundo!!!"
    chat_dora "preciso de um *uau* às 17h31. pode ser um uau pequeno"
    $ dj_close_chat()
    show yara neutral at left
    show lia sad at right
    with dissolve
    "A tampa da pizza continua de pé, entre o monitor da Lia e o meu. Ninguém teve coragem de jogar fora."
    mc "Dá pra publicar. O total sai bonito. Ninguém ia reparar na diferença."
    "A Yara não diz nada. Gira a cadeira um pouco. Só um pouco."
    mc "...Eu ia."
    show yara explaining
    yara "Então ensina o script a recusar."
    mc "Recusar? Ele é um script."
    yara "Os dois totais já estão nele. Se não baterem, ele para. E diz por quê."
    "Passei duas semanas tentando fazer a tela não ficar vermelha. Agora eu vou pedir."

    call dj_run_manga_panel("raise") from after_raise
    call dj_run_challenge("ch02_stop_report") from after_ch02_stop_report

    scene bg pixelneko_data_room
    show yara smug at left
    show lia sad at right
    with dissolve
    on_screen "ValueError: totals differ"
    "Vermelha. Inteira. De propósito."
    "Na segunda, uma tela dessa cor, com dois metros, quase me matou. Hoje fui eu que escrevi o recado."
    yara "Recusou um número errado no primeiro dia. Contrata ele."
    "Ela puxa a cadeira pra perto. Do script, eu acho."
    show yara neutral
    yara "Desta vez foi você que mandou parar. Tem três minutos de perguntas."
    hide lia with dissolve
    call dj_ask_questions("ch02_ep9_yara_wheel", "Abrir os dados") from after_ch02_ep9_yara_wheel

    "O celular pisca. A Dora já está contando os minutos."
    $ dj_open_chat("dora")
    chat_dora "17h31 tá de pé?"

    menu:
        "Hoje não tem *uau*.":
            chat_dora "..."
            chat_dora "nem um uauzinho"
            $ dj_post_message(MEMBER_PLAYER, __("Nem um uauzinho. Tem uma coisa certa. Atrasada."))
            chat_dora "ok. mudei o banner pra 'em breve'. ele fica bonito também"
        "Tem. Não é do tipo bom.":
            chat_dora "existe outro tipo?"
            $ dj_post_message(MEMBER_PLAYER, __("Existe. Te conto quando eu entender."))
            chat_dora "vou deixar o fundo preto preparado"
        "Posso te explicar por voz?":
            "O telefone toca antes de eu largar o teclado."
            "Explico que o número não fecha. Silêncio. Depois, um barulho de caneta riscando um cartaz inteiro."
            chat_dora "obrigada por ligar. todo mundo me conta isso por emoji"

    $ dj_close_chat()

    ## CENA 2 — O bug dela
    $ dj_playtest.start_beat(CH02_EP9_BEAT_SECOND)
    show yara neutral at left
    show lia sad at right
    with dissolve
    "A Lia chegou perto sem fazer barulho. Eu não sabia que ela conseguia."
    lia "Desculpa. O bug é meu. Eu tiro. É rapidinho, eu tiro."

    menu:
        "Abre comigo, então.":
            lia "Aí você vai ver tudo."
            mc "Eu já vi. Hoje de madrugada eu até fechei um parêntese seu."
            "Ela me olha. Puxa o notebook pro meio da mesa, em vez de pro colo."
        "Antes me conta o que você viu.":
            lia "O número pulou. Entre um aceno e outro."
            yara "Que número?"
            "A Lia olha pra tampa."
        "Empurrar um biscoito até ela." (is_action=True):
            "O biscoito atravessa a mesa e passa bem na frente da Yara. Ela deixa passar."
            lia "...É de chocolate."
            mc "Come primeiro. Depois você tira o que quiser."

    "Ela abre o arquivo. Acha a linha que conta. Seleciona. O dedo fica em cima da tecla."
    "Não desce."
    $ dj_silence_bgm()
    "Ela solta o mouse. Estica o braço. Pega a tampa."
    show pizza_lid_marked at prop_center with dissolve
    lia "Quatrocentas e cinquenta e oito menos cento e dezoito."
    mc "Trezentas e quarenta."
    hide pizza_lid_marked with dissolve
    show lia neutral
    lia "Se eu contasse dobrado, cento e dezoito virava duzentas e trinta e seis."
    "A Yara tira a mão do mouse."
    lia "Eu vi. Eu vi pular e achei que era eu."
    "Ela diz mais uma coisa. Baixo. Tão baixo que o ar-condicionado passa por cima."
    yara "Repete."
    lia "...E se a gente comparar o segundo? O segundo em que cada uma nasceu."
    "Ninguém fala. A Yara já está abrindo os dados."
    yara "Abrir, separar, contar. Você já fez os três. Nunca no mesmo dia."

    call dj_run_challenge("ch02_same_second") from after_ch02_same_second

    ## CENA 3 — Boa, Lia
    $ dj_playtest.start_beat(CH02_EP9_BEAT_CREDIT)
    scene bg pixelneko_data_room
    show yara neutral at left
    show lia neutral at right
    with dissolve
    $ dj_silence_bgm()
    "Roda com a semana inteira. Sete dias, onze países."
    on_screen "3:07:07 -> 340"
    "Uma linha. Trezentas e quarenta contas. Um segundo."
    mc "Gente não faz isso."
    "Ninguém combina de criar conta às 3h07 e sete segundos. Nem casal. Nem gêmeo."
    $ dj_play_bgm(DJ_BGM_INCIDENT)
    yara "Outras madrugadas?"
    "Rolo. Segunda, um montinho. Quarta, outro. Sempre de madrugada, sempre no mesmo segundo."
    yara "Era a pergunta de quarta. Alguma voltou?"
    "Cruzo com o registro do servidor. Nenhuma voltou."
    show yara explaining
    yara "O bônus caiu no mesmo segundo."
    show lia explaining
    lia "O serviço de boas-vindas é rápido, ué! Esse nunca deu um erro!"
    "Elas ganham as gemas e ficam paradas. Não entram na missão um. Não abrem o mapa."
    mc "O corte olha o primeiro dia de jogo. Elas nunca jogaram. Passaram direto."
    "Eu já vi isso."
    mc "Em arena. O adversário que nasce do seu lado, pega o prêmio e anda contra a parede."
    mc "São bots."
    "A palavra fica no meio da mesa, do lado da tampa. Ninguém quer encostar nela."
    "A Yara para de digitar. Tira os olhos do monitor. Os dois, ao mesmo tempo."
    $ dj_silence_bgm()
    yara "Quem assina isto no relatório?"

    menu:
        "A Lia.":
            $ ch02_credit = CH02_CREDIT_LIA
            "E mais nada. Fecho a boca enquanto está certo."
            show lia panic
            "A Lia olha pra trás. Procura outra Lia. Não tem."
        "Ela viu o número pular. Anotou. Está na tampa.":
            $ ch02_credit = CH02_CREDIT_EVIDENCE
            show lia panic
            lia "Mas eu achei que era bug meu!"
            mc "Mas anotou."
            lia "Com molho!"
            mc "Com a hora."
        "Empurrar o notebook pra Lia apresentar." (is_action=True):
            $ ch02_credit = CH02_CREDIT_FLOOR
            show lia sad
            lia "É que... o número... ele..."
            "Na primeira linha, a voz falha. Na segunda, ela limpa a garganta. Na terceira, ela aponta."
            show lia explaining
            lia "Aqui. Trezentas e quarenta. No mesmo segundo. Não é gente."

    scene cg ch02_cg2 with dissolve
    "{w=0.6}..."
    yara "Boa, Lia."
    $ add_affinity(CH00_MENTOR_LIA, CH02_LIA_FIXED_POINTS)
    "Duas palavras. A Yara usou duas palavras, e a Lia desaprendeu a ter braços."
    "Ela tenta os bolsos. Tenta a caneca. Tenta uma continência. Volta pra tampa e segura firme."
    "Conto até quarenta. Ela ainda não piscou."

    scene bg pixelneko_data_room with dissolve
    $ dj_play_bgm(DJ_BGM_OFFICE)
    show yara neutral at left
    show lia blush at right
    with dissolve
    "Eu devo estar sorrindo. Porque a Yara repara. Repara que eu reparei."

    menu:
        "Fingir que está lendo a tela." (is_action=True):
            yara "Seu monitor está desligado."
            mc "Eu tava lendo antes."
        "Foram duas palavras.":
            show yara blush
            yara "Contou errado."
            mc "Quantas foram?"
            show yara neutral
            yara "Volta pro incidente."
        "Sorrir e ficar quieto." (is_action=True):
            "Ela sustenta o meu olhar por um segundo. Aperta Enter. Nenhuma tela tinha pedido Enter."
            show yara blush
            yara "...Trabalha."

    hide yara
    show lia neutral at left
    with dissolve
    "Puxo uma cadeira pra Lia. Ela agradece e senta na mesa."
    call dj_ask_questions("ch02_ep9_lia_wheel", "Deixar ela respirar") from after_ch02_ep9_lia_wheel

    ## CENA 4 — Uma pasta maior
    $ dj_playtest.start_beat(CH02_EP9_BEAT_HOOK)
    hide lia
    show yara neutral at left
    with dissolve
    "Mando as trezentas e quarenta pra Íris. Desta vez, com a pergunta certa. Ela responde em nove segundos."
    $ dj_open_chat("iris")
    chat_iris "Confirmo as 340. Não joguem fora a tampa. Vou precisar de uma pasta maior."
    "Eu não falei de tampa nenhuma."
    $ dj_close_chat()
    show lia grin at right with dissolve
    yara "Ela quer a tampa inteira. Quem fica responsável?"

    menu:
        "Eu. Atrás do meu monitor.":
            yara "Tem molho."
            mc "Tem prova."
            "Ela procura um argumento e não acha. Procura um plástico e acha."
        "Eu. Na minha gaveta.":
            lia "Não cabe!"
            "Não cabe. A gaveta fica um palmo aberta, com uma ponta de papelão pra fora."
            show lia neutral
            lia "...Parece que ela tá espiando."
        "Eu. Levo pra casa e trago na segunda.":
            "Mais tarde, no ônibus, vou com ela no colo. Uma senhora pergunta se sobrou pizza."
            mc "Só a prova."
            "Ela desce no ponto seguinte."

    "No quadro branco tem a semana inteira em números. 9.888. 611 [CH02_MISSING_NAMES[ch02_missing_name]!t]. 4.100. Uma tela vermelha, desenhada com carinho demais."
    "A Yara põe mais um ponto: '340'. Me passa a caneta."
    "Escrevo embaixo: 'vistas pela Lia'. A linha sobe. A Yara não apaga."
    "A Yara põe o fone. A Lia leva a caneca vazia pra copa."
    "Pela porta, ouço duas palavras, bem baixinho, com a voz da Yara. A cafeteira não responde."

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Sexta, seis da tarde"), "ch02_ep9_places") from after_ch02_ep9_free_time

    ## Antes do gancho: o convite é para hoje à noite ou, em Lia 2, para sábado às 6h10. A Íris escreve às 22h de sábado
    call dj_play_bond_event from after_ch02_ep9_bond

    ## GANCHO
    scene bg player_bedroom_night with dissolve
    $ dj_play_bgm(DJ_BGM_NIGHT)
    "Sábado, dez da noite. A Semana 2 acabou. Estou deitado, tentando pensar em nada, e o nada tem trezentas e quarenta contas."
    $ dj_open_chat("iris")
    chat_iris "O saldo das 340 é zero."

    menu:
        "Elas gastaram as gemas?":
            chat_iris "Não há compra. Não há item. Não há uso."
        "Zero? Mas elas ganharam o bônus.":
            chat_iris "Ganharam. Tenho os 340 recibos."
        "É sábado à noite, Íris.":
            chat_iris "Sim. Ela também não conseguiu dormir."
            "'Ela' é a tabela. Eu acho."

    $ dj_silence_bgm()
    chat_iris "Ganharam gemas e não gastaram no jogo. Mesmo assim, as gemas não estão mais lá."
    chat_iris "Eu sei onde tudo fica guardado. Isso, não."
    "Três pontinhos. Somem. Voltam."
    chat_iris "Segunda-feira eu desço."
    $ dj_close_chat()
    "A Íris nunca desce. Tem gente que trabalha aqui há um ano e acha que ela é um programa."
    "Apago a luz. Em algum lugar do prédio, um elevador ganhou um compromisso."

    $ dj_playtest.finish_chapter()
    jump expression dj_next_episode_label("ch03_ep1")

label ch02_ep9_break_room:
    scene bg pixelneko_break_room with dissolve
    show lia neutral at center with dissolve
    "A Lia está sozinha com a cafeteira. De costas pra porta. Falando baixo."
    lia "Boa, Lia."
    "Ela muda a voz. Mais grave. Ajeita um fone que não existe."
    lia "Boa. Lia."
    show lia blush
    "A cafeteira apita. Ela faz uma reverência."
    mc "Ela concordou?"
    show lia panic
    lia "HÁ QUANTO TEMPO VOCÊ TÁ AÍ?"
    mc "Uma boa Lia e meia."
    show lia blush
    "Ela enfia a cara na caneca. Está vazia. Ela bebe assim mesmo."
    return

label ch02_ep9_lobby:
    scene bg pixelneko_lobby_night
    show lobby_player_line at lobby_screen_line
    with dissolve
    show yara neutral at left with dissolve
    "A Yara está parada diante do telão. A linha dos jogadores atravessa a tela, lisa. Não sobe. Não desce."
    mc "Tá bonita."
    yara "Está lisa."
    mc "Isso é ruim?"
    "Ela demora. O telão reflete nos olhos dela, um risco ciano em cada um."
    yara "Quando muita gente entra de uma vez, ela treme. Hoje entraram trezentas e quarenta no mesmo segundo."
    "Olho pra linha. Ela não tremeu."
    show yara sad
    yara "Vai pra casa. É sexta."
    "Ela não sai do lugar. Eu fico mais um pouco. Ela não me manda embora de novo."
    return

label ch02_ep9_q_why_stop:
    show yara explaining
    yara "Relatório que não chega, alguém cobra. Relatório errado que chega, alguém comemora."
    mc "Com bolo."
    show yara neutral
    yara "Com bolo."
    return

label ch02_ep9_q_versus_try:
    show yara explaining
    yara "`try` é a rede: você espera a queda e continua. `raise` é o apito: a conta não fecha, ninguém passa."
    mc "Então eu sou o juiz."
    show yara smug
    yara "Você é o apito."
    return

label ch02_ep9_q_wrong_number:
    show yara neutral
    yara "Já deixei passar uma coisa. Uma vez."
    mc "E aí?"
    "A mão dela sobe até o fone, desiste e volta pro teclado."
    yara "E aí sobraram dois minutos de perguntas."
    return

label ch02_ep9_q_tell_dora:
    show yara neutral
    yara "Avisa que atrasa."
    mc "Ela vai querer a hora exata, com contagem regressiva de banner novo."
    show yara smug
    yara "17h44."
    return

label ch02_ep9_q_nobody_sees:
    show yara neutral
    yara "Você reparou."
    "Ela diz isso pra tela, não pra mim. Eu fico com a frase assim mesmo."
    return

label ch02_ep9_q_the_second:
    show lia neutral
    lia "Eu nunca consegui apertar nada junto com ninguém. Nem botão, nem palma de parabéns."
    show lia excited
    lia "Aí trezentas e quarenta contas apertam juntas? De onze países? Ensaiaram onde?"
    return

label ch02_ep9_q_per_second:
    show lia explaining
    lia "Igual aos grãos! Só que é um montinho por segundo, em vez de um por país!"
    "Ponho a mão no bolso. Ainda tem um grão. Acho que é do Brasil."
    return

label ch02_ep9_q_say_again:
    mc "Boa, Lia."
    show lia blush
    lia "Não vale! Tem que ser com cara de quem tá lendo contrato!"
    "Franzo a testa, penso em imposto e repito."
    lia "Para! Para, que eu tô sentada numa mesa e ela tem rodinha!"
    return

label ch02_ep9_q_bot_gains:
    show lia neutral
    lia "O bônus de boas-vindas. Umas geminhas."
    mc "E depois?"
    lia "Some. Quem é que vai numa festa, pega um brigadeiro e vai embora?"
    "Da mesa dela, sem virar a cabeça, a Yara responde."
    yara "Não sei. Anota essa pergunta."
    return

label ch02_ep9_q_would_delete:
    show lia sad
    lia "Já tava com o dedo em cima."
    "Ela passa a mão na tampa. O 118, a setinha, o 458 e uma digital de molho."
    show lia neutral
    lia "Eu anotei e não acreditei em mim. Só a pizza acreditou."
    return
