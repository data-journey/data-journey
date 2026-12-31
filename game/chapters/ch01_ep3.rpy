## Capítulo 1, episódio 1.3 — Trinta mil e cinquenta aplausos
## Texto: openspec/specs/story-script/dialogue/ch01-ep3.md. Spec: openspec/changes/add-ch01-ep3/proposal.md

define ch01_ep3_table_wheel = QuestionWheel(
    Question("glued", "Por que ele grudou em vez de somar?", "ch01_ep3_q_glued", opens=("erase",)),
    Question("erase", "Então eu apago as aspas?", "ch01_ep3_q_erase"),
    Question("type", "Dá pra ver na tela se é texto ou número?", "ch01_ep3_q_type"),
    Question("bento", "Você já errou na frente do Bento?", "ch01_ep3_q_bento"),
    Question("stay", "E se a gente ficar aqui embaixo?", "ch01_ep3_q_stay"),
)

define ch01_ep3_yara_wheel = QuestionWheel(
    Question("equals", "== e = são coisas diferentes?", "ch01_ep3_q_equals", opens=("at_least",)),
    Question("at_least", "E o >=?", "ch01_ep3_q_at_least"),
    Question("knew", "Você sabia antes de eu falar?", "ch01_ep3_q_knew"),
    Question("cost", "Quanto custa um número errado?", "ch01_ep3_q_cost"),
    Question("yours", "Você já leu um número errado em voz alta?", "ch01_ep3_q_yours"),
)

define ch01_ep3_party_wheel = QuestionWheel(
    Question("listening", "Ele tá ouvindo a gente?", "ch01_ep3_q_listening"),
    Question("any_text", "O int() converte qualquer texto?", "ch01_ep3_q_any_text"),
    Question("pale", "Você ficou branca lá embaixo. Tudo bem?", "ch01_ep3_q_pale"),
)

define ch01_ep3_window_wheel = QuestionWheel(
    Question("ends_in", "Em quê?", "ch01_ep3_q_ends_in"),
    Question("check", "Como eu confiro antes de ler?", "ch01_ep3_q_check"),
    Question("why_me", "Por que me escalou pra ler, se eu cheguei ontem?", "ch01_ep3_q_why_me"),
)

define ch01_ep3_places = (
    FreeTimePlace(_("Sala de reunião"), "lia", "ch01_ep3_party"),
    FreeTimePlace(_("Janela do corredor"), "yara", "ch01_ep3_window"),
)

## `ch01_bad_news`: o Bento lembra disto no 1.9 e no 4.5
define CH01_BAD_NEWS_DIRECT = "direct"
define CH01_BAD_NEWS_JOKE = "joke"
define CH01_BAD_NEWS_PRIVATE = "private"

## Batidas do log de tempo do playtest
define CH01_EP3_BEAT_MEETING = "1.3 Reunião, aplausos e desafio A"
define CH01_EP3_BEAT_TELL = "1.3 Contar ao Bento e desafio B"
define CH01_EP3_BEAT_CAKE = "1.3 Bolo, tempo livre e gancho"

label ch01_ep3:
    call dj_run_city_morning("ch01_ep3", "ch01_cafe_tuesday") from after_ch01_ep3_morning
    call dj_run_episode_opening("ch01_ep3") from after_ch01_ep3
    $ dj_playtest.start_chapter(CH01_EP3_BEAT_MEETING)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — A caixinha
    scene bg pixelneko_meeting_room with dissolve
    "Ensaiei no elevador. Subi e desci três vezes. Uma moça da Arte já sabe o número de cor."
    "A sala tem uma mesa comprida, seis cadeiras diferentes e, bem no centro, sozinha, uma caixinha de som."
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "A Yara está sentada de frente pra caixinha. A Lia também. As duas olham nos olhos dela. Ela não tem olhos, tem um botão."
    bento "Bom dia, time! Que energia boa! Opa, tem uma respiração nova aí!"
    yara "É o [player_name]. Ele respira antes de falar."
    show lia grin
    lia "Dá um oi! Olha pra ela, senão ele percebe!"

    menu:
        "Bom dia, senhor Bento.":
            bento "Senhor! Só o meu dentista me chama assim!"
            lia "Pronto. Você acabou de envelhecer o CEO."
        "Acenar.":
            "Aceno. Pra uma caixa."
            yara "Ele acenou."
            bento "Eu acenei de volta!"
        "Oi. Eu sou o ex-VISITOR.":
            bento "O VISITOR! Eu lembro! Você tá mais alto!"
            "Procuro a câmera na sala.{w=0.4} Não tem câmera."

    show lia neutral
    yara "Uma pauta. Gemas vendidas nas duas lojas, em milhares. Ele lê o total."
    "Ontem a Yara me passou os dois valores. Fui eu que pedi a soma ao Python. Ele respondeu na hora, sem reclamar de nada."
    "Levanto. Ninguém tinha levantado. Agora é tarde pra sentar."
    mc "Total de gemas vendidas, em milhares: trinta mil e cinquenta."
    on_screen "total = 30050"
    bento "Trinta MIL?!"
    "A caixinha treme na mesa. Do outro lado alguém bate palma. Depois mais alguém. Depois, uma corneta."
    bento "Eu vou encomendar um bolo! Já encomendei! Eu tô com dois telefones!"

    menu:
        "Obrigado. Obrigado, gente.":
            "Faço uma reverência pequena. A mesa bate na minha testa."
            bento "Humilde! Adorei!"
        "Olhar o papel outra vez.":
            "Trinta mil e cinquenta. Continua lá. Não sei por que achei que ele ia sair."
            yara "Continua olhando."
        "Bater palma junto.":
            "Bato palma pra mim mesmo. Na quarta batida, reparo que a Yara está com as mãos no colo."
            show lia grin
            lia "Eu tô batendo com o pé! Tô segurando um copo!"

    "Sento. No rodapé da folha, bem miúdas, estão as duas lojas."
    on_screen "Store A: 300"
    on_screen "Store B: 50"
    "Trezentos. Cinquenta. Refaço nos dedos.{w=0.5} Sobra dedo."
    $ dj_silence_bgm()
    mc "{i}(A última conta que eu fiz sozinho foi dez mais vinte e cinco. Deu certo. Eu devia ter me aposentado ali.){/i}"
    "Novo segundo lugar no meu ranking de silêncios: o que tem palmas. Só eu tô ouvindo."

    ## CENA 2 — Embaixo da mesa
    hide yara
    show lia neutral at center
    "Puxo a manga da Lia por baixo da mesa. Mostro o rodapé."
    "Ela lê. Engole o riso. Perde a cor. Nessa ordem."
    $ dj_play_bgm(DJ_BGM_OFFICE)
    show lia panic
    lia "Quem juntou isso?!"
    mc "Eu pedi pra ele somar."
    show lia neutral
    lia "Pediu com o quê?"
    mc "Com o sinal de mais! Tem outro?"
    show lia panic
    lia "Ele não somou, ele GRUDOU! O Python viu dois textos e fez um trenzinho!"
    bento "Vocês preferem recheio de morango ou de doce de leite?"
    yara "Tanto faz, Bento."
    "Ela diz isso olhando pra gente. Abrimos o notebook no meu colo, embaixo da mesa. Duas testas, um teclado."
    show lia neutral at left
    call dj_ask_questions("ch01_ep3_table_wheel", "Consertar") from after_ch01_ep3_table_wheel
    show lia neutral at center
    mc "Então pro computador isso não é dinheiro. É... literatura."
    lia "E das curtas. Transforma em número antes que alguém gaste!"
    "Em cima, o Bento soletra 'trinta mil' pra confeitaria."

    call dj_run_manga_panel("types_int") from after_types_int
    call dj_run_challenge("ch01_total_gems") from after_ch01_total_gems

    on_screen "total = 350"
    "Trezentos e cinquenta. Emagreceu tanto que eu quase não reconheço."
    show lia neutral
    lia "É ele. O outro era fantasia."

    ## CENA 3 — Alguém precisa falar
    $ dj_playtest.start_beat(CH01_EP3_BEAT_TELL)
    bento "Time, vela de número: dourada ou azul?"
    show lia neutral at right
    show yara neutral at left
    with dissolve
    "Saímos de baixo da mesa. A Yara já entendeu. Cruza os braços. Ela não olha pra caixinha, olha pra mim."
    mc "Eu li um número. Era a minha única tarefa. Tinha cinco algarismos."
    yara "Devia ter três."
    mc "Você não vai contar pra ele?"
    "Ela põe um dedo na caixinha e a empurra pela mesa. Dois palmos. Até parar na minha frente."
    yara "O número é seu."

    menu:
        "Na lata.":
            $ ch01_bad_news = CH01_BAD_NEWS_DIRECT
            mc "Bento, é 350. Eu li errado em voz alta."
            bento "Uau! Que direto! Doeu!"
            mc "Quer que eu repita?"
            bento "Não, não! Entrou inteiro!"
        "Com piada.":
            $ ch01_bad_news = CH01_BAD_NEWS_JOKE
            mc "A boa notícia é que o bolo ainda serve, se a gente mexer nas velas."
            "O Bento ri antes de entender. Ri mais devagar.{w=0.5} Para."
            bento "...Mexer quanto?"
            mc "Tira duas. É 350. Eu li errado."
        "Em particular.":
            $ ch01_bad_news = CH01_BAD_NEWS_PRIVATE
            scene bg pixelneko_corridor with dissolve
            "Peço cinco minutos. Pego a caixinha no colo, saio pro corredor e fecho a porta com o pé."
            bento "Por que você me carregou?"
            mc "Porque é 350. Eu li errado, e eu não queria falar isso de longe."
            scene bg pixelneko_meeting_room
            show yara neutral at left
            show lia neutral at right
            with dissolve
            "Ele fica quieto no meu braço. É quentinho. Levo ele de volta e ponho no lugar, virado pra frente."

    bento "Trezentos e cinquenta. Tá. Tá bom! Ainda bem que o financeiro só ia gastar isso depois do almoço!"
    "Ninguém ri. A Lia faz a conta de quanto era 'isso' e se senta."
    yara "O número errado levou aplauso. Repara nisso."
    bento "Mas batemos a meta? Sim ou não?"
    mc "A meta era quinhentos, então a gente chegou bem per—{w=0.2}{nw}"
    bento "Sim ou não?"
    lia "Ele só ouve essas duas. A gente já tentou 'depende'. Ele perguntou se 'depende' é um sim."
    show yara explaining
    yara "O Python é igual. Compara o total com a meta. Ele responde `True` ou `False`."
    "Ponho o notebook em cima da mesa. Desta vez, onde todo mundo vê."

    call dj_run_manga_panel("comparison") from after_comparison
    call dj_run_challenge("ch01_goal_check") from after_ch01_goal_check

    on_screen "goal_reached = False"
    mc "Não, Bento. Não batemos."
    "Nenhuma palma. Dá pra ouvir a geladeira do andar de baixo."
    bento "...Tem como o `False` ser mais animado?"
    show yara neutral
    yara "Não."
    bento "Justo! Obrigado, gente. Vou ali olhar pela janela um pouquinho."
    hide lia with dissolve
    call dj_ask_questions("ch01_ep3_yara_wheel", "Ajudar com as cadeiras") from after_ch01_ep3_yara_wheel

    ## CENA 4 — Três velas
    $ dj_playtest.start_beat(CH01_EP3_BEAT_CAKE)
    scene bg pixelneko_meeting_room with dissolve
    "Três da tarde em ponto. A porta abre e entra um bolo do tamanho de uma impressora. Ninguém teve coragem de cancelar."
    on_screen "3 0 0 5 0"
    "As velas estão tortas. O número também."
    show yara neutral at left
    show lia neutral at right
    with dissolve
    lia "Licença. Cirurgia."
    "Ela arranca duas velas com a ponta dos dedos, põe as outras na ordem errada, olha de longe e troca de novo."
    on_screen "3 5 0"
    show lia excited
    lia "Pronto! O primeiro bolo com correção publicada!"
    "Os dois zeros vão pro bolso da camisa dela, com glacê e tudo."

    menu:
        "Você vai guardar isso?":
            lia "Claro! Um dia você precisa de um zero às onze da noite e tá tudo fechado!"
            yara "São velas."
            show lia neutral
            lia "Hoje são velas."
        "Tem glacê escorrendo no bolso.":
            "Ela olha. Passa o dedo. Prova."
            show lia neutral
            lia "Baunilha. Eu sempre achei que zero fosse de limão."
        "São os meus zeros. Cuida bem deles.":
            "Ela para de rir e abotoa o bolso. Confere o botão duas vezes."
            show lia neutral
            lia "Deixa comigo."
            show lia panic
            lia "Não que eu durma com essa camisa! Durmo! Mas não por isso!"

    show lia grin
    lia "Zero nunca se joga fora! Uma hora falta!"
    mc "Quem corta?"
    yara "Quem leu."
    "O primeiro pedaço cai em pé. É um sinal, mas não sei de quê."

    menu:
        "Para a Yara.":
            "Ela come de pé, sem comentar, de frente pra parede."
            mc "Tá bom?"
            yara "É bolo."
            "O prato volta raspado. Dá pra ler a marca embaixo do esmalte."
        "Para a Lia.":
            "Ela corta o pedaço no meio e me devolve a metade com mais cobertura."
            show lia excited
            lia "Comissão!"
            mc "Comissão é você que recebe."
            show lia grin
            lia "Então eu tô péssima de negócio! Come!"
        "Para a caixinha.":
            "Ponho o prato na frente dela, com garfo."
            bento "Que silêncio é esse? É o bolo? Me descreve o bolo."
            yara "Baunilha. Dois andares."
            bento "Mais devagar."

    hide yara
    show lia neutral at left
    $ dj_open_chat("general")
    chat_bento "Erramos por 29.700! 😅 Transparência é tudo! 💪"

    menu:
        "Fui eu. Tem bolo na sala de reunião.":
            chat_bento "Assumiu e serviu! 👏"
            "Em dois minutos aparecem catorze pessoas na sala. Nenhuma pergunta do número."
        "Em minha defesa, li certinho o número errado.":
            chat_yara "Confirmo. Boa dicção."
            chat_lia "ela ELOGIOU a dicção. salva isso"
        "Da próxima vez eu confiro antes.":
            chat_bento "Próxima vez! 🥳 Já tem próxima vez!"
            "A Yara reage com um polegar. Passo dois minutos virando o celular pra ter certeza de que é pra cima."

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Vinte minutos com um bolo enorme"), "ch01_ep3_places") from after_ch01_ep3_free_time

    ## GANCHO
    scene bg pixelneko_meeting_room
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "A luzinha da caixinha acende."
    bento "Gente? Eu ainda tô aqui. Antes de desligar, me digam só uma coisa."
    $ dj_silence_bgm()
    "Não tem emoji na voz dele. Eu não sabia que dava pra ouvir isso."
    bento "Quantas pessoas jogam o nosso jogo?"
    "A Lia olha pra Yara. A Yara olha pro bolo."
    mc "Tem um número no telão do lobby."
    yara "Tem."
    "Ela não diz qual."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep3_bond
    jump expression dj_next_episode_label("ch01_ep4")

label ch01_ep3_party:
    scene bg pixelneko_meeting_room with dissolve
    show lia grin at left with dissolve
    "A Lia liga um cabo na caixinha. Sai uma música de elevador, com muito baixo."
    lia "Agora o Bento é uma caixa de festa! Ele não sabe. Ele ia adorar."
    call dj_ask_questions("ch01_ep3_party_wheel", "Voltar") from after_ch01_ep3_party_wheel
    return

label ch01_ep3_window:
    scene bg pixelneko_corridor with dissolve
    show yara neutral at left with dissolve
    "A Yara está na janela, com um guardanapo e uma caneta. Ela faz conta em guardanapo."
    yara "Trinta mil errado, por um dia. Quer saber no que ia dar?"
    call dj_ask_questions("ch01_ep3_window_wheel", "Voltar") from after_ch01_ep3_window_wheel
    return

label ch01_ep3_q_glued:
    show lia explaining
    lia "Porque os dois vieram com aspas! Com aspas é texto. E texto mais texto dá texto comprido!"
    mc "E sem aspas?"
    show lia grin
    lia "Aí é número! O sinal é o mesmo, muda quem tá dos lados!"
    return

label ch01_ep3_q_erase:
    show lia neutral
    lia "De dois valores, dá. De dois mil, você fica velhinho nessa mesa."
    show lia explaining
    lia "Melhor pedir pro Python converter. Entra a palavra 'trezentos', sai a quantia!"
    return

label ch01_ep3_q_type:
    show lia panic
    lia "No `print`, não! Sai igualzinho! É gêmeo mau de novela!"
    show lia explaining
    lia "Pergunta com `type`. Se ele falar `str`, é texto. Se falar `int`, é número inteiro."
    mc "Eu perguntei tudo pra ele, menos o que ele era."
    return

label ch01_ep3_q_bento:
    show lia neutral
    lia "Chamei ele de mãe."
    "Nós dois olhamos pra cima. Pela borda da mesa dá pra ver uma pontinha da caixinha."
    lia "Ele respondeu 'oi, filha'. A reunião continuou."
    return

label ch01_ep3_q_stay:
    show lia excited
    lia "Dá! Eu já almocei aqui! Pega sinal e ninguém pede nada!"
    "Uma caneta cai do nosso lado. É da Yara.{w=0.4} Ela não abaixa pra pegar. Só espera."
    return

label ch01_ep3_q_equals:
    show yara explaining
    yara "Um igual guarda. Dois perguntam."
    mc "E se eu trocar, dentro de um `if`?"
    show yara smug
    yara "O Python se recusa a rodar. É a cortesia dele."
    return

label ch01_ep3_q_at_least:
    show yara explaining
    yara "Maior ou igual. Quem chega em quinhentos cravado também bate a meta."
    mc "Eu aceitaria até o quinhentos passando mal."
    return

label ch01_ep3_q_knew:
    show yara neutral
    yara "Percebi no quarto algarismo."
    mc "E não me parou?"
    "Ela alinha uma cadeira que já estava alinhada."
    yara "Você parou."
    return

label ch01_ep3_q_cost:
    show yara smug
    yara "Esse? Um bolo."
    mc "Então saiu barato."
    show yara neutral
    yara "Esse alguém percebeu."
    return

label ch01_ep3_q_yours:
    "Ela procura a tampa da caneta. A caneta não tem tampa, é de apertar."
    show yara neutral
    yara "Pergunta outra coisa."
    return

label ch01_ep3_q_listening:
    show lia neutral
    lia "Não, com o cabo ele some."
    bento "Que música boa, gente!"
    "A Lia puxa o cabo. Olha pro cabo.{w=0.5} Põe o cabo dentro do bolo."
    return

label ch01_ep3_q_any_text:
    show lia explaining
    lia "Só o que tem cara de número inteiro! `'300'` ele come. `'trezentos'` ele cospe!"
    mc "E com um espaço sobrando?"
    show lia excited
    lia "Nas pontas ele perdoa! Ele teve uma mãe melhor que a do `print`!"
    return

label ch01_ep3_q_pale:
    "Ela desenha uma estrada no glacê com o garfo."
    show lia neutral
    lia "Quando dá ruim em público, eu sempre acho que fui eu. Mesmo sentada. Mesmo quieta."
    mc "Hoje fui eu."
    show lia grin
    lia "É, foi ótimo! Digo, sinto muito!"
    return

label ch01_ep3_q_ends_in:
    show yara explaining
    yara "O financeiro compra servidor. O servidor chega. Ninguém usa. Todo mês vem a conta de luz de uma sala vazia."
    mc "E de quem é a culpa?"
    yara "Da sala, ela não reclama."
    return

label ch01_ep3_q_check:
    show yara explaining
    yara "Faz a conta por cima. Trezentos mais cinquenta. Se vier trinta mil, senta."
    mc "Eu tava em pé."
    show yara smug
    yara "Eu notei."
    return

label ch01_ep3_q_why_me:
    "Ela dobra o guardanapo em quatro. Abre. Dobra de novo na mesma marca."
    show yara neutral
    yara "Porque você ia olhar pro papel depois. Tem gente que lê e guarda."
    return
