## Capítulo 1, episódio 1.5 — O terceiro lugar pega ônibus
## Texto: openspec/specs/story-script/dialogue/ch01-ep5.md. Spec: openspec/changes/add-ch01-ep5/proposal.md

define ch01_ep5_ladder_wheel = QuestionWheel(
    Question("stops_before", "Por que a fatia para antes?", "ch01_ep5_q_stops_before"),
    Question("last_number", "Se começa no zero, qual é o número do último?", "ch01_ep5_q_last_number", opens=("unknown_size",)),
    Question("unknown_size", "E se eu não souber quantos são?", "ch01_ep5_q_unknown_size"),
    Question("keeps_list", "Fatiar estraga a lista?", "ch01_ep5_q_keeps_list"),
    Question("heights", "Você tem medo de altura?", "ch01_ep5_q_heights"),
)

define ch01_ep5_step_wheel = QuestionWheel(
    Question("reason", "Posso abrir histórico quando tem motivo?", "ch01_ep5_q_reason"),
    Question("her_history", "O que o seu histórico ia contar?", "ch01_ep5_q_her_history"),
    Question("wrong", "Eu fiz mal?", "ch01_ep5_q_wrong"),
    Question("climbed", "Por que você subiu, em vez de gritar lá de baixo?", "ch01_ep5_q_climbed"),
)

define ch01_ep5_stairs_wheel = QuestionWheel(
    Question("worst_of", "Terceiro pior de quantos?", "ch01_ep5_q_worst_of"),
    Question("photo", "E você tirou foto do quadro?", "ch01_ep5_q_photo"),
    Question("middle", "Como eu pego só o segundo e o terceiro?", "ch01_ep5_q_middle"),
    Question("raid", "Um dia você vem numa raid com a gente?", "ch01_ep5_q_raid"),
)

define ch01_ep5_corridor_wheel = QuestionWheel(
    Question("no_reason", "Por que você não abre histórico sem motivo?", "ch01_ep5_q_no_reason"),
    Question("regret", "Você já abriu e se arrependeu?", "ch01_ep5_q_regret"),
    ## Sem colchetes na pergunta: ela também vai para o Histórico, que leria [0] como variável.
    Question("one_or_slice", "O índice zero e uma fatia de um só dão a mesma coisa?", "ch01_ep5_q_one_or_slice"),
    Question("tell_zeca", "O que eu falo pro Zeca?", "ch01_ep5_q_tell_zeca"),
)

define ch01_ep5_places = (
    FreeTimePlace(_("Escada"), "lia", "ch01_ep5_stairs"),
    FreeTimePlace(_("Corredor"), "yara", "ch01_ep5_corridor"),
)

## Batidas do log de tempo do playtest
define CH01_EP5_BEAT_CROWN = "1.5 Escada, coroa errada e desafio A"
define CH01_EP5_BEAT_BRONZE = "1.5 Bronze apagado e desafio B"
define CH01_EP5_BEAT_ZECA = "1.5 Zeca, mural, tempo livre e gancho"

label ch01_ep5:
    call dj_run_city_morning("ch01_ep5", "ch01_cafe_wednesday") from after_ch01_ep5_morning
    call dj_run_episode_opening("ch01_ep5") from after_ch01_ep5
    $ dj_playtest.start_chapter(CH01_EP5_BEAT_CROWN)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — A escada. Falta a Revisão da Lia, opcional: depende do sorteio (D5 de plan-python-chapters).
    scene bg pixelneko_lobby with dissolve
    "A Lia segura uma escada. Eu seguro um cabo. Ninguém me disse pra que serve o cabo."
    "Encostado na parede, um gato de papelão de dois metros espera a vez dele, com três molduras vazias penduradas: ouro, prata e bronze."
    show lia excited at left with dissolve
    lia "É o Top 3 do jogo! Com moldura! A Dora queria rosto, o gato tem rosto, então já tamo com um terço pronto!"
    $ dj_open_chat("dora")
    chat_dora "Faltam 42 minutos 💛"
    $ dj_close_chat()
    mc "Por que 14h12?"
    show lia neutral
    lia "Ninguém sabe. Um dia ela pediu 14h13 e a gente ligou pra ver se ela tava bem."
    if ch00_lobby_focus == CH00_LOBBY_POSTER:
        "A escada fica bem embaixo do Dragão Estelar. Subo um degrau e bato a cabeça na asa esquerda."
        mc "Desculpa, asa. Você já pagou a minha passagem, e eu te trato assim."
    else:
        "A escada fica bem embaixo do Dragão Estelar. Daqui, ele parece estar lendo por cima do meu ombro."
        mc "Eu também não sei o que tô fazendo. Pode parar de olhar."
    "O notebook vai na plataforma, lá em cima. Então eu também vou."

    menu:
        "Você tá segurando firme?":
            show lia grin
            lia "Com as duas mãos!"
            "Escuto um copo sendo posto no chão."
            show lia neutral
            lia "...Agora com as duas mãos."
        "Se eu cair, diz que foi trabalhando.":
            show lia excited
            lia "Vou dizer que foi lutando!"
            mc "Contra o quê?"
            show lia neutral
            lia "Contra uma moldura. Vai ter que ser bonito do jeito que eu contar."
        "Sobe você, eu seguro.":
            "Ela sobe dois degraus. Olha pra baixo. Desce três."
            show lia panic
            lia "Eu sou uma pessoa de chão!"

    mc "A lista já vem do servidor em ordem. O campeão é o primeiro. Então é o número um."
    on_screen "top_players[[1]"
    "O telão pisca. Cai confete digital. Uma coroa desce devagar e pousa em cima de um nome."
    on_screen "1st place: Kaiten9"
    show lia excited
    lia "Que CERIMÔNIA! Eu quase aplaudi com a escada!"
    "Quarenta segundos depois, o fórum apita."
    on_screen "CometaRuim: oi. o campeão sou eu. tenho print. tenho pasta de print."
    mc "Eu coroei o segundo colocado."
    "Quarenta segundos de ouro. O segundo lugar já tinha mudado a bio."
    mc "Por que a lista começa no zero?"
    lia "Porque o primeiro ainda não andou nada! Ele tá em casa, de pijama!"
    "Imagino o campeão de pijama, com a coroa errada na cabeça de outro. Desço o olho pra regra."

    call dj_run_manga_panel("list_index") from after_list_index
    call dj_run_challenge("ch01_champion") from after_ch01_champion

    on_screen "1st place: CometaRuim"
    on_screen "CometaRuim: agora sim. perdoo. fecho a pasta."

    menu:
        "Pedir desculpas ao Kaiten9 no fórum.":
            on_screen "Kaiten9: relaxa. foi curto mas foi o melhor reinado da minha vida"
            show lia neutral
            lia "Ele não tirou a coroa da bio."
            mc "Deixa. Ela serviu nele."
        "Deixar as duas coroas até as 15h.":
            "O telão mostra duas coroas. Em um minuto o fórum já se dividiu em dois reinos."
            show lia excited
            lia "O do Kaiten9 já tem hino!"
        "Culpar o gato de papelão.":
            mc "Foi ele."
            "O gato não nega."
            show lia grin
            lia "Eu vi tudo! Foi ele e a cauda!"

    ## CENA 2 — Falta alguém
    $ dj_playtest.start_beat(CH01_EP5_BEAT_BRONZE)
    $ dj_open_chat("dora")
    chat_dora "Faltam 27 minutos 💛"
    $ dj_close_chat()
    "Moldura de ouro, acesa. Moldura de prata, acesa. A de bronze continua apagada."
    mc "Eu pedi os três! Do zero ao dois! Zero, um, dois!"
    on_screen "top_players[[0:2]"
    show lia neutral
    lia "Conta as molduras."
    "Conto. Conto de novo, apontando com o cabo. Ele enfim serve pra alguma coisa."
    mc "Duas. Uma pessoa caiu do meu pódio."
    show lia explaining
    lia "Caiu não! Ela tá na lista, inteirinha! A sua faca é que parou antes dela!"
    call dj_ask_questions("ch01_ep5_ladder_wheel", "Buscar o terceiro") from after_ch01_ep5_ladder_wheel
    mc "Tem alguém esperando do lado de fora da faca. Já vou, terceiro lugar."

    call dj_run_manga_panel("slice") from after_slice
    call dj_run_challenge("ch01_podium") from after_ch01_podium

    ## CENA 3 — Cinco e quarenta
    $ dj_playtest.start_beat(CH01_EP5_BEAT_ZECA)
    "A terceira moldura acende."
    on_screen "3rd place: ZecaPudim"
    "Meu pé procura um degrau que não existe."
    show lia panic
    lia "O gato! Abraça o GATO!"
    "Abraço o gato de papelão. Ele aguenta. É mais estável do que muita gente."
    mc "É o Zeca."
    show lia neutral
    lia "Que Zeca?"
    mc "Da minha guilda. A gente joga junto há três anos. Ele me deve uma poção."
    show lia excited
    lia "Você conhece um dos rostos! Como ele é?!"
    "Abro a boca."
    mc "...Ele gosta de pudim."
    show lia neutral
    "Três anos de conversa de madrugada. Eu não sei nem se Zeca é o nome dele."
    mc "Vou conferir as partidas. A Dora quer o prêmio certinho."
    $ dj_silence_bgm()
    "Abro o histórico. As partidas valem. São curtas e são todo dia. A primeira começa sempre às 5h40."
    "Às 6h02 a conexão cai. Às 6h04, volta. Todo dia."
    mc "O túnel."
    lia "Que túnel?"
    mc "Ele escreve 'túnel' no chat e some dois minutos. Eu achava que era uma gíria."
    "Ele joga no ônibus. 5h40, todo dia. Eu sempre disse 'dorme, Zeca'. Ele tava indo trabalhar."
    "Rolo mais uma tela. No domingo é outro horário. Rolo mais uma, pra ver o sábado."
    "Uma mão pousa na tampa do notebook e baixa devagar, até encostar nos meus dedos."
    show yara neutral at right with dissolve
    "É a Yara. Ela subiu quatro degraus pra isso. Eu não ouvi nenhum."
    yara "É dado. Também é uma pessoa no ônibus. Fecha."
    yara "Você ia olhar até onde?"

    menu:
        "Eu conheço ele.":
            yara "Conhece o jogador. O resto ele não te contou."
            "Penso no túnel. Ele me deu uma palavra. O horário fui eu que peguei."
        "Até demais.":
            yara "...Bom. Da próxima vez, para antes."
            mc "Antes quanto?"
            yara "Na linha do prêmio."
        "Terminar de fechar a tampa.":
            "Faz um clique pequeno."
            "Ela só tira a mão depois do clique."
            yara "O prêmio está certo. Era isso que você precisava saber."

    hide lia
    show yara neutral at left
    with dissolve
    call dj_ask_questions("ch01_ep5_step_wheel", "Voltar pro mural") from after_ch01_ep5_step_wheel

    ## CENA 4 — Quatorze e onze
    $ dj_play_bgm(DJ_BGM_OFFICE)
    show yara neutral at right
    show lia panic at left
    with dissolve
    lia "Gente, é lindo, mas são duas horas e cinco e tem três adultos numa escada de um!"
    "Descemos em ordem de cargo. Mando uma foto do mural pra Dora."
    hide yara
    $ dj_open_chat("dora")
    chat_dora "Amei! Dá pra ser menos retângulo?"

    menu:
        "Posso arredondar os cantos.":
            chat_dora "Isso! Um retângulo que perdoou alguém 💛"
            show lia neutral
            lia "Eu entendi essa frase. Tô com medo."
        "Menos retângulo como?":
            chat_dora "Mais abraço. 14h12 💛"
            "Olho a moldura. Tento imaginar onde ela dobraria os braços."
        "Mandar uma foto do gato de papelão." (is_action=True):
            chat_dora "ISSO. ERA ISSO."
            mc "É a mesma foto. Eu só dei um passo pra trás."

    $ dj_close_chat()
    "O gato vai pra frente do telão, segurando as três molduras. Aperto Enter com um minuto de sobra."
    on_screen "TOP 3 · CometaRuim · Kaiten9 · ZecaPudim"
    show lia excited at left
    show yara smug at right
    with dissolve
    yara "14h11. Sobrou um minuto. Não gasta com discurso."

    menu:
        "Obrigado por fechar o notebook.":
            "A Yara confere o relógio. Ela acabou de dizer a hora."
            show yara neutral
            yara "Cinquenta segundos."
        "Foto! Todo mundo com o gato!":
            lia "Eu fico com a pata!"
            "Na foto saem o gato, a Lia, metade de mim e, no canto, um rabo de cavalo indo embora."
        "Um minuto dá um café, Yara?":
            show yara neutral
            yara "Dá meio."
            hide yara with dissolve
            "Ela vai embora às 14h12 em ponto. Fico com a impressão de que andou mais devagar que o normal."
            show lia grin
            lia "Meio café! Eu demorei meses pra ganhar meio café!"

    hide yara
    show lia neutral at left
    with dissolve
    "O mural aparece no jogo também. Meu celular começa a pular."
    on_screen "ZecaPudim: QUEM FEZ ISSO??"
    on_screen "ZecaPudim: MEU NOME NUM TELAO"
    on_screen "ZecaPudim: tem um gato segurando meu nome. o gato eh ENORME"
    "A guilda inteira grita junto. Eu tô a três metros do gato."
    on_screen "ZecaPudim: e tu, sumiu? tá vivo?"

    menu:
        "Escrever: \"fui eu\"":
            on_screen "fui eu"
            "O cursor pisca no fim da frase. Apago de trás pra frente. O `f` é o último a sair."
        "Escrever: \"eu tô do lado do gato\"":
            on_screen "eu tô do lado do gato"
            "Ele ia perguntar por quê. E depois como. E depois desde quando. Apago."
        "Escrever: \"boa viagem amanhã cedo\"":
            on_screen "boa viagem amanhã cedo"
            "Olho a frase. Ele nunca me falou de viagem nenhuma. Essa eu apago mais rápido."

    on_screen "parabéns"
    on_screen "ZecaPudim: q seco kkkk. vlw. ve se aparece na raid"
    mc "{i}(Ele me deve uma poção. Eu devo um bom-dia.){/i}"
    "A Lia lê a palavra por cima do meu braço. Não pergunta. Me devolve o cabo."

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Depois das 14h12"), "ch01_ep5_places") from after_ch01_ep5_free_time

    ## GANCHO
    scene bg pixelneko_lobby with dissolve
    "Esqueci o carregador na plataforma da escada. Subo pela última vez."
    "Daqui de cima dá pra ler uma linha que ninguém lê do chão. Fica embaixo do Top 3, em letra miúda."
    on_screen "Server 7 · players: 1,200"
    mc "O servidor da guilda."
    "O número não se mexe. As luzes do lobby, sim: alguém está fechando as persianas."
    mc "Um eu sei que pega ônibus. Quem são os outros mil e duzentos?"

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep5_bond
    jump expression dj_next_episode_label("ch01_ep6")

label ch01_ep5_stairs:
    scene bg pixelneko_lobby with dissolve
    show lia grin at left with dissolve
    "Falta desmontar a escada. A Lia senta no primeiro degrau, o que dificulta."
    lia "Eu já fui Top 3, sabia? Num fliperama! De baixo pra cima!"
    call dj_ask_questions("ch01_ep5_stairs_wheel", "Voltar") from after_ch01_ep5_stairs_wheel
    return

label ch01_ep5_corridor:
    scene bg pixelneko_corridor with dissolve
    show yara neutral at left with dissolve
    "A Yara está no corredor, com meio café.{w=0.4} O copo é de café inteiro."
    yara "Você quer perguntar. Anda comigo."
    call dj_ask_questions("ch01_ep5_corridor_wheel", "Voltar") from after_ch01_ep5_corridor_wheel
    return

label ch01_ep5_q_stops_before:
    show lia explaining
    lia "O segundo número é onde a faca para, não o que ela corta! Começa neste, para antes daquele!"
    mc "Então o segundo número nunca vem junto."
    show lia grin
    lia "Nunca! Ele só segura a porta!"
    return

label ch01_ep5_q_last_number:
    show lia explaining
    lia "Um a menos que o total! Dez pessoas, o último é o nove!"
    mc "E se eu pedir o dez?"
    show lia panic
    lia "`IndexError`! É bater numa porta que não existe e a parede reclamar!"
    return

label ch01_ep5_q_unknown_size:
    show lia excited
    lia "Pede o `-1`! Ele conta de trás pra frente e te dá o último da fila!"
    mc "Então a lista tem porta dos fundos."
    return

label ch01_ep5_q_keeps_list:
    show lia neutral
    lia "Não. Você recebe um pedaço copiado, e a lista continua inteira."
    show lia grin
    lia "Queria que pizza fosse assim. Eu tentei. Não é."
    return

label ch01_ep5_q_heights:
    show lia neutral
    lia "De altura, não. Altura é parada. Eu tenho medo é do chão, que vem com vontade."
    "Ela segura a escada com um pouco mais de força.{w=0.4} Eu não tinha pedido."
    return

label ch01_ep5_q_reason:
    show yara explaining
    yara "Pode. Escreve o motivo antes. Abre só o que ele pede. Depois fecha."
    mc "E se eu não souber escrever o motivo?"
    show yara neutral
    yara "Então você já sabe."
    return

label ch01_ep5_q_her_history:
    "Ela desce um degrau."
    show yara neutral
    yara "Que eu durmo cedo."
    ## A Lia está ao pé da escada, fora da tela: o lado direito é da roda.
    lia "Eu tenho um e-mail seu das três e catorze!"
    show yara blush
    yara "Esse é outro histórico. Fecha esse também."
    return

label ch01_ep5_q_wrong:
    show yara neutral
    yara "Um pouco. Eu fechei e você não abriu de novo."
    mc "Eu fiquei com vontade."
    yara "Pergunta pra ele. Pessoa responde."
    return

label ch01_ep5_q_climbed:
    "Ela olha pra Lia. Olha pro lobby, onde passam três pessoas com copos."
    show yara neutral
    yara "Ninguém mais precisava ouvir."
    return

label ch01_ep5_q_worst_of:
    show lia neutral
    lia "De quarenta e um. Tinha um quadro com o meu nome. O dono achou que ia me motivar."
    mc "Motivou?"
    show lia grin
    lia "Eu treinei um mês! Caí pra segundo pior!"
    return

label ch01_ep5_q_photo:
    "Ela abre a carteira. A foto está lá, dobrada no meio, atrás do cartão do ônibus."
    show lia neutral
    lia "Tava escrito certo. Meu nome. Quase nunca escrevem."
    return

label ch01_ep5_q_middle:
    show lia explaining
    lia "Põe a faca pra começar mais tarde! O primeiro número não precisa ser zero!"
    mc "Começo no um e paro no três."
    show lia excited
    lia "E o campeão nem percebe, tá de pijama!"
    return

label ch01_ep5_q_raid:
    show lia excited
    lia "Vou! Eu curo todo mundo sem querer!"
    mc "O Zeca vai gostar de você."
    show lia neutral
    lia "...Aí você me apresenta. Do jeito normal, sem tabela."
    return

label ch01_ep5_q_no_reason:
    show yara neutral
    yara "Porque eu consigo."
    mc "Consegue não abrir?"
    yara "Consigo abrir. De qualquer um, a qualquer hora. Por isso."
    return

label ch01_ep5_q_regret:
    "Ela gira o copo até a costura ficar pra trás."
    show yara neutral
    yara "Uma vez. Descobri que era aniversário da pessoa. Passei o dia fingindo que não sabia."
    mc "E deu parabéns?"
    show yara smug
    yara "Às seis da tarde. Disse que tinha adivinhado."
    return

label ch01_ep5_q_one_or_slice:
    show yara explaining
    yara "Não. `[[0]` é a pessoa. `[[0:1]` é uma lista com uma pessoa dentro."
    mc "Parece igual."
    yara "Até você tentar falar com ela."
    return

label ch01_ep5_q_tell_zeca:
    show yara neutral
    yara "Eu cuido de servidor, não de amizade."
    "Ela anda seis passos."
    yara "Não deixa virar relatório. Fala antes."
    return
