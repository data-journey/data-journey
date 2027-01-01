## Capítulo 2, episódio 2.8 — Pizza quente
## Texto: openspec/specs/story-script/dialogue/ch02-ep8.md. Spec: openspec/changes/add-ch02-ep7-to-ep9/proposal.md

define ch02_ep8_lia_wheel = QuestionWheel(
    Question("what_inherits", "O que a ficha filha herda?", "ch02_ep8_q_what_inherits"),
    Question("why_super", "Pra que chamar o `super()`?", "ch02_ep8_q_why_super", opens=("alone",)),
    Question("alone", "Por que a filha não arruma tudo sozinha?", "ch02_ep8_q_alone"),
    Question("always_late", "Você sempre fica até tarde?", "ch02_ep8_q_always_late"),
)

define ch02_ep8_slices_wheel = QuestionWheel(
    Question("prove", "Suspeita tem que provar o quê?", "ch02_ep8_q_prove"),
    Question("before", "O que você queria ser antes daqui?", "ch02_ep8_q_before"),
    Question("who_is_y", "Quem é Y.?", "ch02_ep8_q_who_is_y"),
    Question("nine", "Tá com medo das nove?", "ch02_ep8_q_nine", opens=("seventh",)),
    Question("seventh", "Quer que eu confira a sétima?", "ch02_ep8_q_seventh"),
)

define ch02_ep8_places = (
    FreeTimePlace(_("Copa"), "lia", "ch02_ep8_break_room"),
    FreeTimePlace(_("Janela"), "lia", "ch02_ep8_window"),
)

## Como ele cuidou da luz com a Lia dormindo: às nove ela conta com o que sonhou
define CH02_LIGHT_WAVE = "wave"
define CH02_LIGHT_DARK = "dark"
define CH02_LIGHT_FOOT = "foot"

## Batidas do log de tempo do playtest
define CH02_EP8_BEAT_PIZZA = "2.8 Pizza, aceno e desafio A"
define CH02_EP8_BEAT_CALL = "2.8 Azeitonas, tempo livre e desafio B"
define CH02_EP8_BEAT_JUMP = "2.8 Três e sete"
define CH02_EP8_BEAT_HOOK = "2.8 Sexta, nove horas"

label ch02_ep8:
    $ renpy.dynamic("ch02_ep8_light")
    call dj_run_episode_opening("ch02_ep8") from after_ch02_ep8
    $ dj_playtest.start_chapter(CH02_EP8_BEAT_PIZZA)
    $ dj_play_bgm(DJ_BGM_NIGHT)

    ## CENA 1 — Y.
    scene bg pixelneko_corridor_night with dissolve
    "Quinta, onze da noite. Dentro do elevador tem um entregador. Dentro da caixa dele tem uma pizza."
    "Está paga. No nome de 'Y.'. A nota tem uma observação."
    on_screen "metade sem azeitona, a Lia separa e suja a mesa"
    show lia panic at left with dissolve
    lia "Quem é Y.?! Como Y. sabe da mesa?!"
    "O entregador também quer saber. Ninguém conta pra ele."

    scene bg pixelneko_data_room_night with dissolve
    show lia excited at left with dissolve
    "Ela abre a caixa em cima do teclado. Morde antes de eu achar os guardanapos."
    show lia panic
    lia "Ai! Ai, ai, ai!"
    mc "Queimou?"
    "Ela faz que sim, com os olhos cheios d'água. Não é de dor."
    show lia blush
    lia "Tá quente."
    lia "Pizza quente às onze da noite! Eu nem sei programar nessas condições!"
    "A gente come em pé. Lá embaixo, o prédio vai apagando andar por andar."
    "Aí apaga o nosso."
    show lights_out zorder 50 with dissolve
    lia "É o sensor! Se ninguém se mexe por dez minutos, ele acha que a gente morreu!"
    "Levanto um braço. Abano. A luz volta, desconfiada."
    hide lights_out with dissolve
    show lia grin
    lia "A gente reveza! Um digita, o outro acena pro teto!"
    "Dez minutos depois, é a minha vez. A Lia exige originalidade."

    menu:
        "Aceno de miss.":
            show lia excited
            lia "Cotovelo, cotovelo, punho, punho! Agora chora e agradece!"
            mc "Obrigado. Dedico à tomada."
            "A luz fica. O júri aprovou."
        "Me concede esta dança?":
            show lia blush
            "Ela põe a mão na minha. Um giro. No segundo, pisa no meu pé e no cabo do monitor. A luz fica. A tela morre."
            show lia panic
            lia "SALVOU?!"
            mc "Salvou. Eu acho. Não solta ainda."
            show lia blush
            lia "...É pelo arquivo, né?"
        "Invocação de dez giros.":
            mc "Braço pro alto, pulo, grito e fé."
            "A lâmpada pisca duas vezes antes de decidir."
            show lia grin
            lia "Brilhou! É rara! É lâmpada, mas é rara!"

    ## CENA 2 — Suspeita
    show lia explaining
    "Meia-noite. Trinta pedaços do script já voltaram pro lugar. O trigésimo primeiro é esquisito."
    "São contas. Têm tudo o que um jogador tem: nome, dias, país. E têm mais. Sem nível. Nascidas às três da manhã. Zero dia de jogo."
    show lia neutral
    lia "Fantasma! Vou chamar de fantasma!"
    mc "Fantasma já morreu. A gente não sabe nem se é culpado."
    mc "Suspeita?"
    "Ela mastiga a palavra junto com a borda."
    mc "Suspeita não é culpada. É só alguém que a gente ainda não perguntou direito."
    lia "Suspeita ainda pode ser inocente."
    show lia grin
    lia "Gostei! Eu também tô nessa categoria!"
    lia "Dez minutos até o próximo número. Pergunta!"
    call dj_ask_questions("ch02_ep8_lia_wheel", "Voltar pro código") from after_ch02_ep8_lia_wheel

    show lia explaining
    lia "Então: a suspeita é um `Player` com um bilhete! A gente não copia o molde. A gente faz ela nascer dele!"

    call dj_run_manga_panel("inheritance") from after_inheritance
    call dj_run_challenge("ch02_suspect_account") from after_ch02_suspect_account

    ## CENA 3 — A que está esfriando
    $ dj_playtest.start_beat(CH02_EP8_BEAT_CALL)
    scene bg pixelneko_data_room_night
    show lia grin at left with dissolve
    if ch02_method == CH02_METHOD_PAPER:
        "Eu desenhei a família no papel antes de digitar. `Player` em cima, `SuspectAccount` embaixo."
        lia "A Yara te contaminou! Tem até seta!"
    elif ch02_method == CH02_METHOD_RUN:
        "Eu rodei antes de pensar. Deu vermelho. Consertei. Rodei de novo."
        lia "Isso! Erra primeiro!"
    elif ch02_method == CH02_METHOD_HALF:
        "Metade da tampa da pizza tem regra, com seta. A outra metade tem molho."
        lia "É o nosso método! Meio Yara, meio eu!"
    "Uma e doze. O celular vibra embaixo de um guardanapo."
    $ dj_open_chat("yara")
    chat_yara "A pizza chegou?"

    menu:
        "Que pizza?":
            chat_yara "A que está esfriando."
            "Olho pra porta. Olho embaixo da mesa. Não tem Yara em lugar nenhum."
            chat_yara "Come."
        "Obrigado, Y.":
            "O 'digitando' acende e apaga duas vezes."
            chat_yara "Não sei do que você está falando. Come."
        "A Lia separou as azeitonas e sujou a mesa.":
            chat_yara "Eu avisei."
            "A mensagem some da tela. Chega outra no lugar."
            chat_yara "Não sei do que você está falando. Come."

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Madrugada, uma e meia"), "ch02_ep8_places") from after_ch02_ep8_free_time

    ## CENA 4 — Sem documento
    scene bg pixelneko_data_room_night with dissolve
    show lia explaining at left with dissolve
    "Duas da manhã. A Lia quer que o motivo entre junto, assim que a conta nasce. Ela escreve um `__init__` novo na filha."
    show lia panic
    lia "Cadê o nome dela?! Ela tinha nome agora há pouco!"
    "A conta agora tem um motivo. Não tem mais nome, nem dias. Só o motivo, sozinho no meio do nada."
    mc "A gente tirou o documento dela."
    show lia neutral
    lia "Acusada sem nem saber quem é. Não. Aqui não."

    call dj_run_manga_panel("super") from after_super
    call dj_run_challenge("ch02_call_mother") from after_ch02_call_mother

    scene bg pixelneko_data_room_night
    show lia neutral at left with dissolve
    "Duas e quarenta. Sobraram duas fatias, e nenhum dos dois quer ser quem começa o fim."
    call dj_ask_questions("ch02_ep8_slices_wheel", "Pegar uma fatia") from after_ch02_ep8_slices_wheel

    ## CENA 5 — Três e sete
    $ dj_playtest.start_beat(CH02_EP8_BEAT_JUMP)
    show lia grin
    "Três da manhã. O script novo roda sozinho, do começo ao fim. Num canto da tela, um contador de suspeitas."
    on_screen "suspects: 118"
    lia "Olha ele! Ele conta sozinho! Ele atualiza sozinho! Ele nem pergunta se eu tô bem!"
    "Minha vez de acenar. Levanto o braço. Abaixo o braço."
    $ dj_silence_bgm()
    on_screen "suspects: 458"
    show lia panic
    lia "Ué."
    mc "Não era cento e dezoito?"
    "O relógio do canto marca 3h07. Ela procura uma caneta. Procura um papel. Acha a tampa da pizza."
    show pizza_lid_marked at prop_center with dissolve
    "'118 → 458'. Com seta. E uma digital de molho, de assinatura."
    hide pizza_lid_marked with dissolve
    show lia sad
    lia "Pulou? Então sou eu contando dobrado. Quando é estranho, geralmente sou eu."

    menu:
        "Amanhã a gente confere.":
            lia "Amanhã é daqui a seis horas."
            mc "Amanhã cedo, então."
            show lia neutral
            lia "...Tá."
        "E se não for bug?":
            lia "Sempre é. Eu me conheço."
            "Ela diz isso com carinho. É a pior parte."
        "Guardar a tampa sem dizer nada." (is_action=True):
            "Encosto a tampa no meu monitor, de pé. Ela vê."
            show lia neutral
            lia "É lixo, isso."
            mc "Tá limpo desse lado."

    "Eu devia pensar melhor nisso. Estou pensando com a parte do cérebro que sobrou, e ela quer uma cama."
    show lia neutral
    "Falta uma coisa. Ela sobe até o topo do arquivo. `limit = None`. Três palavras depois do `#`."
    "Seleciona. Apaga."
    lia "Pronto. Um a menos."

    scene bg pixelneko_data_room_night with dissolve
    "Viro pra comemorar."
    scene cg ch02_cg1 with dissolve
    "Ela dormiu no meio de um `def`. Terminei a linha por ela. Era só um parêntese, mas eu caprichei."
    "Dez minutos. A luz vai apagar. Se eu acenar com força, a cadeira range."

    menu:
        "Acenar a cada dez minutos, bem devagar." (is_action=True):
            $ ch02_ep8_light = CH02_LIGHT_WAVE
            "Aceno como quem se despede de um navio. Um navio que está dormindo."
        "Deixar no escuro e digitar com a luz da tela." (is_action=True):
            $ ch02_ep8_light = CH02_LIGHT_DARK
            show lights_out zorder 50 with dissolve
            "A luz apaga. Sobra a tela, azul, e o barulho do teclado. Digito as vogais mais baixo."
            hide lights_out with dissolve
        "Acenar com o pé, sem parar de digitar." (is_action=True):
            $ ch02_ep8_light = CH02_LIGHT_FOOT
            "O pé vai. O pé volta. Lá pela sexta vez, ele desenvolve opinião própria."

    "A sala esfria. Ela encolhe um ombro, dormindo."

    menu:
        "O meu moletom." (is_action=True):
            "Agora quem treme sou eu. Digito mais rápido, pra fazer atrito."
            lia "...cinco estrelas..."
            mc "Dorme, Lia."
        "A faixa do evento." (is_action=True):
            "Ela fica embrulhada em `FELIZ 1 ANO`. Parece um presente que ninguém veio buscar."
            "Ela puxa a faixa até o queixo. Sobra só o `FELIZ`."
        "Plástico-bolha." (is_action=True):
            "Esquenta bem. Só tem um defeito."
            "Ploc."
            lia "...quem tá estourando pipoca..."
            "Passo quatro minutos sem mexer nem o rosto."

    "Três e meia. Salvo o arquivo. Salvo de novo, porque a Yara salvaria."

    ## A noite de Lia 2 cabe aqui: a padaria abre às seis, e o gancho é às nove
    call dj_play_bond_event from after_ch02_ep8_bond

    ## GANCHO
    $ dj_playtest.start_beat(CH02_EP8_BEAT_HOOK)
    scene bg pixelneko_data_room with dissolve
    $ dj_play_bgm(DJ_BGM_OFFICE)
    show lia neutral at left
    show yara neutral at right
    with dissolve
    "Sexta, nove horas. A Yara entra às oito e cinquenta e nove e espera um minuto do lado da mesa."
    "A Lia tem a marca do próprio punho na bochecha."
    if ch02_ep8_light == CH02_LIGHT_WAVE:
        lia "Sonhei com um limpador de para-brisa. Ele era tão educado."
    elif ch02_ep8_light == CH02_LIGHT_DARK:
        lia "Sonhei com o fundo do mar. Alguém digitava lá embaixo."
    else:
        lia "Sonhei com um semáforo. Ele tinha chulé."
    "Eu olho pro teto."
    yara "Nove horas."
    show lia grin
    lia "Tá pronto! Uma ficha, uma regra, nenhuma lista solta! E o 6.189 morreu!"
    "O script roda. Do começo ao fim. Verde. A Lia segura a minha manga."
    on_screen "total: 5152"
    yara "A Íris contou quantas?"
    mc "4.812. Recontou hoje, às oito. A lista do relatório fechou na quarta."
    "Quem chegou depois de quarta fica pro próximo relatório. O script sabe disso: ele olha o primeiro dia de jogo de cada um."
    show lia neutral
    "A Yara faz a conta sem olhar pro papel. Eu faço a conta olhando pra ela."
    yara "Trezentas e quarenta a mais."
    show lia sad
    "A Lia solta a minha manga."

    $ dj_playtest.finish_chapter()
    jump expression dj_next_episode_label("ch02_ep9")

label ch02_ep8_break_room:
    scene bg pixelneko_break_room_dim with dissolve
    show lia grin at left with dissolve
    "A copa está meio apagada. A Lia entra na área proibida, liga a cafeteira e faz uma reverência pra ela."
    "Eu paro na fita. A ponta do tênis encosta no dois."
    lia "Ninguém tá vendo! Pode pisar!"
    mc "A cafeteira tá."
    show lia neutral
    "Ela olha pra cafeteira. A cafeteira solta um vaporzinho."
    lia "...É. Melhor não."
    "Ela estica o braço com a caneca. Eu estico o meu. Faltam uns três dedos. A gente se inclina até dar."
    show lia blush
    lia "Cabe mais um metro amanhã. Eu falo com a Yara."
    return

label ch02_ep8_window:
    scene bg pixelneko_data_room_night with dissolve
    show lia neutral at left with dissolve
    "Da janela dá pra ver a cidade inteira dormindo. Sobraram três luzes."
    show lia explaining
    lia "A da esquerda é um bug de padaria! O forno só assa número par!"
    mc "A do meio perdeu uma vírgula. Tá procurando desde as dez."
    show lia grin
    lia "E a última?"
    "A última é uma janela pequena, lá no alto. Alguém passa na frente da luz, pra lá e pra cá."
    mc "Essa aí já resolveu. Só não sabe ainda."
    show lia neutral
    "A Lia levanta a mão e acena pra ela. Dez minutos depois, acena de novo. Pra luz deles não apagar."
    return

label ch02_ep8_q_what_inherits:
    show lia explaining
    lia "Tudo! Nome, data, o jeito de responder! Ela já nasce com a mochila da mãe cheia!"
    mc "Já nasce equipada. Que inveja. E pode pôr coisa nova?"
    show lia grin
    lia "Tem que pôr! Se for pra ser igual, usa a mãe!"
    return

label ch02_ep8_q_why_super:
    show lia explaining
    lia "É ligar pra mãe antes de sair de casa! 'Mãe, já pôs meu nome? E a data?'"
    mc "E se eu pular a ligação, como eu pulo tutorial?"
    show lia neutral
    lia "Sai com o bolso cheio de motivo e sem documento."
    return

label ch02_ep8_q_alone:
    show lia explaining
    lia "Porque a mãe já sabe! E se um dia ela mudar o jeito, muda num lugar só!"
    mc "Sem cópia."
    show lia neutral
    "Ela para de mastigar. Depois faz que sim, bem devagar."
    return

label ch02_ep8_q_always_late:
    show lia grin
    lia "Eu não fico! Eu só demoro pra ir!"
    mc "E quem acena pra você?"
    "Ela olha pro sensor no teto."
    show lia neutral
    lia "Ninguém, ué. Eu programo no escuro."
    return

label ch02_ep8_q_prove:
    show lia grin
    lia "Ela? Nada! Quem prova é a gente! Ela pode ficar sentadinha comendo pizza!"
    mc "E se a gente errar? Ser banido por engano é o pior jeito de sair de um jogo."
    show lia neutral
    lia "Por isso eu gostei do nome. Dá pra voltar atrás."
    return

label ch02_ep8_q_before:
    show lia excited
    lia "Astronauta! Depois sorveteira! Depois sorveteira no espaço!"
    mc "E o que deu errado?"
    show lia neutral
    lia "Tinha muita conta. Aí eu vim trabalhar com dados."
    return

label ch02_ep8_q_who_is_y:
    show lia grin
    lia "Yuri! Yolanda! Um iogurte muito rico!"
    mc "Que sabe das suas azeitonas."
    "Ela pega a nota do pedido e lê a observação. Já tinha lido duas vezes."
    show lia neutral
    lia "...Eu não sabia que ela reparava na mesa."
    return

label ch02_ep8_q_nine:
    show lia grin
    lia "Eu tô ótima! Tão ótima que já conferi a mesma linha seis vezes!"
    mc "E tava certa?"
    show lia neutral
    lia "Nas seis. É isso que tá me assustando."
    return

label ch02_ep8_q_seventh:
    show lia neutral
    "Ela vira o notebook pra mim. Leio até o fim, com o dedo na tela, do jeito que a Yara faz."
    mc "Tá certa."
    lia "...Sete."
    return
