## Capítulo 2, episódio 2.3 — Primeiro. Segundo.
## Texto: openspec/specs/story-script/dialogue/ch02-ep3.md. Spec: openspec/changes/add-ch02-ep3/proposal.md

define ch02_ep3_lia_wheel = QuestionWheel(
    Question("squeezed_for", "Comprehension é só um `for` espremido?", "ch02_ep3_q_squeezed_for", opens=("too_much",)),
    Question("too_much", "Como eu sei que espremi demais?", "ch02_ep3_q_too_much"),
    Question("afraid", "Você tem medo dela?", "ch02_ep3_q_afraid"),
    Question("her_floor", "Alguém já foi ao andar dela?", "ch02_ep3_q_her_floor"),
    Question("never_shows_up", "Por que ela nunca aparece?", "ch02_ep3_q_never_shows_up"),
)

define ch02_ep3_iris_wheel = QuestionWheel(
    Question("why_set", "Por que o `set` joga fora os repetidos?", "ch02_ep3_q_why_set", opens=("keeps_order",)),
    Question("keeps_order", "E ele guarda a ordem de chegada?", "ch02_ep3_q_keeps_order"),
    Question("numbers_all", "Você numera tudo?", "ch02_ep3_q_numbers_all"),
    Question("one_less", "O que é uma pessoa a menos, pra você?", "ch02_ep3_q_one_less"),
    Question("meet", "A gente vai se conhecer pessoalmente?", "ch02_ep3_q_meet"),
)

define ch02_ep3_places = (
    FreeTimePlace(_("Escada de emergência"), "yara", "ch02_ep3_stairwell"),
    FreeTimePlace(_("Copa"), "lia", "ch02_ep3_break_room"),
)

## Batidas do log de tempo do playtest
define CH02_EP3_BEAT_ASK = "2.3 Quatro itens e desafio A"
define CH02_EP3_BEAT_REPEATED = "2.3 Duas vezes não e desafio B"
define CH02_EP3_BEAT_FILE = "2.3 Nove segundos e a diferença"
define CH02_EP3_BEAT_HOOK = "2.3 Tempo livre e gancho"

label ch02_ep3:
    call dj_run_episode_opening("ch02_ep3") from after_ch02_ep3
    $ dj_playtest.start_chapter(CH02_EP3_BEAT_ASK)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — Quatro itens
    scene bg pixelneko_break_room with dissolve
    "Terça, nove e vinte. Tem uma fita isolante nova no chão da copa. Preta, em arco."
    show tape_arc at prop_floor with dissolve
    "Uma etiqueta diz: `2 m`."
    "Na segunda passada eram três. Fui promovido em um metro."
    hide tape_arc
    show lia grin at left
    show yara neutral at right
    with dissolve
    lia "Eu que colei! A Yara mediu!"
    yara "Com acompanhante."
    "A acompanhante está do lado de dentro, enchendo três copos ao mesmo tempo. Ela só tem duas mãos."
    if ch00_lobby_focus == CH00_LOBBY_COFFEE:
        "Foi bem aqui que eu elogiei os botões dela, no primeiro dia. Da cafeteira. Voltamos ao lugar onde tudo começou."
        "Ela solta um vapor curto. Acho que também lembrou."
    "Encosto a ponta do tênis na fita. Só a ponta."
    "A Yara, de costas pra mim, pigarreia."
    mc "{i}(Ela tem campo de visão de chefe final.){/i}"
    "Tiro o tênis."

    scene bg pixelneko_data_room with dissolve
    "Na minha mesa, a bandeirinha torta de ontem. Falta só um detalhe: o país de cada jogador."
    "É uma lista de países. Um favorzinho. Leva um minuto."
    show lia neutral at left with dissolve
    lia "Você vai escrever pra Íris assim? Sem café?"
    mc "É só pedir com jeitinho."
    $ dj_open_chat("iris")
    $ dj_post_message(MEMBER_PLAYER, __("Oi! Me manda todo mundo?"))
    "Curto. Simpático. Com interrogação, pra não parecer ordem. Eu me daria nota máxima."
    "A resposta chega antes de eu soltar o mouse."
    chat_iris "Primeiro. Bom dia."
    chat_iris "Segundo. 'Todo mundo' não é uma coluna."
    "A Lia já está com o queixo no encosto da minha cadeira."
    show lia neutral
    lia "Deixa eu ver. ...Ela tá numerando. Ela tá de bom humor."
    mc "Como é o mau humor?"
    lia "Dois itens só."
    chat_iris "Terceiro. 'Me manda' é uma ordem. O ponto de interrogação está perdido aí."
    show lia panic
    lia "Ela pegou o ponto! Ninguém pega o ponto!"
    hide lia
    show yara neutral at left
    with dissolve
    yara "Fala mais baixo."
    mc "Ela tá em outro andar."
    "A Yara olha pro teto. O arquivo da Íris fica bem em cima da gente."
    "A Lia passa a cochichar."
    chat_iris "Quarto. Quem é 'todo mundo', para o senhor?"
    hide yara
    show lia neutral at left
    with dissolve
    lia "...Nossa. Essa eu precisava pensar uns dois dias."
    "Nunca fui ameaçado com tanta gramática."

    menu:
        "Obrigado. Ele estava perdido mesmo.":
            chat_iris "De nada. Ele já está em segurança, numa pasta só dele."
            show lia panic
            lia "Ela ficou com o seu ponto!"
        "Então é ordem: me manda!":
            "Digitando. A Lia segura o meu capuz, pronta pra me puxar pra trás."
            chat_iris "A pontuação melhorou. E o 'por favor', foi para onde?"
            $ dj_post_message(MEMBER_PLAYER, __("...Por favor."))
            chat_iris "Encontrado. Estava atrás do ponto de exclamação."
        "?":
            chat_iris "Sim?"
            hide lia
            show yara smug at left
            with dissolve
            yara "Ela ganhou."
            mc "Com uma palavra. Nem vi a minha barra de vida descer."

    hide lia
    show yara explaining at left
    with dissolve
    yara "O quarto item é pergunta técnica. Quem está no ranking. Só eles."
    mc "Eu ia pedir com jeitinho."
    show yara smug
    yara "Pede com filtro."

    ## CENA 2 — Duas vezes, não
    "Selecionar. Copiar. As fichas do ranking, com pontos, hora e tudo. Quero que ela veja que eu sou caprichoso."
    "Colo. A barra de rolagem da conversa encolhe até virar um risquinho."
    chat_iris "Recebi a mudança inteira. Eu pedi as chaves."
    mc "As chaves?"
    yara "Os ids. Com o id ela acha o resto. O resto ela já tem."
    hide yara
    show lia explaining at left
    with dissolve
    lia "Dá pra tirar só o id de cada ficha numa linha só! O nome chique é comprehension!"
    "A Lia recuou um passo, mas só com os pés. A cabeça continua em cima do meu ombro."
    $ dj_close_chat()
    call dj_ask_questions("ch02_ep3_lia_wheel", "Refazer o pedido") from after_ch02_ep3_lia_wheel

    show lia explaining at left
    lia "O que você quer, de onde vem, e um abraço de colchete em volta!"

    call dj_run_manga_panel("comprehension") from after_comprehension
    call dj_run_challenge("ch02_collect_ids") from after_ch02_collect_ids

    $ dj_playtest.start_beat(CH02_EP3_BEAT_REPEATED)
    $ dj_open_chat("iris")
    $ dj_post_message(MEMBER_PLAYER, __("Só os ids de quem está no ranking, por favor."))
    "Mando a lista. Uma linha. O cursor pisca. Eu também."
    chat_iris "Legível."
    show lia excited
    lia "LEGÍVEL! Ela te elogiou! Emoldura!"
    "Ainda estou sorrindo quando o 'digitando' acende de novo."
    chat_iris "O `P12` aparece duas vezes."
    mc "Ele jogou duas vezes. Ele tá animado."
    chat_iris "Eu não entrego a mesma pessoa duas vezes. Por respeito à pessoa."
    show lia neutral
    "A Lia lê por cima do meu ombro. E agora recua um passo inteiro. Com a cabeça junto."
    mc "{i}(Ela está em outro andar. Outro. Andar.){/i}"

    menu:
        "Primeiro. Desculpa.":
            chat_iris "Aceita. E o segundo?"
            $ dj_post_message(MEMBER_PLAYER, __("Segundo. Ainda não sei fazer isso."))
            chat_iris "Um segundo item honesto. São raros."
        "O que faltou?":
            chat_iris "Nada faltou. Sobrou."
            "Leio três vezes. É a correção mais curta que eu já recebi, e eu preciso sentar. Eu já estou sentado."
        "Mandar uma figurinha de gato." (is_action=True):
            "Um gato de gravata, batendo continência. Foi no impulso. O dedo já estava lá."
            chat_iris "Recebida. Arquivada em 'gatos'."
            show lia excited
            lia "Ela TEM uma pasta 'gatos'!"

    hide lia
    show yara explaining at left
    with dissolve
    yara "Põe alguém na porta. Um `set`. Ele só deixa cada um entrar uma vez."
    mc "E quem jogou duas vezes?"
    show yara neutral
    yara "Continua tendo jogado duas vezes. No ranking. Aqui você está pedindo pessoas."
    $ dj_close_chat()

    call dj_run_manga_panel("set") from after_set
    call dj_run_challenge("ch02_unique_ids") from after_ch02_unique_ids

    ## CENA 3 — A diferença
    $ dj_playtest.start_beat(CH02_EP3_BEAT_FILE)
    $ dj_open_chat("iris")
    $ dj_post_message(MEMBER_PLAYER, __("Bom dia. O país de cada jogador do ranking, uma vez cada, por favor."))
    "Aperto. Olho o relógio da barra."
    "Nove segundos."
    chat_iris "`countries_event_week_2.csv`"
    "Já vem com nome, data e uma linha no fim: 'Atenciosamente, na medida do possível. Íris.'"
    mc "Nove segundos. Ela já tava com isso pronto."
    yara "Ela já estava com isso pronto na segunda."
    mc "O pedido é de hoje."
    show yara smug
    yara "Ela conhece a Dora."
    "Fecho o arquivo. Abro de novo, só pra ver a linha. Ela é muito educada. Dá um pouco de medo, e dá vontade de ser amigo."
    "E tem uma coisa que ninguém contou pra ela. Ela cuida da casa onde eles moram. Ela devia saber."
    $ dj_post_message(MEMBER_PLAYER, __("Na sexta a gente contou quem jogou na semana. Deu menos gente do que o painel dizia."))
    $ dj_silence_bgm()
    show yara neutral
    "Digitando."
    "Some."
    "Digitando."
    "Some."
    hide yara
    show lia neutral at left
    with dissolve
    "A Lia para de mexer o café. A colher fica no ar."
    "Digitando."
    chat_iris "Há registros a mais ou gente a menos?"
    chat_iris "São frases diferentes. A segunda me preocupa."
    mc "Gente a menos. Eles entram e não jogam."
    "Passo pro chat. Sem gracinha nenhuma."
    chat_iris "Eu não perco registros. Se faltam pessoas, elas não faltaram aqui."
    "Ela não está brava. Ela está conferindo. Dá pra ouvir as gavetas daqui, e são gavetas que eu inventei."
    chat_iris "Qual é a diferença exata?"

    menu:
        "9.888.":
            chat_iris "Obrigada. O senhor não arredondou."
            "Parece pouco. A Lia balança a cabeça, séria: não é pouco. É tipo um abraço."
        "9.888. E eu também me assustei.":
            "Digitando. Some."
            chat_iris "Anotei o número."
            chat_iris "Anotei a segunda parte também."
        "Você está sentada?":
            chat_iris "Estou sempre sentada. O número, por favor."
            $ dj_post_message(MEMBER_PLAYER, __("9.888."))
            "Três andares de silêncio. E olha que só tem um andar entre a gente."
            chat_iris "Foi bom estar sentada."

    "Ela não pergunta mais nada sobre isso. Só que o nome dela continua ali em cima, com a bolinha acesa."
    $ dj_play_bgm(DJ_BGM_OFFICE)
    show lia grin
    lia "Ela é um doce! Um doce com índice!"
    chat_iris "Arquivo entregue, sem avarias. O guichê de perguntas está aberto."
    "Guichê. Ela tem guichê."
    hide lia with dissolve
    call dj_ask_questions("ch02_ep3_iris_wheel", "Agradecer e fechar a janela") from after_ch02_ep3_iris_wheel

    show lia neutral at left with dissolve
    "Volto pra última linha do arquivo. 'Atenciosamente, na medida do possível.' Preciso responder à altura."

    menu:
        "Atenciosamente, acima do possível.":
            chat_iris "Isso é uma competição?"
            $ dj_post_message(MEMBER_PLAYER, __("Virou?"))
            chat_iris "O senhor perderia."
        "Com carinho, [player_name].":
            show lia panic
            lia "Com CARINHO?!"
            chat_iris "Não há campo para carinho na sua ficha."
            "Dez segundos. A Lia não respira em nenhum."
            chat_iris "Agora há."
        "Estagiário.":
            chat_iris "'Estagiário' é um cargo. Quem escreveu?"
            $ dj_post_message(MEMBER_PLAYER, "[player_name].")
            chat_iris "Registrado, com a grafia conferida. Muito prazer."

    $ dj_close_chat()
    mc "Eu acho que fiz uma amiga. Ou fui catalogado."
    show lia grin
    lia "Com ela é a mesma coisa!"

    ## CENA 4 — Fronteira
    hide lia with dissolve
    "Onze horas. O celular apita em cima do teclado."
    $ dj_open_chat("random_memes")
    chat_lia "FRONTEIRA"
    "É uma foto da fita da copa. Ela pôs uma bandeirinha de papel de cada lado. Uma delas é a minha, a torta."
    chat_yara "1,98 m. Refaz."

    menu:
        "Dois centímetros a mais pra mim! Não devolvo.":
            chat_yara "São da cafeteira."
            "Na foto, a cafeteira não se pronuncia. O advogado dela deve ter pedido silêncio."
        "Onde eu carimbo o passaporte?":
            chat_lia "aqui na copa!! eu carimbo com o fundo da caneca!!"
            "Volto com uma rodela de café nas costas da mão. É visto de turista."
            chat_yara "Vence hoje."
        "Mandar uma foto do meu tênis, encostado na fita." (is_action=True):
            chat_yara "O cadarço passou."
            "Dou zoom. O cadarço passou."
            chat_lia "corre, cadarço!! vive por nós dois!!"

    $ dj_close_chat()

    ## TEMPO LIVRE
    $ dj_playtest.start_beat(CH02_EP3_BEAT_HOOK)
    call dj_spend_free_time(_("Terça, hora do almoço"), "ch02_ep3_places") from after_ch02_ep3_free_time

    ## GANCHO
    scene bg pixelneko_data_room with dissolve
    "Volto pra mesa com o arquivo aberto e a caixa de lápis de cor. Um país por linha. É só desenhar."
    "Aponto o azul. O chat acende."
    $ dj_open_chat("iris")
    chat_iris "Uma observação, fora de numeração."
    mc "{i}(Fora de numeração. É grave.){/i}"
    chat_iris "Conte por país antes de pôr bandeiras."
    chat_iris "Um deles vai precisar de mais espaço."
    "Olho pra lista. Olho pro lápis."
    $ dj_post_message(MEMBER_PLAYER, __("Qual?"))
    "Digitando."
    "A bolinha dela apaga."
    $ dj_close_chat()

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch02_ep3_bond
    jump expression dj_next_episode_label("ch02_ep4")

label ch02_ep3_stairwell:
    scene bg pixelneko_stairwell with dissolve
    "Um andar. São vinte degraus. Eu só quero ver onde ela mora. Onde ela trabalha. Trabalha."
    "No alto tem uma porta cinza. No meio da porta, na altura dos olhos, uma etiqueta branca, retinha."
    on_screen "Porta."
    "Passo o dedo em volta. Não tem nem uma bolha."
    show yara neutral at left with dissolve
    yara "Não bate."
    "Quase caio os vinte degraus de volta."
    mc "Eu não ia bater. Eu ia... ler."
    show yara explaining
    yara "Tem um formulário pra bater."
    mc "Sério?"
    show yara smug
    yara "Não. Mas você acreditou."
    "Ela desce na frente. No corrimão, no último degrau, tem outra etiqueta. 'Corrimão.'"
    return

label ch02_ep3_break_room:
    scene bg pixelneko_break_room with dissolve
    show lia grin at left with dissolve
    "A Lia pôs os óculos de sol e abotoou a camisa xadrez até o queixo."
    lia "Adivinha quem eu sou! Primeiro! Bom dia! Segundo! Hã... Bom dia de novo!"
    mc "Ela não repete item."
    show lia neutral
    lia "Verdade. Terceiro: tem repetido na lista. Eu me devolvo pra mim."
    "Ela pega um guardanapo, cheira, dobra em quatro e guarda no bolso com muito cuidado."
    show lia explaining
    lia "Arquivado em 'guardanapos'!"
    mc "Você já viu ela fazer isso?"
    show lia neutral
    lia "Nunca vi ela fazer nada. Eu só vi as letras."
    "Ela desabotoa a camisa. Mas o guardanapo fica no bolso."
    return

label ch02_ep3_q_squeezed_for:
    show lia explaining
    lia "É! O mesmo `for`, sem a fila na porta! Você diz o que quer, de onde vem, e a lista já sai pronta!"
    mc "É o combo inteiro num botão só. Então por que existe o comprido?"
    show lia grin
    lia "Porque tem gente que espreme até sair suco! Aí ninguém lê!"
    return

label ch02_ep3_q_too_much:
    show lia neutral
    lia "Lê em voz alta. Se precisar respirar no meio, abre de novo."
    yara "Regra da Lia. Pode usar."
    "A Yara falou isso lá da mesa dela. Sem virar. A Lia fica vermelha até a orelha."
    return

label ch02_ep3_q_afraid:
    show lia neutral
    lia "Medo não. É que uma vez eu mandei uma tabela chamada `final_agora_vai`."
    mc "E ela?"
    lia "Perguntou pra onde."
    return

label ch02_ep3_q_her_floor:
    yara "Eu. Assinei um papel na entrada."
    show lia grin
    lia "E outro na saída!"
    mc "E lá dentro? É masmorra ou é a vila onde a gente descansa?"
    yara "Silêncio. Tudo com lugar certo. Eu quase não desci."
    return

label ch02_ep3_q_never_shows_up:
    show lia grin
    lia "Acho que ninguém convidou por escrito!"
    "Ela ri. Depois olha pro nome da Íris na minha tela e ri um pouco menos."
    return

label ch02_ep3_q_why_set:
    chat_iris "Ele não joga ninguém fora. Fica na porta e pergunta: 'esta pessoa já entrou?'"
    chat_iris "Se já entrou, não entra de novo. Ninguém se machuca."
    lia "É festa com lista! E ela é o segurança!"
    return

label ch02_ep3_q_keeps_order:
    chat_iris "Não. Ele sabe quem está. Não sabe quem veio antes."
    chat_iris "Quem precisa de fila deve pedir uma lista."
    return

label ch02_ep3_q_numbers_all:
    chat_iris "Primeiro. Não."
    "Espero o segundo. A Lia também. A Yara, que jura que não está lendo, também."
    chat_iris "Segundo. Quase."
    return

label ch02_ep3_q_one_less:
    "O 'digitando' acende. Some. Acende."
    chat_iris "É uma linha que alguém esperava encontrar."
    chat_iris "Alguém sempre esperava."
    "A Lia tira o queixo do meu ombro, sem fazer barulho."
    return

label ch02_ep3_q_meet:
    chat_iris "O elevador funciona nos dois sentidos."
    $ dj_post_message(MEMBER_PLAYER, __("Isso é um convite?"))
    chat_iris "É uma informação sobre o elevador."
    lia "É um convite!"
    return
