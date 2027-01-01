## Capítulo 2, episódio 2.2 — O empate
## Texto: openspec/specs/story-script/dialogue/ch02-ep2.md. Spec: openspec/changes/add-ch02-ep2/proposal.md

## Como ele montou o ranking (default em game/state/player_state.rpy). 2.8 e 6.1 lembram.
define CH02_METHOD_PAPER = "paper"
define CH02_METHOD_RUN = "run"
define CH02_METHOD_HALF = "half"

define ch02_ep2_both_wheel = QuestionWheel(
    Question("one_sentence", "O que é `lambda`, em uma frase?", "ch02_ep2_q_one_sentence", opens=("no_name",)),
    Question("no_name", "Por que ela não tem nome?", "ch02_ep2_q_no_name"),
    Question("teachers", "Quem ensinou vocês?", "ch02_ep2_q_teachers"),
    Question("disagree", "Vocês sempre discordam?", "ch02_ep2_q_disagree"),
    Question("both", "E se eu quiser ficar com as duas?", "ch02_ep2_q_both"),
)

define ch02_ep2_note_wheel = QuestionWheel(
    Question("changes_list", "Ordenar muda a lista de verdade?", "ch02_ep2_q_changes_list"),
    Question("full_tie", "E se dois empatarem até na chegada?", "ch02_ep2_q_full_tie"),
    Question("against_friend", "Você já teve que decidir contra um amigo?", "ch02_ep2_q_against_friend", opens=("worth_it",)),
    Question("worth_it", "E valeu a pena?", "ch02_ep2_q_worth_it"),
    Question("whose_note", "O post-it é pra mim ou pra você?", "ch02_ep2_q_whose_note"),
)

define ch02_ep2_places = (
    FreeTimePlace(_("Copa"), "lia", "ch02_ep2_break_room"),
    FreeTimePlace(_("Mesa da Yara"), "yara", "ch02_ep2_yara_desk"),
)

## Batidas do log de tempo do playtest
define CH02_EP2_BEAT_RULE = "2.2 Papel, teclado e desafio A"
define CH02_EP2_BEAT_TIE = "2.2 O post-it e desafio B"
define CH02_EP2_BEAT_FLAGS = "2.2 Bandeirinhas e Zeca"
define CH02_EP2_BEAT_HOOK = "2.2 Tempo livre e gancho"

label ch02_ep2:
    call dj_run_episode_opening("ch02_ep2") from after_ch02_ep2
    $ dj_playtest.start_chapter(CH02_EP2_BEAT_RULE)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — Papel e teclado
    scene bg pixelneko_data_room with dissolve
    "Três da tarde. A lista da Dora está na minha tela, e o primeiro lugar tem quarenta pontos."
    on_screen "1st place: 40"
    "O segundo tem oito mil. Já consigo ouvir o abaixo-assinado."
    show yara neutral at left with dissolve
    "Uma folha de papel aparece na minha frente. Em branco. A Yara põe uma caneta em cima, alinhada com a borda."
    yara "Primeiro a regra. Quem ganha, e por quê. Depois o código."
    show lia excited at right with dissolve
    "Do outro lado, alguém já está digitando no meu teclado. Por cima do meu braço."
    lia "Primeiro roda! Aí a gente vê o que saiu e descobre o que tava perguntando!"
    show yara neutral
    yara "Você começa pela resposta e sai procurando a pergunta."
    show lia grin
    lia "E acho! Toda vez! Às vezes acho até outra, melhor!"
    "As duas explicam ao mesmo tempo. Uma em cada ouvido."
    "Concordo com a cabeça para a esquerda. Concordo para a direita. De longe deve parecer um tique."

    ## A única escolha do episódio que paga pontos: 2 em qualquer opção
    menu:
        "Começar pela regra, no papel.":
            $ ch02_method = CH02_METHOD_PAPER
            $ add_affinity(CH00_MENTOR_YARA, 2)
            "Escrevo: 'Ganha quem fez mais pontos'. Sublinho. Parece óbvio, agora que está escrito."
            show yara smug
            yara "Óbvio é o que ninguém anota."
            "Ela pega a folha de volta, dobra em quatro e guarda no bolso da jaqueta. Era só um rascunho."
        "Rodar primeiro e ver no que dá.":
            $ ch02_method = CH02_METHOD_RUN
            $ add_affinity(CH00_MENTOR_LIA, 2)
            "Aperto. Sai uma coisa torta. A Lia aplaude a coisa torta."
            show lia excited
            lia "Olha! Já sabemos uma coisa que não é!"
            "Ela empurra a própria cadeira pra mim e continua em pé, pulando de um pé pro outro. A cadeira está quente."
        "Meio a meio: uma linha de regra, uma rodada.":
            $ ch02_method = CH02_METHOD_HALF
            $ add_shared_affinity(("yara", "lia"), 1)
            "Escrevo meia regra. Rodo meio código. Nenhuma das duas metades fica de pé sozinha."
            show yara neutral
            yara "Faltou metade da regra."
            show lia neutral
            lia "Faltou metade da graça."
            "Elas se olham. Acho que acabaram de concordar. Ninguém comenta."

    "Uma em cada ouvido. Faço as perguntas olhando pro monitor, que é neutro."
    call dj_ask_questions("ch02_ep2_both_wheel", "Pegar o papel e o teclado") from after_ch02_ep2_both_wheel

    show yara explaining
    yara "Começa pequeno. Só os pontos, sem as fichas. Põe em ordem."

    call dj_run_manga_panel("sorted") from after_sorted
    call dj_run_challenge("ch02_sort_points") from after_ch02_sort_points

    "Lindo. Nove mil no topo, o resto descendo atrás. Uma escada."
    on_screen "[[9120, 8790, 8450, 8450, 40]"
    mc "Pronto. O primeiro lugar é o... 9120."
    show lia neutral
    lia "Parabéns, 9120. Sobe aqui pra pegar o seu prêmio, 9120."
    "Ninguém sobe. Um número não sobe em lugar nenhum."

    ## CENA 2 — O post-it
    $ dj_playtest.start_beat(CH02_EP2_BEAT_TIE)
    "Abro as fichas de verdade, com nome. Dois jogadores têm 8450. Os dois querem o terceiro lugar, e só tem um."
    "Leio o primeiro nome. Não conheço."
    "Leio o segundo."
    on_screen "ZecaPudim: 8450"
    "Levanto a mão. Na minha própria mesa. Como na escola."
    show yara neutral
    yara "Fala."
    mc "Preciso me declarar. O empatado me deve uma poção."
    show lia excited
    lia "O do gato gigante? O do ônibus?!"
    mc "Três anos de guilda. Se eu escrever a regra, eu sou suspeito. Se eu não escrever, também."
    "A Yara destaca um post-it amarelo. Cola no meio do meu monitor, em cima da coluna dos nomes. Alisa com o polegar."
    show yara explaining
    yara "Então escreve a regra sem olhar o nome. Se ela só é justa com o nome à vista, não é regra."
    hide lia with dissolve
    "A Lia vai buscar café, de costas, pra não ver os nomes também. Bate na porta. Pede desculpa pra porta."
    "O post-it tapa os nomes. Sobram os pontos, a ordem de chegada e a Yara, de braços cruzados."
    call dj_ask_questions("ch02_ep2_note_wheel", "Escrever a regra") from after_ch02_ep2_note_wheel

    "Pego a caneta. A minha, a da tampinha dourada. É a primeira coisa que ela escreve."
    "'Ganha quem tem mais pontos. No empate, quem chegou primeiro.'"
    "Não é um contrato. Mas eu assino embaixo."
    show yara neutral
    yara "A lista já vem em ordem de chegada. Não estraga essa parte."
    show lia grin at right with dissolve
    "A Lia volta com três copos e senta na beira da mesa."
    lia "Agora a ficha inteira! Com um bilhetinho pro `sorted`, dizendo onde olhar!"

    call dj_run_manga_panel("lambda") from after_lambda
    call dj_run_challenge("ch02_sort_cards") from after_ch02_sort_cards

    on_screen "P31 · P25 · P12 · P40 · P04"
    "O `P12` e o `P40` têm os mesmos pontos. O `P12` chegou antes. Está em terceiro. Não fui eu que decidi. Fui eu que escrevi quem decide."
    show yara neutral
    yara "Pode tirar."
    "Puxo o post-it. Ele faz um barulhinho de curativo."
    on_screen "P40 = ZecaPudim"
    mc "{i}(Quarto.){/i}"
    "Três anos de guilda. Eu derrubei o Zeca do pódio com uma linha. Uma linha bonita, ainda por cima."

    menu:
        "Regra é regra.":
            "Digo isso com a voz firme. A segunda palavra sai mais fina que a primeira."
            show yara smug
            yara "É. E você escreveu antes de saber."
        "Ele vai me matar.":
            show lia grin
            lia "Em qual servidor? Eu levo cura!"
            show yara neutral
            yara "Ele vai reclamar. É diferente. Dá pra responder."
        "Posso colocar o post-it de volta?":
            "A Yara me entrega o post-it. Já perdeu a cola. Cai do monitor sozinho, devagar, de frente pra mim."
            show lia neutral
            lia "Até ele desistiu."

    "Dezesseis e quarenta e seis. Envio. Um minuto de sobra, e eu não sei o que fazer com ele."

    ## CENA 3 — Uau
    $ dj_playtest.start_beat(CH02_EP2_BEAT_FLAGS)
    hide lia
    $ dj_open_chat("dora")
    chat_dora "ficou ótimo! dá pra ser mais *uau*?"

    menu:
        "Me dá um exemplo de *uau*?":
            chat_dora "bandeirinha de país!"
            mc "De qual país?"
            chat_dora "todos"
        "Posso pôr bandeirinha de país.":
            chat_dora "amei!! põe"
            "Fui eu que ofereci. Ninguém me empurrou. Pergunto quais países."
            chat_dora "todos"
        "O *uau* vai no número ou em volta dele?":
            chat_dora "em volta! com bandeirinhas! de todos os países!"
            "Olho pra tabela. Em volta dela não tem nada. Até agora isso não era um defeito."

    $ dj_close_chat()
    show lia neutral at right with dissolve
    "Bandeirinhas. Pego um papel e um lápis. Como eu desenho uma coisa que o país inteiro sabe de cor?"

    menu:
        "A do Brasil, de memória.":
            "O losango sai bom. O círculo sai bom. As estrelas, eu chuto."
            show yara smug
            yara "Você inventou um estado."
            show lia excited
            lia "Eu moraria lá!"
        "A do Japão. É uma bola.":
            "É uma bola. Preciso de quatro tentativas."
            show lia grin
            lia "Essa terceira tá ótima! É a bandeira da batata!"
            mc "Ninguém vai notar."
            show yara neutral
            yara "O Japão vai."
        "A da guilda.":
            mc "Dragão, duas espadas e uma coxinha."
            show yara neutral
            yara "Qual é o país?"
            mc "Servidor 7."
            "Ela não ri. Mas pede pra ver de perto."

    ## CENA 4 — Quarto
    hide yara
    hide lia
    with dissolve
    "O celular treme em cima da mesa. Ele anda sozinho uns dois centímetros, de tanta raiva."
    on_screen "ZecaPudim: quarto??"
    on_screen "ZecaPudim: QUEM fez essa regra"
    "Na quarta passada eu escrevi uma resposta pra ele e apaguei. De trás pra frente, letra por letra."
    "Escrevo de novo. O dedo para em cima do botão.{w=0.5} Desce."
    on_screen "Eu. Eu trabalho aqui."
    "Digitando."
    "Parou."
    "Digitando."
    on_screen "ZecaPudim: vc trabalha NO JOGO"
    on_screen "ZecaPudim: e me conta me TIRANDO do podio"
    "Não respondo. Não tem resposta. Um minuto inteiro. Eu já matei chefe em menos."
    on_screen "ZecaPudim: q orgulho. te odeio"

    menu:
        "Quer a regra por escrito?":
            on_screen "ZecaPudim: quero o nome do 3o"
            on_screen "Chegou antes de você. É só o que eu posso dizer."
            on_screen "ZecaPudim: antes QUANTO"
            on_screen "ZecaPudim: nao. nao me conta"
        "Também te odeio. Abismo hoje?":
            on_screen "ZecaPudim: 21h. tu cura"
            on_screen "Eu nunca curo."
            on_screen "ZecaPudim: agora cura. é a multa"
        "Desculpa não ter contado antes.":
            "Digitando. Parou. Digitando."
            on_screen "ZecaPudim: cara vc sumiu 1 semana. eu achei q era namorada"
            on_screen "Era tutorial."
            on_screen "ZecaPudim: PIOR"

    "Viro o celular com a tela pra baixo. Estou sorrindo pra uma mesa."

    ## TEMPO LIVRE
    $ dj_playtest.start_beat(CH02_EP2_BEAT_HOOK)
    call dj_spend_free_time(_("Segunda, fim de tarde"), "ch02_ep2_places") from after_ch02_ep2_free_time

    ## GANCHO
    scene bg pixelneko_data_room with dissolve
    show yara neutral at left
    show lia neutral at right
    with dissolve
    mc "As bandeirinhas. Onde fica o país de cada jogador?"
    "As fichas do evento têm nome, pontos e hora. País, não."
    yara "No banco de dados."
    mc "E quem cuida do banco?"
    "A Lia para de girar na cadeira. A cadeira dá mais meia volta sem ela querer."
    lia "A Íris."
    "Ela falou baixo. A Lia."
    mc "O Bento chama ela de quê? Ele põe apelido em todo mundo. Ele chama o roteador de Robertinho."
    show yara neutral
    yara "De Íris."
    "Olho pra bandeirinha torta na minha mão. De repente ela parece um pedido muito pequeno."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch02_ep2_bond
    jump expression dj_next_episode_label("ch02_ep3")

label ch02_ep2_break_room:
    scene bg pixelneko_break_room with dissolve
    show lia grin at left with dissolve
    "A Lia está com a gaveta da copa aberta. Dentro, garfos e colheres dormem abraçados."
    lia "Aposto um bolinho que a Yara ordena os talheres da casa dela!"
    mc "Por tamanho ou por tipo?"
    show lia excited
    lia "Os dois! Com empate por ordem de compra!"
    "Ela pega um garfo, olha, e põe do lado de outro garfo. Depois mais um."
    show lia neutral
    lia "...Ficou bonito. Não conta pra ela."
    "Saímos da copa. Na porta ela volta correndo e bagunça uma colher, por segurança."
    return

label ch02_ep2_yara_desk:
    scene bg pixelneko_data_room with dissolve
    show yara neutral at left with dissolve
    "A Yara abre a gaveta de baixo pra pegar um clipe. Eu não queria olhar. A gaveta é que se mostrou."
    "Um garfo. Uma faca. Uma colher. Uma colherzinha. Deitados do maior pro menor, em cima de um guardanapo dobrado."
    mc "É `reverse=True`?"
    "A gaveta fecha. Sem barulho. Ela tem gaveta que fecha sem barulho."
    show yara blush
    yara "São quatro. Quatro coisas cabem em qualquer ordem."
    mc "E estão nessa."
    show yara smug
    yara "Empate é que dá trabalho. Por isso só tem um garfo."
    return

label ch02_ep2_q_one_sentence:
    show yara explaining
    yara "Função sem nome, de uma linha. Nasce, responde e some."
    show lia explaining
    lia "É um bilhetinho pro Python: 'dessa ficha aqui, olha só isso!'"
    mc "Vocês disseram a mesma coisa?"
    show yara neutral
    yara "Infelizmente."
    return

label ch02_ep2_q_no_name:
    show lia grin
    lia "Porque é freela! Fez o bico, foi embora!"
    show yara explaining
    yara "Se for usar duas vezes, dá nome."
    return

label ch02_ep2_q_teachers:
    show lia excited
    lia "Um vídeo de quarenta minutos! O moço tossia no meio! Até hoje eu leio `sorted` e me dá tosse!"
    show yara neutral
    yara "Um manual."
    mc "Inteiro?"
    yara "Tem outro jeito de ler?"
    return

label ch02_ep2_q_disagree:
    show yara neutral
    yara "Não."
    show lia grin
    lia "Sempre!"
    "As duas viram pra mim, esperando o desempate. Descubro um interesse enorme pelo teto."
    return

label ch02_ep2_q_both:
    "O teclado para. O papel para. No corredor, até o bebedouro para de gelar."
    mc "As duas formas. De ordenar. Formas."
    show lia grin
    lia "Eu entendi na primeira! Eu só queria ver você chegar no fim da frase!"
    show yara blush
    yara "...Escreve a regra."
    return

label ch02_ep2_q_changes_list:
    show yara explaining
    yara "Depende do pedido. `sort` arruma a própria lista. `sorted` te entrega outra e deixa a primeira em paz."
    mc "Qual eu uso?"
    show yara neutral
    yara "Alguém ainda vai precisar da lista do jeito que chegou?"
    return

label ch02_ep2_q_full_tie:
    show yara explaining
    yara "O Python deixa os dois na ordem em que já estavam. Ele não tem favorito."
    mc "E a gente?"
    show yara neutral
    yara "A gente escreve mais uma linha de regra. Antes de saber quem são."
    return

label ch02_ep2_q_against_friend:
    show yara neutral
    yara "Já reprovei código da Lia numa sexta."
    mc "E ela?"
    yara "Trouxe bolo na segunda. Sorrindo. Eu tive que comer."
    return

label ch02_ep2_q_worth_it:
    "Ela pensa com a tampa da caneta entre os dentes. Percebe. Guarda a tampa."
    show yara neutral
    yara "O código ficou bom. O bolo era de cenoura."
    return

label ch02_ep2_q_whose_note:
    show yara neutral
    yara "Pra quem abrir isso daqui a um ano. Essa pessoa também vai ter amigos."
    mc "E se não tiver?"
    show yara smug
    yara "Vai ter uma regra. E um post-it."
    return
