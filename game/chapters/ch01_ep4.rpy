## Capítulo 1, episódio 1.4 — Sentimos sua falta
## Texto: openspec/specs/story-script/dialogue/ch01-ep4.md. Spec: openspec/changes/add-ch01-ep4/proposal.md

define ch01_ep4_desk_wheel = QuestionWheel(
    Question("elif", "Quando eu uso elif e não outro if?", "ch01_ep4_q_elif", opens=("else",)),
    Question("else", "E o que cai no else?", "ch01_ep4_q_else"),
    Question("two_days", "Quem decidiu que dois dias é perdido?", "ch01_ep4_q_two_days"),
    Question("you_play", "Você joga?", "ch01_ep4_q_you_play", opens=("your_name",)),
    Question("your_name", "Ele te chamou pelo nome.", "ch01_ep4_q_your_name"),
)

define ch01_ep4_chair_wheel = QuestionWheel(
    Question("and_or", "and e or: qual é o mais chato?", "ch01_ep4_q_and_or"),
    Question("quit_game", "Você já desistiu de um jogo?", "ch01_ep4_q_quit_game"),
    Question("common", "Entrar e não jogar é comum?", "ch01_ep4_q_common"),
    Question("my_cake", "Por que você tá segurando o meu bolo?", "ch01_ep4_q_my_cake"),
)

define ch01_ep4_servers_wheel = QuestionWheel(
    Question("starlight", "Isso é Starlight?", "ch01_ep4_q_starlight"),
    Question("build", "Quer uma dica de build?", "ch01_ep4_q_build"),
    Question("order", "Se eu inverter a ordem do if e do elif, muda muito?", "ch01_ep4_q_order"),
    Question("hidden", "Por que você joga escondida?", "ch01_ep4_q_hidden"),
)

define ch01_ep4_pantry_wheel = QuestionWheel(
    Question("dream", "E o sonho, é o quê?", "ch01_ep4_q_dream"),
    Question("both_true", "or com as duas verdadeiras funciona?", "ch01_ep4_q_both_true"),
    Question("quiet", "Você ficou quieta quando a Yara falou de aparecer.", "ch01_ep4_q_quiet"),
)

define ch01_ep4_places = (
    FreeTimePlace(_("Sala de servidores"), "yara", "ch01_ep4_servers"),
    FreeTimePlace(_("Copa"), "lia", "ch01_ep4_pantry"),
)

## Batidas do log de tempo do playtest
define CH01_EP4_BEAT_DESK = "1.4 Mesa da Yara, o fora e desafio A"
define CH01_EP4_BEAT_GYM = "1.4 Sócio da academia e desafio B"
define CH01_EP4_BEAT_AWAY = "1.4 Texto novo, tempo livre e gancho"

label ch01_ep4:
    call dj_run_episode_opening("ch01_ep4") from after_ch01_ep4
    $ dj_playtest.start_chapter(CH01_EP4_BEAT_DESK)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — Quarenta centímetros
    scene bg pixelneko_data_room with dissolve
    "Ninguém visita a mesa da Yara. Até a planta dela cresce virada pra parede."
    "Hoje ela me cedeu uma ponta. Uma fileira de post-its amarelos marca onde eu acabo."
    show yara neutral at center with dissolve
    yara "Quarenta centímetros. É mais do que a Lia tem."
    mc "Quanto a Lia tem?"
    yara "Um aviso."
    "Ponho a minha caneca na mesa. Ela olha a caneca. Pega uma régua."
    "Três centímetros pra fora. Ela empurra a caneca de volta com a régua e mede de novo."

    menu:
        "Desculpa. Ela é curiosa.":
            yara "Educa."
            "Viro a alça pra dentro. A caneca fica com cara de castigo."
        "E esse cotovelo aqui, tem visto?":
            "O cotovelo dela está do meu lado. Dois centímetros. Ela olha pra ele como se fosse de outra pessoa."
            show yara blush
            yara "...Manutenção."
            "O cotovelo fica mais um minuto. A manutenção é demorada."
        "Colar um post-it na caneca: `VISITOR`.":
            "A Yara lê. Tira o post-it. Escreve embaixo, em letra menor, e cola de volta."
            on_screen "VISITOR (até sexta)"
            mc "{i}(Pra caneca ela deu prazo. Pra mim também. Acho que a gente é colega.){/i}"

    show yara neutral
    yara "O Bento perguntou quantas pessoas jogam. Você vai responder."
    mc "Eu? Depois de hoje de manhã?"
    yara "Por causa de hoje de manhã."
    "Ela abre a regra que o jogo usa. É velha. São duas linhas."
    on_screen "logged in today or yesterday -> ACTIVE"
    on_screen "else -> LOST"
    mc "Entrou ontem ou hoje, ativo. Senão, perdido. Achei justo."
    "Quem some dois dias, some. Eu já expulsei gente da guilda por menos. O cara estava no hospital. Ele voltou, a gente fez as pazes."
    "Embaixo da regra tem um botão: mandar a campanha de retorno pra todos os `LOST`. O texto é meu. Escrevi no almoço."
    yara "Vai apertar?"
    mc "De manhã eu acabei com uma festa. Agora eu vou trazer gente de volta."
    "Aperto. Me sinto um farol."

    ## CENA 2 — O fora
    "Um celular vibra em cima da mesa. Do lado de cá da fronteira. É o meu."
    $ dj_silence_bgm()
    on_screen "We miss you, [player_name]! Come back! {font=[gui.text_font]}♥{/font}"
    on_screen "Status: LOST"
    "A Yara lê de cabeça pra baixo. O rosto dela não muda. Dá pra ver o trabalho que isso dá."
    "Levei um fora do jogo. Com o meu próprio texto. Tinha até um coraçãozinho que eu achei de bom gosto."

    menu:
        "Responder: \"Voltei!\"":
            yara "O sistema não lê. Eu li."
            mc "E o que você achou?"
            show yara smug
            yara "Carente. Mas pontual."
        "Quem escreveu isso?":
            "A resposta vem da bancada, do outro lado da sala."
            lia "Um cara muito carente!"
            mc "Ele tava inspirado!"
        "Apagar rápido.":
            yara "Fica no log."
            mc "Pra sempre?"
            yara "Noventa dias."
            mc "É mais do que eu durei."

    $ dj_play_bgm(DJ_BGM_OFFICE)
    mc "Eu tô aqui desde o beta e o sistema me jogou fora em dois dias."
    show yara neutral
    yara "O sistema fez o que mandaram. Quem mandou?"
    if ch00_first_rule == CH00_RULE_SELL_COMMON:
        mc "O 'resto' da regra. No domingo ele quase levou a espada. Hoje levou a mim."
    else:
        mc "O `else`. No domingo ele ia triturar uma espada lendária. Agora quem caiu no 'resto' fui eu."
    "Eu não abro o jogo desde domingo cedo. Passei as duas noites com um caderno, estudando pra trabalhar nele."
    "Rio.{w=0.5} Depois paro. Na tela continua escrito `LOST`."
    mc "Se eu não sou mais jogador e ainda não sou funcionário, eu sou o quê?"

    menu:
        "Jogador em pausa.":
            yara "Pausa tem botão de voltar."
            mc "O meu tá embaixo de um livro de Python."
        "Estagiário em teste.":
            "Ela pega um dos post-its da fronteira e cola um centímetro mais pra lá."
            yara "Tava torto."
            "Meço com os olhos. Quarenta e um."
        "Um erro de classificação.":
            show yara smug
            yara "Esse eu sei consertar."
            mc "O erro ou eu?"
            yara "Abre o editor."

    show yara neutral at left
    show lia excited at right
    with dissolve
    yara "Os três cabem. É pra isso que existe mais de um `if`."
    lia "E você não abandonou o jogo! Você entrou nele pela porta dos fundos! Aqui tem bolo!"
    yara "Lia. O aviso."
    "A Lia recua a cadeira. O aviso é um papel na parede com o nome dela e uma seta apontando pra longe."
    hide lia with dissolve
    call dj_ask_questions("ch01_ep4_desk_wheel", "Abrir o editor") from after_ch01_ep4_desk_wheel
    show yara explaining
    yara "Duas respostas não bastam. Um dia fora é uma coisa. Uma semana é outra. Depois disso, outra."
    mc "E ninguém vira 'perdido' por ir dormir."
    show yara neutral
    yara "Escreve."

    call dj_run_manga_panel("algo_if_else") from after_ch01_ep4_algo_if_else
    call dj_run_challenge("ch01_player_status") from after_ch01_player_status

    on_screen "[player_name]: RESTING"
    mc "Descansando. O sistema acha que eu tô descansando."
    "Eu estou suando em cima de um caderno há dois dias. Mas aceito."
    yara "Quem descansa não recebe mais carta de despedida. São uns milhares a menos."

    ## CENA 3 — O sócio da academia
    $ dj_playtest.start_beat(CH01_EP4_BEAT_GYM)
    "Desço a lista pra ver quem ficou `ACTIVE`. Uma linha me segura."
    on_screen "last login: today · matches: 0 · ACTIVE"
    mc "Essa conta entrou hoje. Tá ativa. Mas nunca jogou uma partida. Nenhuma."
    "Um barulho de rodinha atravessa a sala. A Lia chega de ré, sentada, empurrando o chão com um pé."
    show yara neutral at right
    show lia excited at left
    with dissolve
    lia "Eu ouvi 'nenhuma partida'! Esse caso é meu!"
    "A cadeira para em cima da fronteira. Um post-it gruda na rodinha."
    yara "Você está em território meu."
    show lia grin
    lia "Eu tô no post-it! Post-it é zona internacional!"
    show lia excited
    lia "E esse aí entrou na academia, tirou foto e saiu! Isso é atleta?!"

    menu:
        "Foto não é treino.":
            lia "Obrigada! Cadê o suor dele?"
            yara "Cadê a partida dele."
            show lia grin
            lia "É a mesma frase, só que a dela tem crachá!"
        "Coitado. Vai ver ficou com vergonha.":
            show lia neutral
            lia "...Já fiquei com vergonha na academia. Passei meia hora lendo o extintor."
            yara "E treinou?"
            lia "Sei apagar fogo de óleo."
        "E se ele jogar amanhã?":
            yara "Amanhã ele é ativo."
            mc "Sem mágoa?"
            yara "É um `if`. Ele não lembra de ontem."

    hide yara with dissolve
    call dj_ask_questions("ch01_ep4_chair_wheel", "Fechar a regra") from after_ch01_ep4_chair_wheel
    show lia neutral at left
    show yara neutral at right
    with dissolve
    mc "Então entrar não conta."
    yara "Aparecer nunca contou."
    "A Lia ia responder.{w=0.4} Ela tira o post-it da rodinha e alisa ele no joelho."
    show yara explaining
    yara "Login recente e pelo menos uma partida. As duas. Se faltar uma, não é jogador, é visita."

    call dj_run_manga_panel("and_or_not") from after_and_or_not
    call dj_run_challenge("ch01_active_player") from after_ch01_active_player

    $ dj_playtest.start_beat(CH01_EP4_BEAT_AWAY)
    on_screen "active = recent_login and has_played"
    show lia excited
    lia "A academia acaba de perder um sócio!"
    mc "Já dá pra responder ao Bento?"
    show yara neutral
    yara "Já dá pra medir. Antes a régua era de borracha."
    "Ela lê a minha regra até o fim. Volta uma linha. Lê de novo. São duas linhas."
    yara "Passa."
    "No canto do quadro branco, em letra velha, está escrito `LOST`. Ela apaga com a mão, sem procurar o apagador."
    on_screen "AWAY"
    mc "Por que trocou a palavra?"
    "Ela encaixa a caneta no suporte. Confere se encaixou."
    yara "Falta o texto novo da campanha. Sem coração."

    menu:
        "Seu lugar continua aqui.":
            "A Yara lê. Fica mais tempo na frase do que a frase pede."
            yara "Cabe numa linha. Pode ir."
        "Volta quando der. O Dragão não morde.":
            show lia panic
            lia "Morde, sim! É a passiva dele!"
            mc "'Volta quando der. Traz armadura.'"
            show yara smug
            yara "Informativo."
        "Dormiu bem?":
            yara "Parece que a gente estava olhando."
            "Penso em milhares de pessoas acordando com isso no celular."
            mc "...'Bom descanso.' Eu troco pra 'bom descanso'."

    hide yara
    show lia neutral at left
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

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("O fim do expediente"), "ch01_ep4_places") from after_ch01_ep4_free_time

    ## GANCHO
    scene bg pixelneko_data_room with dissolve
    "Seis e um. Meu celular vibra. Meu primeiro reflexo é achar que fui mandado embora de novo."
    $ dj_open_chat("dora")
    chat_dora "Oi! O Bento quer provar que tem gente de verdade no jogo 💛"
    chat_dora "Pensei em algo mais *uau*. Com rostos. Amanhã, até as 14h12."
    mc "Rostos de quem?"
    chat_dora "Isso! Exatamente isso!"
    $ dj_close_chat()
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "Ela sai da conversa. Mostro a tela pra Lia e pra Yara."
    show lia panic
    lia "Quatorze e DOZE?"
    yara "A regra você já tem. Agora arruma um rosto."
    mc "Eu passei a tarde descobrindo quem conta como jogador. Alguém aqui já viu a cara de um?"

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep4_bond
    jump expression dj_next_episode_label("ch01_ep5")

label ch01_ep4_servers:
    scene bg pixelneko_server_room with dissolve
    "Vou atrás de um cabo. A Yara está sentada no chão, atrás de uma fileira de máquinas, com o celular na mão e o som quase no zero."
    show yara neutral at left with dissolve
    "Quase. Eu reconheço essa musiquinha em qualquer lugar. É a da vitória."
    call dj_ask_questions("ch01_ep4_servers_wheel", "Voltar") from after_ch01_ep4_servers_wheel
    return

## Falta a Revisão da Lia, opcional e sem pontos: depende do sorteio (D5 de plan-python-chapters).
label ch01_ep4_pantry:
    scene bg pixelneko_break_room with dissolve
    show lia neutral at left with dissolve
    "A Lia está sentada no balcão, com um copo em cada mão. Um deles é meu. Ela não diz qual."
    lia "Eu tenho uma teoria. Dormir é fazer login em outro servidor."
    call dj_ask_questions("ch01_ep4_pantry_wheel", "Voltar") from after_ch01_ep4_pantry_wheel
    return

label ch01_ep4_q_elif:
    show yara explaining
    yara "Vários `if`: ele testa todos. Com `elif`, para no primeiro que servir."
    mc "Tipo recepcionista que acha a sua ficha e fecha a gaveta."
    yara "E procura de cima pra baixo. A ordem é sua."
    return

label ch01_ep4_q_else:
    show yara neutral
    yara "Tudo o que você não pensou."
    mc "Eu. Eu caio."
    return

label ch01_ep4_q_two_days:
    show yara neutral
    yara "Alguém, antes do lançamento. Ninguém aqui dormia. Dois dias parecia muito."
    mc "E ninguém mexeu depois?"
    yara "Funcionava. Ninguém olha o que funciona."
    return

label ch01_ep4_q_you_play:
    show yara neutral
    yara "Não."
    "O celular dela acende. Um gatinho de Starlight avisa que a energia encheu."
    show yara blush
    yara "Propaganda."
    return

label ch01_ep4_q_your_name:
    "Ela vira o celular pra baixo com a ponta da régua, sem encostar nele."
    show yara neutral
    yara "Propaganda personalizada. Você mesmo fez isso ontem."
    return

label ch01_ep4_q_and_or:
    show lia explaining
    lia "O `and`! Ele só libera se as duas coisas forem verdade! O `or` libera com uma, o `or` é porteiro de primo!"
    mc "E o `not`?"
    show lia grin
    lia "O `not` é do contra! Você fala 'chovendo', ele fala 'não chovendo' e sai sem guarda-chuva!"
    return

label ch01_ep4_q_quit_game:
    show lia neutral
    lia "De um. De fazendinha. Esqueci as vacas por um mês e fiquei com vergonha de voltar."
    mc "Vaca de jogo não lembra."
    lia "Eu abri uma vez, só pra espiar. Elas tavam todas de costas."
    return

label ch01_ep4_q_common:
    show lia grin
    lia "Comum? Eu sou sócia de três academias!"
    "A Yara não ri. Escreve um número num papel e põe a caneca em cima."
    return

label ch01_ep4_q_my_cake:
    show lia panic
    lia "É prova! Do caso!"
    "A prova tem uma mordida nova."
    return

label ch01_ep4_q_starlight:
    show yara blush
    yara "É um teste de carga."
    mc "Nível 12?"
    show yara neutral
    yara "A carga é pequena."
    return

label ch01_ep4_q_build:
    show yara neutral
    yara "Não jogo."
    "Três segundos de ventilador."
    yara "...Hipoteticamente. Escudo ou cura?"
    mc "Hipoteticamente, cura. Escudo só depois do quinze."
    return

label ch01_ep4_q_order:
    show yara explaining
    yara "Se o teste do 'até sete dias' vier primeiro, quem entrou hoje também cai nele."
    mc "Porque hoje também é menos que sete."
    yara "Ele para no primeiro que serve. O mais apertado vai em cima."
    return

label ch01_ep4_q_hidden:
    "O celular apaga na mão dela. Ela não acende de volta."
    show yara neutral
    yara "Aqui dentro eu sei quanto custa cada partida. É difícil torcer olhando a conta."
    return

label ch01_ep4_q_dream:
    show lia explaining
    lia "É servidor de teste! Por isso a sua escola tem uma piscina no telhado e ninguém reclama!"
    mc "E quando a gente acorda sem lembrar?"
    show lia neutral
    lia "Limparam os logs."
    return

label ch01_ep4_q_both_true:
    show lia explaining
    lia "Funciona! O `or` quer pelo menos uma. Se vierem as duas, ele põe mais água no feijão!"
    mc "E o `and` com nenhuma?"
    show lia grin
    lia "`False`! E ele ainda bate a porta!"
    return

label ch01_ep4_q_quiet:
    "Ela toma um gole de um copo. Depois, do outro."
    show lia neutral
    lia "Eu apareço todo dia, sabe? Às vezes eu fico pensando se isso conta."
    mc "Você brigou por um cara que não jogou nenhuma partida. Contou pra ele."
    show lia grin
    lia "...Esse era o seu copo. Os dois eram, agora."
    return
