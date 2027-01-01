## Capítulo 2, episódio 2.1 — Terceira linha
## Texto: openspec/specs/story-script/dialogue/ch02-ep1.md. Spec: openspec/changes/add-ch02-ep1/proposal.md

define ch02_ep1_yara_wheel = QuestionWheel(
    Question("all_data", "Por que não testar com todos os dados?", "ch02_ep1_q_all_data"),
    Question("hide_error", "`try` não é esconder o erro?", "ch02_ep1_q_hide_error", opens=("net_everywhere",)),
    Question("net_everywhere", "E se eu puser rede em tudo?", "ch02_ep1_q_net_everywhere"),
    Question("angry", "Você ficou brava?", "ch02_ep1_q_angry"),
    Question("my_hands", "Por que me deu o notebook em vez de consertar?", "ch02_ep1_q_my_hands"),
)

define ch02_ep1_lia_wheel = QuestionWheel(
    Question("none_or_blank", "`None` e texto vazio são iguais?", "ch02_ep1_q_none_or_blank", opens=("no_field",)),
    Question("no_field", "E se eu pedir um campo que a ficha não tem?", "ch02_ep1_q_no_field"),
    Question("coffee", "Você ia derramar mesmo?", "ch02_ep1_q_coffee"),
    Question("is_it_a_lot", "611 é muito?", "ch02_ep1_q_is_it_a_lot"),
)

define ch02_ep1_places = (
    FreeTimePlace(_("Sala de servidores"), "yara", "ch02_ep1_servers"),
    FreeTimePlace(_("Copa"), "lia", "ch02_ep1_break_room"),
)

## O nome que ele deu às 611 (`ch02_missing_name`): 2.5 e 2.9 repetem
define CH02_MISSING_INCOMPLETE = "incomplete"
define CH02_MISSING_SHY = "shy"
define CH02_MISSING_NO_LEVEL = "no_level"
define CH02_MISSING_NAMES = {
    CH02_MISSING_INCOMPLETE: _("incompletas"),
    CH02_MISSING_SHY: _("tímidas"),
    CH02_MISSING_NO_LEVEL: _("sem nível"),
}

## Batidas do log de tempo do playtest
define CH02_EP1_BEAT_RED = "2.1 Tela vermelha e desafio A"
define CH02_EP1_BEAT_MISSING = "2.1 As 611 e desafio B"
define CH02_EP1_BEAT_AFTER = "2.1 Depois da chamada"
define CH02_EP1_BEAT_HOOK = "2.1 Tempo livre e gancho"

label ch02_ep1:
    call dj_run_episode_opening("ch02_ep1") from after_ch02_ep1
    $ dj_playtest.start_chapter(CH02_EP1_BEAT_RED)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — Linha três
    scene bg pixelneko_meeting_room with dissolve
    show projector at projector_on_table
    "Segunda, nove horas. O projetor ronca em cima da mesa e cheira a poeira quente."
    "O meu crachá ainda é o provisório. O contrato está na pasta. No bolso da camisa, uma caneta nova, comprada pra assinar coisas."
    "Ninguém me pediu pra assinar nada. Mas ela está aqui."
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "A caixinha de som pisca no meio da mesa. Do outro lado estão o Bento e a Dora, que cuida dos eventos."
    bento "Bom dia, família! Faltam seis semanas! Cadê o meu relatório novo? O que se escreve sozinho!"
    yara "Ele roda sozinho. A função se chama `[ch01_function_name]`."
    "Ela disse em voz alta. Sem piscar. Numa reunião. O nome que eu escolhi na quinta."
    "Arrumo a postura. A cadeira range por mim."
    on_screen "server_1: 4410"
    "Linha um, certa."
    on_screen "server_2: 4873"
    "Linha dois, certa. A Lia me cutuca com o pé, por baixo da mesa."
    show lia panic at right, hop
    on_screen "server_3: ValueError"
    "A parede inteira fica vermelha. São dois metros de vermelho."
    "O meu nome não aparece no erro. Procurei."

    menu:
        "A função é minha. O erro também.":
            "Ninguém fala. O projetor ronca."
            show yara neutral
            "A Yara puxa a cadeira do lado dela uns dez centímetros. É onde eu devo sentar."
        "Posso ler o erro em voz alta?":
            yara "Pode. Deve."
            mc "'ValueError: invalid literal for int...'"
            "Na caixinha, palmas. São da Dora. Ela acha que faz parte da apresentação."
        "Lia, o café.":
            show lia grin
            lia "Eu tô com a tampa solta! É só piscar! Pisca!"
            "O copo já está inclinado em cima do projetor."
            show yara neutral
            "A Yara tampa o copo com a mão. Ela nem virou a cabeça."

    ## CENA 2 — O pôster
    bento "Gente, esse vermelho é o tema do evento? A gente consegue ele no pôster?"

    menu:
        "Consegue. Mas vem com o erro junto.":
            bento "Edição limitada! Adorei!"
            "Do lado da Dora vem barulho de teclado. Ela anotou."
            show yara neutral
            yara "Não anota, Dora."
        "É vermelho de susto. Não tem em catálogo.":
            bento "Então a gente registra! Vermelho Susto!"
            show lia grin
            lia "Eu uso essa cor desde que entrei aqui!"
        "Bento, isso é um problema.":
            "A caixinha de som pensa."
            bento "E ele combina com dourado?"
            mc "...Combina."

    "Olho pra Yara. É agora que ela salva a gente."
    "Ela vira o notebook pra mim. O cabo do projetor vem junto, arrastando."
    show yara neutral
    yara "Na sexta ela passou com os dados de sexta. Hoje chegaram dados de hoje."
    mc "Mas ela passou no teste. Passou em todos."
    yara "Passou em todos os testes que você imaginou. O dado não te consultou."

    if ch00_first_impression == CH00_IMPRESSION_BOLD:
        show yara smug
        yara "Você pediu teste no primeiro dia. Esse foi o segundo."

    "Última linha primeiro. Isso eu sei fazer."
    on_screen "ValueError: invalid literal for int() with base 10: ''"
    mc "Tem duas aspas no fim. Sem nada dentro."
    show lia explaining
    lia "É a ficha de alguém! No lugar das partidas veio um texto vazio! E o `int` não sabe transformar vazio em número!"
    mc "Uma ficha. Uma ficha parou o relatório inteiro."
    bento "Eu posso ajudar? Eu posso ligar pra essa ficha!"
    show yara explaining
    yara "Não precisa. Ele vai pôr uma rede."

    call dj_run_manga_panel("try_except") from after_try_except
    call dj_run_challenge("ch02_skip_blank") from after_ch02_skip_blank

    on_screen "server_3: 4306 skipped: 1"
    "O vermelho some da parede. Linha quatro. Linha cinco. A função vai até o nove e nem olha pra trás."
    show lia excited
    lia "Passou! Passou por cima! Igual boss com a mecânica errada!"
    show yara neutral
    yara "Ela pulou uma e disse que pulou. É isso que eu quero ler todo dia."

    ## CENA 3 — Seiscentos e onze
    $ dj_playtest.start_beat(CH02_EP1_BEAT_MISSING)
    bento "E dá pra saber o nível desse pessoal? A Dora quer dar prêmio por nível!"
    "Dá. É só pedir o campo `level`. Eu escrevo, eu aperto, eu sorrio pra caixinha."
    on_screen "KeyError: 'level'"
    "Dois metros de vermelho. De novo. Eu ainda estava sorrindo."
    bento "Olha ele aí! O Susto voltou!"
    mc "Isso é outro erro. Este tem nome."
    show lia explaining
    lia "Esse é pior que bilhete em branco! Nessa ficha o campo `level` nem existe! Não tem nem a gaveta!"
    mc "Quem entra no jogo sem ganhar um nível?"
    "Ela vai responder. Olha pra Yara."
    show yara neutral
    yara "Primeiro a gente vê quantas são. Depois pergunta quem."

    call dj_run_manga_panel("get_default") from after_get_default
    call dj_run_challenge("ch02_missing_level") from after_ch02_missing_level

    on_screen "no level: 611"
    "Seiscentas e onze. Até ontem elas não apareciam em lugar nenhum. Agora estão numa linha só, e a parede está branca."
    "A Yara destampa a caneta do quadro."
    show yara neutral
    yara "Precisa de um nome pra elas. Você achou."

    menu:
        "Incompletas.":
            $ ch02_missing_name = CH02_MISSING_INCOMPLETE
            "Ela escreve. `611 incompletas`. Letra pequena, no canto."
            yara "Serve. Diz o que falta e não inventa motivo."
        "Tímidas.":
            $ ch02_missing_name = CH02_MISSING_SHY
            show yara smug
            "Ela escreve. `611 \"tímidas\"`. As aspas são maiores que a palavra."
            show lia grin
            lia "Oi, tímidas! Aqui ninguém morde! Só a função!"
        "Sem nível.":
            $ ch02_missing_name = CH02_MISSING_NO_LEVEL
            "Ela escreve. `611 sem nível`. Letra pequena, no canto."
            show lia neutral
            lia "Parece nome de time que perde e é feliz."

    "Ela tampa a caneta. Não apaga. Ela sempre apaga o quadro antes de sair."
    bento "Maravilha! Vocês consertaram ao vivo! Igual programa de culinária!"
    "A caixinha faz *plim*. O Bento e a Dora desligam."

    ## DEPOIS DA CHAMADA
    $ dj_playtest.start_beat(CH02_EP1_BEAT_AFTER)
    hide lia
    show yara neutral at left
    with dissolve
    "A Yara fica. Enrola o cabo do projetor em oito, bem apertado."
    call dj_ask_questions("ch02_ep1_yara_wheel", "Ajudar com o projetor") from after_ch02_ep1_yara_wheel

    "Seguro o projetor enquanto ela fecha a tampa. Ele ainda está quente."
    "Antes de sair, ela copia o 611 num papelzinho. De tarde ele já está no quadro da sala de dados, na mesma letra pequena."
    hide yara
    show lia neutral at left
    with dissolve
    "A Lia passa pano na mesa, no lugar exato em que o café ia cair. Está seco."
    call dj_ask_questions("ch02_ep1_lia_wheel", "Devolver o pano") from after_ch02_ep1_lia_wheel

    show lia grin at left
    show yara neutral at right
    with dissolve
    "Na porta, ela aponta pro meu bolso."
    lia "Pra que essa caneta? Tem até tampinha dourada!"

    menu:
        "Comprei pra assinar coisas.":
            show lia neutral
            lia "Que coisas?"
            mc "Ninguém trouxe nenhuma ainda."
            show lia grin
            lia "Deixa ela à vista! Vai que atrai!"
        "Pra te dar meu autógrafo. Você é a primeira da fila.":
            "Ela estende o copo de papel, séria, com as duas mãos. A caneta não pega. O copo está suado."
            show lia grin
            lia "Nem a tinta aguenta esse café!"
            mc "Fico te devendo."
            show lia blush
            lia "...Eu cobro, hein."
        "É da sorte.":
            show yara smug
            yara "Estreou hoje?"
            mc "Estreou."
            "Olhamos os três pra parede onde estava o vermelho. Guardo a caneta no bolso de dentro."

    ## O chat ocupa a direita: a Yara sai antes.
    hide yara
    show lia neutral at left
    "Os celulares vibram no mesmo segundo."
    $ dj_open_chat("general")
    chat_bento "Adorei o suspense da linha três! 🚀"

    menu:
        "Foi ensaiado.":
            chat_bento "Eu sabia! Que timing! 👏"
            chat_yara "Ninguém me avisou do ensaio."
        "Não foi ensaiado.":
            chat_bento "Eu sabia! Que timing! 👏"
            mc "Ele leu o 'não'?"
            show lia grin
            lia "Ele leu o 'ensaiado'! Já é bastante!"
        "A linha quatro é bem mais calma.":
            chat_bento "Já quero a quatro! 🍿"
            chat_dora "a quatro sai que horas?"
            mc "...Logo depois da três."

    $ dj_close_chat()

    ## TEMPO LIVRE
    $ dj_playtest.start_beat(CH02_EP1_BEAT_HOOK)
    call dj_spend_free_time(_("Segunda, antes do almoço"), "ch02_ep1_places") from after_ch02_ep1_free_time

    ## GANCHO
    scene bg pixelneko_data_room with dissolve
    "Volto pra minha mesa. Encosto a caneta no monitor, à vista."
    $ dj_open_chat("general")
    chat_dora "oi! amei o vermelho. preciso do ranking do evento até 16h47"
    mc "Dezesseis e quarenta e sete. Quem marca hora quebrada?"
    chat_dora "mandei a lista! só falta pôr em ordem 💛"
    $ dj_close_chat()
    "Abro a lista. Tem gente com quarenta pontos em cima de gente com nove mil."
    "Não está por pontos. Não está por nome. Não está por nada."
    mc "{i}(Em algum lugar desta lista tem alguém com quarenta pontos ligando pra mãe.){/i}"

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch02_ep1_bond
    jump expression dj_next_episode_label("ch02_ep2")

label ch02_ep1_servers:
    scene bg pixelneko_server_room with dissolve
    show yara neutral at left with dissolve
    "Faz frio. As luzinhas piscam em verde, cada uma no seu ritmo."
    "A Yara está de pé na frente de um monitor pequeno. Na tela, a minha função. Ela roda de novo. E de novo."
    mc "Quebrou?"
    yara "Estou tentando."
    "Ela me mostra os dados. Um nome de trezentas letras. Partidas: 'muitas'. Uma ficha que é só um espaço."
    mc "Quem escreve 'muitas'?"
    show yara explaining
    yara "Eu. Agora há pouco. Alguém ia escrever um dia."
    on_screen "total: 0 skipped: 3"
    "Ela lê até o fim."
    show yara smug
    yara "Pulou as três. E contou."
    mc "Isso foi um elogio?"
    show yara neutral
    yara "Foi um log."
    "Ela fecha a janela. Antes, salva o arquivo dos dados ruins numa pasta com o nome da minha função."
    return

label ch02_ep1_break_room:
    scene bg pixelneko_break_room_day with dissolve
    show lia grin at left with dissolve
    "A cafeteira está fazendo o barulho de sempre, de quem reclama e obedece."
    lia "Fecha os olhos e estende a mão!"
    "Estendo. Uma coisa pequena e grudenta encosta na minha palma."
    "É um adesivo redondo, feito à mão. Uma chama com carinha. Embaixo: 'CAIU EM PRODUÇÃO'."
    show lia explaining
    lia "É medalha! Só ganha quem derruba alguma coisa na frente de cliente! O Bento conta como cliente!"
    mc "Você tem um?"
    show lia grin
    "Ela vira o notebook. A tampa tem onze. Um deles é maior e tem purpurina."
    mc "O que foi o da purpurina?"
    show lia neutral
    lia "A gente não fala do da purpurina."
    "Colo o meu no verso do crachá. Fica torto."
    show lia blush
    lia "...Ficou perfeito."
    return

label ch02_ep1_q_all_data:
    show yara explaining
    yara "Dá pra testar com todos os de ontem. Os de amanhã ainda não nasceram."
    mc "Então é sempre entrar no chefe sem saber que golpe ele tem?"
    yara "Dá pra ter um plano. Testa a ficha boa, a torta e a vazia. Você só convidou a boa."
    return

label ch02_ep1_q_hide_error:
    show yara explaining
    yara "É uma rede embaixo do trapézio. A ficha cai, o espetáculo continua."
    mc "E quem caiu? O grupo termina a raid e nem percebe?"
    show yara neutral
    yara "Alguém anota. Rede sem contagem é tapete."
    return

label ch02_ep1_q_net_everywhere:
    show yara neutral
    yara "Aí você nunca mais descobre quem não sabe voar."
    "Ela dá um nó no cabo e puxa."
    return

label ch02_ep1_q_angry:
    show yara neutral
    "Ela dá mais uma volta no cabo. O cabo já tinha acabado."
    yara "Eu ficaria brava se tivesse saído verde."
    mc "Isso é um não?"
    show yara smug
    yara "É um não com termos de uso."
    return

label ch02_ep1_q_my_hands:
    show yara neutral
    yara "Eu ia levar trinta segundos."
    mc "Eu levei nove minutos. Já derrubei dragão em menos."
    yara "E na próxima?"
    "Na próxima eu começo pela última linha. Ela lê isso na minha cara e vai guardar o cabo."
    return

label ch02_ep1_q_none_or_blank:
    show lia explaining
    lia "Não! Texto vazio é um bilhete em branco. Alguém te entregou! Só não escreveu!"
    show lia neutral
    lia "`None` é a mão vazia. Nem bilhete teve."
    mc "Baú vazio e baú nenhum. O Python sabe a diferença?"
    show lia grin
    lia "Sabe e se ofende diferente com cada um!"
    return

label ch02_ep1_q_no_field:
    show lia explaining
    lia "Com colchete, ele faz um escândalo! Com `.get`, vai lá, procura e volta de mão vazia. Educadíssimo!"
    mc "Eu prefiro o educado."
    show lia neutral
    lia "Depende! O educado volta quietinho e ninguém sabe que faltou gente! O escândalo eu ouço da copa!"
    return

label ch02_ep1_q_coffee:
    show lia grin
    lia "Eu já tinha escolhido o ângulo!"
    mc "Num projetor? Por mim?"
    show lia neutral
    lia "...Era café de ontem. O de hoje eu pensava mais um pouco."
    return

label ch02_ep1_q_is_it_a_lot:
    show lia grin
    lia "Perto de todo mundo que joga? É farelo!"
    "Ela olha pro canto do quadro. O 611 está lá, sozinho, na letra da Yara."
    show lia neutral
    lia "Só que ela não apagou. Ela apaga até desenho de gatinho."
    return
