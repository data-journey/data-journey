## Capítulo 2, episódio 2.7 — # depois eu arrumo
## Texto: openspec/specs/story-script/dialogue/ch02-ep7.md. Spec: openspec/changes/add-ch02-ep7-to-ep9/proposal.md

define ch02_ep7_lia_wheel = QuestionWheel(
    Question("why_class", "Pra que uma classe, se eu tenho quatro listas?", "ch02_ep7_q_why_class", opens=("level_changes",)),
    Question("level_changes", "E se o jogador mudar de nível?", "ch02_ep7_q_level_changes"),
    Question("look_alone", "Quer que eu olhe sozinho?", "ch02_ep7_q_look_alone"),
    Question("who_uses", "Quem usa esse script hoje?", "ch02_ep7_q_who_uses"),
    Question("pull_together", "Quer puxar o adesivo comigo?", "ch02_ep7_q_pull_together"),
)

define ch02_ep7_yara_wheel = QuestionWheel(
    Question("owned_function", "Método é função com dono?", "ch02_ep7_q_owned_function", opens=("self",)),
    Question("self", "E o `self`?", "ch02_ep7_q_self"),
    Question("was_bad", "Você achou ruim?", "ch02_ep7_q_was_bad"),
    Question("limit", "E esse `limit`?", "ch02_ep7_q_limit"),
    Question("no_fight", "Por que você não brigou com ela?", "ch02_ep7_q_no_fight"),
)

define ch02_ep7_places = (
    FreeTimePlace(_("Copa"), "lia", "ch02_ep7_break_room"),
    FreeTimePlace(_("Mesa da Yara"), "yara", "ch02_ep7_yara_desk"),
)

## Batidas do log de tempo do playtest
define CH02_EP7_BEAT_STICKER = "2.7 O adesivo e desafio A"
define CH02_EP7_BEAT_COMMENT = "2.7 O comentário e a leitura"
define CH02_EP7_BEAT_METHOD = "2.7 A ficha responde (desafio B)"
define CH02_EP7_BEAT_HOOK = "2.7 Cola, tempo livre e gancho"

label ch02_ep7:
    call dj_run_episode_opening("ch02_ep7") from after_ch02_ep7
    $ dj_playtest.start_chapter(CH02_EP7_BEAT_STICKER)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — O adesivo
    scene bg pixelneko_data_room with dissolve
    "Quinta, dez da manhã. Puxo uma cadeira até a mesa da Lia."
    show lia grin at left
    show yara neutral at right
    with dissolve
    mc "Bom dia."
    lia "BOM DIA! Ha! Bom! Dia!"
    "Ela ri do bom-dia. Ri da cadeira. Nunca vi uma cadeira fazer tanto sucesso."
    mc "Eu preciso abrir aquele arquivo."
    lia "Arquivo! Que palavra, né? Ar-qui-vo! Ha! Vamos embora?"
    "O notebook dela está fechado. Tem um adesivo novo, de gato, colado metade na tampa e metade na base."
    "É um lacre. Ela lacrou o computador com um gato."
    show lia excited
    lia "Tá um dia lindo pra passeio! Ou lanche! Ou simulado de incêndio, que é um passeio com sirene!"

    menu:
        "O passeio.":
            "Damos a volta na mesa. Ela me apresenta a impressora, a planta e a janela. Quarenta segundos depois, a cadeira de novo."
            show lia neutral
            lia "...Na minha cabeça era mais comprido."
        "O lanche.":
            "Ela parte um biscoito em duas metades e come as duas, uma de cada vez, muito devagar."
            mc "Em jogo, comida some num clique e ainda cura. Acabou?"
            show lia grin
            lia "Tem o farelo ainda!"
        "O simulado.":
            show lia panic
            lia "Fogo! Todo mundo pra fora! Deixem os pertences! Deixem o NOTEBOOK!"
            yara "A saída é pro outro lado."
            show lia neutral
            "A Lia para. Dá meia-volta. Senta."

    hide yara
    show lia neutral at left
    with dissolve
    "A mão dela está em cima do adesivo. Não puxa. Só está em cima."
    call dj_ask_questions("ch02_ep7_lia_wheel", "Esperar ela puxar") from after_ch02_ep7_lia_wheel

    show lia neutral
    "Ela puxa. Devagar, como quem tira curativo de outra pessoa. O gato sai inteiro, menos uma orelha."
    "A tampa abre."
    "Quatro listas soltas. Nomes, níveis, países, datas. O primeiro nome é do primeiro nível, que é do primeiro país. Enquanto ninguém respirar perto."
    mc "E se faltar um item numa delas?"
    show lia panic
    lia "Aí todo mundo anda uma casa! O jogador da linha nove ganha o país do dez! Já aconteceu! Um bebê virou nível noventa!"
    "Rolo a tela. Mais embaixo, o script pega quem chegou e soma com quem ficou."
    on_screen "4812 + 1377 = 6189"
    mc "Achei o 6.189."
    show lia neutral
    lia "Oi, 6.189."
    show lia explaining
    lia "Classe! A gente precisa de uma classe! Cada jogador com a mochila dele! Ninguém anda casa nenhuma!"

    call dj_run_manga_panel("class") from after_class
    call dj_run_challenge("ch02_player_mould") from after_ch02_player_mould

    ## CENA 2 — A linha que sobra
    $ dj_playtest.start_beat(CH02_EP7_BEAT_COMMENT)
    scene bg pixelneko_data_room
    show lia grin at left with dissolve
    "Quatro listas viraram uma ficha. A Lia até encostou na cadeira. Aí eu subo pra ver o que sobrou em cima."
    on_screen "limit = None  # depois eu arrumo"
    show lia panic
    "`None` eu já conheço. É o nada, com nome. Então: nenhum limite. E depois ela arruma."
    "Não tem data no 'depois'."

    menu:
        "Não ler em voz alta.":
            "Rolo mais uma linha, com cara de quem não viu."
            show lia neutral
            lia "...Você leu."
            mc "Li o quê?"
            "Ela me empurra um biscoito sem olhar. Acho que é suborno. Acho que é obrigada."
        "Depois quando?":
            show lia grin
            lia "É uma data flutuante! Ela vem chegando! Tô sentindo que esse ano sai!"
            mc "De quando é isso?"
            show lia neutral
            lia "...Do ano passado."
        "Eu escrevi um desses ontem.":
            "Não escrevi. Ela sabe que não escrevi."
            show lia neutral
            lia "Onde?"
            mc "Num arquivo que você não conhece."
            "Ela põe um biscoito na minha mão e fecha os meus dedos em volta. Não fala mais nada sobre o assunto."

    if ch00_lia_reply == CH00_LIA_REPLY_COVER:
        show lia grin
        lia "No primeiro dia você falou 'que bug?'. Agora são vários."
    elif ch00_lia_reply == CH00_LIA_REPLY_CURIOUS:
        show lia grin
        lia "No primeiro dia você quis saber. Pronto. O Ctrl+V. Satisfeito?"
    elif ch00_lia_reply == CH00_LIA_REPLY_KIND:
        show lia neutral
        lia "No primeiro dia você disse que todo mundo tem um. Esse é o meu."

    show lia neutral
    lia "Era noite de entrega. A pizza já tava fria. Eu achei uma resposta num fórum."
    mc "Boa?"
    show lia grin
    lia "Tinha dois votos! Um era meu, mas o outro era de alguém muito sério!"
    mc "Você votou antes de testar?"
    lia "Votei de gratidão! Ela foi a única que me respondeu naquela noite!"
    show lia neutral
    "Ela continua. Conta do prazo, do fórum, da cor do fórum. O comentário tinha três palavras. A Lia precisou de umas quatrocentas."
    "No meio delas, fecha a camisa até o último botão."
    show lia panic
    lia "Nossa, que calor!"

    ## CENA 3 — Até a última linha
    hide lia
    show lia neutral at right
    show yara neutral at left
    with dissolve
    "A Yara puxa a cadeira do outro lado. Não pergunta nada. Põe o dedo na primeira linha."
    yara "Eu leio até o fim. Sempre."
    "O dedo desce. Linha um. Linha dois. Passa pelas listas. Passa pela soma. Para no `limit`. Continua."
    "A Lia assiste à própria sentença. Com um biscoito na mão, parado a meio caminho da boca."
    "Última linha. A Yara abre a boca."
    show lia panic
    lia "É meu! Fui eu! Era de noite! Eu sei!"
    yara "Não perguntei de quem é. Perguntei quanto tempo."
    mc "Você ainda não tinha perguntado."
    "Ela abre a agenda. Destampa a caneta."
    yara "Quanto tempo?"

    menu:
        "Um mês?":
            yara "Não olhei pra você."
            show lia neutral
            "A Lia solta o ar pelo nariz. É a primeira risada de hoje que ela não ensaiou."
        "Depende. Vai ter pizza?":
            yara "Não."
            show lia neutral
            lia "...Existe prazo sem pizza?"
            "A Yara anota uma coisa pequena na agenda e vira a página antes de eu ler."
        "Não responder. Olhar para a Lia.":
            "Olho pra Lia. A Yara também. Ninguém empurra."
            show lia neutral
            lia "Vocês tão me olhando como se eu soubesse."
            mc "Você sabe."

    show lia neutral
    lia "Amanhã. Às nove."
    "Ela escuta o que acabou de dizer."
    show lia panic
    lia "Eu refaço. Eu. Eu?"
    mc "A gente."
    show lia blush
    "Ela vira pra mim tão rápido que o biscoito finalmente cai."

    menu:
        "Eu digito, você manda.":
            lia "Eu mando?"
            show lia grin
            lia "Então a primeira ordem é me devolver o biscoito!"
        "Você digita, eu busco café.":
            show lia grin
            lia "A dois metros!"
            mc "Eu grito o pedido."
        "A gente começa pela linha um.":
            show lia panic
            lia "Pela dois! A um me conhece!"

    yara "Sexta, nove horas. Anotado."
    "Ela escreve. Sem ponto de exclamação. Dá pra ver que pensou no assunto."
    hide lia with dissolve
    "A Lia saiu pra encher o copo d'água. O copo já estava cheio."
    call dj_ask_questions("ch02_ep7_yara_wheel", "Ir atrás da Lia") from after_ch02_ep7_yara_wheel

    ## CENA 4 — A ficha responde
    $ dj_playtest.start_beat(CH02_EP7_BEAT_METHOD)
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "A Lia volta. O copo está ainda mais cheio. Ela anda como quem carrega uma bomba."
    yara "Três relatórios usam isto. Como cada um decide quem voltou?"
    show lia explaining
    lia "Um conta mais de um dia! O outro conta a partir de um! O terceiro..."
    "Ela abre o terceiro. Lê. Fecha."
    show lia neutral
    lia "O terceiro conta sexta-feira."
    mc "Só sexta?"
    lia "Eu tava animada com a sexta."
    show yara explaining
    yara "A regra vai pra dentro da ficha. Uma só. Quem quiser saber, pergunta pra ela."

    call dj_run_manga_panel("method") from after_method
    call dj_run_challenge("ch02_player_answers") from after_ch02_player_answers

    ## CENA 5 — Cola de adesivo
    $ dj_playtest.start_beat(CH02_EP7_BEAT_HOOK)
    scene bg pixelneko_data_room
    show lia neutral at left with dissolve
    "Meio-dia. A ficha responde sozinha. A Lia passa a unha na tampa do notebook, onde morava o gato."
    $ dj_open_chat("random_memes")
    chat_lia "alguém sabe tirar cola de adesivo de notebook? é pra uma amiga!!"
    chat_yara "Álcool. Amanhã às nove."

    menu:
        "Sua amiga tá bem?":
            chat_lia "ela tá ótima!! ela mandou dizer que tá ótima!!"
            show lia grin
            "Do outro lado da mesa, a amiga levanta o polegar sem tirar os olhos da tela."
        "Passa óleo de cozinha.":
            chat_yara "Em notebook, não."
            chat_lia "define 'não'!!"
            "Um cheiro de batata frita atravessa a sala. A Yara se levanta."
        "Deixa a marca. Ela já é da casa.":
            "A Lia passa o dedo no quadradinho grudento da tampa. Gruda. Ela descola e passa de novo."
            chat_lia "vou perguntar pra minha amiga!"

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Quinta, hora do almoço"), "ch02_ep7_places") from after_ch02_ep7_free_time

    ## GANCHO
    scene bg pixelneko_data_room_night with dissolve
    $ dj_play_bgm(DJ_BGM_NIGHT)
    show lia neutral at left with dissolve
    "Onze da noite. A Yara foi pra casa às oito, depois de ajeitar a minha cadeira, a da Lia e uma que estava vazia."
    "O script está em pedaços na tela. Trinta e um pedaços. A gente numerou."
    lia "Ele era feio, mas era um só."
    mc "Agora ele é feio em partes. É mais fácil de carregar."
    "Ela vai responder. Não responde."
    $ dj_silence_bgm()
    $ dj_play_sfx(DJ_SFX_ELEVATOR)
    "No fim do corredor, o elevador apita. Ninguém chamou."
    show lia panic
    lia "...Você pediu alguma coisa?"
    mc "Não. Você?"
    "A porta começa a abrir."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch02_ep7_bond
    jump expression dj_next_episode_label("ch02_ep8")

label ch02_ep7_break_room:
    scene bg pixelneko_break_room with dissolve
    show lia neutral at center with dissolve
    "A Lia está sentada numa cadeira virada pra parede. A um palmo da parede."
    mc "O que você tá fazendo?"
    lia "Olhando a vista."
    "Viro outra cadeira. Sento do lado. É uma parede bege. Tem uma bolha na tinta, no canto."
    mc "É bonita essa parte."
    show lia grin
    lia "Aquela bolha é o lago!"
    mc "E aquele prego?"
    show lia neutral
    lia "É uma pessoa que leu o arquivo inteiro e não brigou comigo. Ela tá ali parada. Eu não sei o que ela quer."
    "Dividimos um sanduíche de frente pro lago. O prego não se mexe."
    lia "...Acho que ela só tá ali."
    return

label ch02_ep7_yara_desk:
    scene bg pixelneko_data_room with dissolve
    show yara neutral at left with dissolve
    "A Yara está com o arquivo da Lia aberto de novo. O dedo está parado na linha quarenta."
    mc "Achou outro problema?"
    yara "Não."
    "O dedo não sai do lugar."
    yara "Aqui ela evita ler a lista duas vezes. Ninguém pediu. Poupou metade do tempo."
    mc "Isso é bom?"
    show yara blush
    yara "É engenhoso."
    "Ela diz a palavra como quem devolve uma carteira achada na rua."
    mc "Posso contar pra ela?"
    show yara neutral
    yara "Não. Ela vai enfeitar."
    "Ela fecha o arquivo. Antes, marca a linha quarenta. Com um gatinho de asteriscos."
    return

label ch02_ep7_q_why_class:
    show lia explaining
    lia "Quatro listas são quatro amigos no shopping! Um para pra ver tênis e pronto, ninguém mais se acha!"
    mc "E a classe? Pra mim, classe é guerreiro ou mago."
    lia "É o molde da ficha! Cada jogador sai dali com a própria mochila: nome, nível, país e data!"
    return

label ch02_ep7_q_level_changes:
    show lia neutral
    lia "Muda na mochila dele. Só na dele."
    "Ela olha pro notebook fechado. Desconfio que lá dentro ninguém ganhou mochila."
    return

label ch02_ep7_q_look_alone:
    show lia panic
    lia "Não! Aí eu fico no corredor imaginando a sua cara!"
    mc "Minha cara é boa."
    show lia neutral
    lia "É. Ela conta tudo."
    return

label ch02_ep7_q_who_uses:
    show lia grin
    lia "Só o relatório do evento! Toda semana! Há meses! Na frente do Bento!"
    "Cada exclamação sai menor que a anterior."
    show lia neutral
    lia "E nunca deu erro. Eu devia ter achado estranho."
    return

label ch02_ep7_q_pull_together:
    show lia neutral
    lia "No três."
    mc "Um. Dois."
    show lia blush
    "No dois, ela segura a minha mão no lugar. Ficamos parados no dois por um tempo."
    return

label ch02_ep7_q_owned_function:
    show yara explaining
    yara "É função que mora na ficha. Você não explica de quem está falando. Ela já sabe."
    mc "Habilidade que já vem no personagem. E se eu deixar do lado de fora?"
    show yara neutral
    yara "Cada relatório inventa a sua. E nenhum concorda com o outro."
    return

label ch02_ep7_q_self:
    show yara explaining
    yara "É a ficha apontando pra si mesma."
    mc "Tipo eu na segunda, na frente do Bento."
    show yara smug
    yara "Com menos projetor."
    return

label ch02_ep7_q_was_bad:
    show yara neutral
    yara "Achei cansado."
    mc "O código?"
    "Ela olha pro corredor por onde a Lia foi."
    return

label ch02_ep7_q_limit:
    show yara neutral
    yara "Sobra. O relatório nem usa. Apaga."
    "Anoto na lista do que apagar, entre uma linha em branco e um gatinho feito de asteriscos."
    return

label ch02_ep7_q_no_fight:
    show yara neutral
    yara "Ela já fez isso sozinha. Deu pra ouvir daqui."
    "Ela muda o marcador da agenda para o dia de amanhã."
    yara "E briga não cabe até as nove."
    return
