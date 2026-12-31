## Capítulo 1, episódio 1.8 — A primeira coisa com o nome dele
## Texto: openspec/specs/story-script/dialogue/ch01-ep8.md. Spec: openspec/changes/add-ch01-ep8/proposal.md

define ch01_ep8_counter_wheel = QuestionWheel(
    Question("return_or_print", "return e print não dão no mesmo?", "ch01_ep8_q_return_or_print"),
    Question("parentheses", "O que vai dentro dos parênteses?", "ch01_ep8_q_parentheses"),
    Question("why_int", "E pra que o int() no meio?", "ch01_ep8_q_why_int"),
    Question("fork", "Por que o garfo parou?", "ch01_ep8_q_fork", opens=("all_right",)),
    Question("all_right", "Lia. Tudo bem?", "ch01_ep8_q_all_right"),
)

define ch01_ep8_bottle_wheel = QuestionWheel(
    Question("total_gone", "Por que o total sumiu?", "ch01_ep8_q_total_gone"),
    Question("same_name", "Posso usar o mesmo nome dentro e fora?", "ch01_ep8_q_same_name"),
    Question("reads_code", "Você lê código dos outros por gosto?", "ch01_ep8_q_reads_code"),
    Question("where_it_goes", "Pra onde vai isso que eu mandei?", "ch01_ep8_q_where_it_goes"),
)

define ch01_ep8_coins_wheel = QuestionWheel(
    Question("legal", "Isso é legal?", "ch01_ep8_q_legal"),
    Question("she_used_it", "Ela usou a função. No relatório.", "ch01_ep8_q_she_used_it"),
    Question("if_yours", "O que você faria se ela usasse um seu?", "ch01_ep8_q_if_yours"),
)

define ch01_ep8_racks_wheel = QuestionWheel(
    Question("by_hand", "Você mede com a mão?", "ch01_ep8_q_by_hand"),
    Question("first_ticket", "O 118 é o primeiro chamado?", "ch01_ep8_q_first_ticket"),
    Question("why_one", "Por que uma função, se nove cópias funcionavam?", "ch01_ep8_q_why_one"),
    Question("friday", "Hoje é sexta.", "ch01_ep8_q_friday"),
)

define ch01_ep8_places = (
    FreeTimePlace(_("Copa"), "lia", "ch01_ep8_break_room"),
    FreeTimePlace(_("Sala de servidores"), "yara", "ch01_ep8_server_room"),
)

## `ch01_function_name`: o nome que ele deu à primeira função; aparece no desafio, no 1.9, no 2.1 e no 7.7
define CH01_FUNCTION_COUNT = "count_active_players"
define CH01_FUNCTION_WAKE_UP = "wake_up_players"
define CH01_FUNCTION_REALLY_HERE = "who_is_really_here"

## Batidas do log de tempo do playtest
define CH01_EP8_BEAT_NINE = "1.8 Nove blocos, o nome e desafio A"
define CH01_EP8_BEAT_TOTAL = "1.8 O total sumiu e desafio B"
define CH01_EP8_BEAT_FRIDAY = "1.8 Sexta, a persiana, tempo livre e gancho"

label ch01_ep8:
    call dj_run_episode_opening("ch01_ep8") from after_ch01_ep8
    $ dj_playtest.start_chapter(CH01_EP8_BEAT_NINE)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — Comprido
    scene bg pixelneko_break_room with dissolve
    show lia neutral at left with dissolve
    "A máquina de vendas engoliu a minha nota, piscou duas vezes e mostrou uma mensagem."
    on_screen "THANK YOU"
    "Não caiu nada."

    menu:
        "De nada.":
            show lia grin
            lia "Não agradece! Ela se acostuma!"
            "A máquina zumbe. Parece satisfeita."
        "Bater nela com educação.":
            "Dois toques com o nó dos dedos, como quem visita alguém. O biscoito lá dentro balança. Não cai."
            show lia neutral
            lia "Ela sabe que você tá com fome. É assim que ela negocia."
        "Isso foi uma doação ou um gacha?":
            show lia excited
            lia "Gacha! O pity é na quarta nota!"
            mc "Alguém já chegou na quarta?"
            show lia neutral
            lia "O Bento. Saiu um guardanapo."

    "A copa cheira a macarrão instantâneo. A Lia come direto do pote, sentada na bancada. Eu tenho o notebook, a fome e nove servidores."
    "E eu tô orgulhoso. Olha o tamanho disso."
    mc "Lia. Vem ver. Duzentas linhas."
    show lia excited
    lia "Duzentas? Desde a hora do almoço?!"
    "Rolo a tela pra ela. Um bloco. Outro bloco igual. Outro. Demora. Eu rolo devagar, pra durar."
    "Nove servidores, nove blocos iguais. Eu achei que programador bom era o que gastava mais teclado."
    show lia neutral
    lia "...E tá dando certo?"
    on_screen "server 3: 3904"
    on_screen "server 4: 9120"
    on_screen "server 5: 4377"
    mc "O servidor 4 tá animado."
    "A Lia para de mastigar."
    mc "Eu mudei a regra hoje à tarde. Troquei em todos os blocos. Um por um. Nos nove."
    "Conto com o dedo na tela. Troquei em oito."
    lia "O problema não é o quatro, tá? Todo mundo esquece um. O problema é ter nove lugares pra lembrar."
    show lia explaining
    lia "Escreve uma vez só e chama pelo nome! Nove vezes, se quiser! Isso é função!"
    mc "Entendi. Tipo Ctrl+V?"
    "O garfo para no ar. Um fio de macarrão balança e escolhe não cair."
    show lia panic
    lia "Que Ctrl+V?"

    if ch00_lia_reply == CH00_LIA_REPLY_CURIOUS:
        mc "O da pizza fria. O que eu não posso perguntar."
        lia "Então não pergunta! Olha como é fácil!"
    show lia explaining
    lia "É o contrário! Copiar são nove filhos iguais e cada um adoece sozinho! Função é um só, e quando você cura ele, curou nove!"
    "Ela explicou isso em quatro segundos. A Lia é rápida, mas não costuma ser rápida assim."
    show lia grin
    lia "Função é ensinar UMA vez e depois só chamar! Cachorro e código, mesma coisa, só que o cachorro erra menos!"
    call dj_ask_questions("ch01_ep8_counter_wheel", "Dar um nome a ela") from after_ch01_ep8_counter_wheel

    ## CENA 2 — Tatuagem
    "A Lia limpa as mãos na camisa, desce da bancada e apaga a luz da máquina de vendas com a palma. Pra ela não ouvir."
    show lia neutral
    lia "Agora é sério. Nome de código é tatuagem. Você faz em dois segundos e explica pro resto da vida."
    mc "Você já fez alguma ruim?"
    show lia panic
    lia "Tem uma função minha que chama `agora_vai`. Ela não foi."

    menu:
        "`count_active_players`":
            $ ch01_function_name = CH01_FUNCTION_COUNT
            show lia neutral
            lia "...Parece crachá."
            mc "Ela conta jogadores ativos. Eu quero que ela saiba o que faz da vida. Alguém aqui tem que saber."
            show lia grin
            lia "Tá bom! Então ela é a sua primeira funcionária!"
        "`wake_up_players`":
            $ ch01_function_name = CH01_FUNCTION_WAKE_UP
            "A Lia comemora em pé, com o pote na mão. O caldo comemora junto."
            show lia excited
            lia "ISSO! Tem ação! Tem trilha sonora!"
            mc "Ela na verdade só conta quem jogou."
            show lia grin
            lia "Detalhe! Peixe-boi também não é boi!"
        "`who_is_really_here`":
            $ ch01_function_name = CH01_FUNCTION_REALLY_HERE
            "A Lia lê. Não faz piada. Olha pela porta, na direção do telão."
            show lia neutral
            lia "É comprido."
            mc "Troco?"
            lia "Não. Não troca."

    "Escrevo `def`, escrevo o nome e abro parênteses. Tem um cursor piscando dentro de uma coisa que eu inventei."
    mc "Nove blocos vão virar um."
    lia "Vai doer apagar os outros oito. Eu fico aqui do lado."

    call dj_run_manga_panel("function") from after_function
    call dj_run_challenge("ch01_first_function") from after_ch01_first_function

    $ dj_playtest.start_beat(CH01_EP8_BEAT_TOTAL)
    show lia neutral at left
    "Apago. Duzentas linhas. Cento e cinquenta. Sessenta. Nove."
    mc "Ficou pequena."
    show lia grin
    lia "Ficou forte! É a espada, não é o caminhão de espadas!"
    on_screen "server 4: 4210"
    "O servidor 4 voltou a ser só um servidor. Os outros oito nem perceberam."

    ## CENA 3 — A louça
    "A torneira do filtro abre atrás de nós. Ninguém ouviu a porta. A Yara enche uma garrafa e olha pra garrafa."
    show yara neutral at right with dissolve
    yara "Nove servidores?"
    mc "Nove. Com uma função só."
    "A garrafa enche por fora por um segundo."
    yara "Põe o `total` na tela."
    "Fácil. O `total` está lá, eu escrevi, eu lembro dele. Digito cinco letras."
    on_screen "NameError: name 'total' is not defined"
    "Vermelho. Na frente das duas."
    "A minha mão vai até a tampa do notebook. Para em cima dela.{w=0.4} Volta."
    mc "Última linha primeiro. Ele diz que não conhece `total`. Linha doze. A linha doze é a que eu acabei de digitar, fora da função."
    "Ninguém respondeu, porque eu não perguntei."
    "A Lia está olhando muito fixamente pro fundo do pote. Ela funga."
    mc "Você tá chorando?"
    show lia panic
    lia "É a pimenta!"
    "O macarrão é sabor queijo."
    show lia explaining
    lia "O que nasce na função fica na função! Igual pia de copa: aqui dentro é um drama, lá fora ninguém sabe que existe louça!"
    mc "Mas eu mandei imprimir o `total` lá dentro. Ele apareceu."
    yara "Imprimir não é devolver. Eu não trabalho com grito."
    show yara explaining
    yara "Ela te entrega o resultado na saída. Você está deixando cair no chão."

    call dj_run_manga_panel("scope") from after_scope
    call dj_run_challenge("ch01_function_result") from after_ch01_function_result

    "Desta vez tem um pote do lado de fora, com etiqueta. O que a função devolve cai dentro dele."
    on_screen "active_this_week = 33871 (partial)"
    show yara neutral
    yara "Parcial. A semana fecha amanhã, às quatro."
    "Ela lê o número. Depois lê a função, de cima a baixo. São nove linhas. A garrafa já transbordou."
    yara "Manda pra mim."

    menu:
        "Tá ruim?":
            show yara neutral
            yara "Se estivesse, eu dizia aqui."
            show lia neutral
            lia "É verdade. Ela diz. Com número de linha."
        "Mandei. Com assunto e tudo.":
            "O celular dela vibra. Ela lê o assunto: 'minha primeira'. Põe o celular no bolso com a tela virada pra dentro."
            show yara smug
            yara "Recebido."
        "Pode ficar. Eu tenho outra igual.":
            show yara smug
            yara "Não tem. Agora só existe uma. Era essa a ideia."
            mc "...Eu devia ter feito um backup do orgulho."

    hide lia
    show yara neutral at left
    with dissolve
    call dj_ask_questions("ch01_ep8_bottle_wheel", "Boa noite, Yara") from after_ch01_ep8_bottle_wheel

    hide yara with dissolve
    "Ela sai. A garrafa ficou na pia."
    show lia grin at left with dissolve
    lia "'Manda pra mim'! Três palavras! Eu ganhei quatro uma vez e fiquei gripada!"

    ## Sexta. O mapa mostra o dia pelo episódio: o 1.9 é o que a lista chama de sexta-feira.
    $ dj_playtest.start_beat(CH01_EP8_BEAT_FRIDAY)
    call dj_run_city_morning("ch01_ep9", "ch01_cafe_friday") from after_ch01_ep8_morning

    ## CENA 4 — Um espaço
    $ dj_play_bgm(DJ_BGM_OFFICE)
    scene bg pixelneko_corridor with dissolve
    "Sexta. O dia do contrato. Dormi pouco e escovei os dentes duas vezes, com a mesma escova, espero."
    "Passo pela porta de vidro da sala de dados. A Yara está de costas. O monitor, não."
    "É o relatório oficial. O que vai pro Bento. Tem o logo do gato, tem numeração de página. E, no meio, uma linha que eu conheço."
    on_screen "total = [ch01_function_name](players)"
    mc "{i}(Uma linha com um nome que eu inventei, no relatório dela.){/i}"
    "O corredor tem uma parede. Encosto nela. Não sento no chão, porque alguém ia perguntar."
    "Comparo com a minha versão, no celular. Ela mexeu em uma coisa. Depois da vírgula, faltava um espaço."
    "Bato no vidro."
    show yara shock at left with dissolve
    "Ela troca de tela tão rápido que o monitor faz barulho. Agora ele mostra um sol, uma nuvem e a palavra 'sábado'."

    menu:
        "É a minha função?":
            show yara blush
            yara "É a previsão do tempo."
            mc "Com numeração de página?"
            yara "Tá prevista uma frente fria. ...Era isso que você queria?"
        "Não dizer nada. Sorrir.":
            "Ela pega o controle da persiana. Sem desviar o olho, sem piscar, aperta."
            "A persiana desce. É elétrica. Leva onze segundos. A gente se olha durante os onze."
            "Paro de ver o rosto dela na altura do nariz. A orelha está vermelha."
            hide yara with dissolve
        "Ela fica bem no seu monitor.":
            "A Yara olha pro sol, pra nuvem e pra palavra 'sábado', nessa ordem, procurando uma saída."
            show yara blush
            yara "É uma frente fria."
            mc "Tá fazendo sol na tela."
            yara "É uma frente fria discreta."

    scene bg pixelneko_data_room
    show yara neutral at left
    with dissolve
    yara "Entra. Fecha a porta. O ar foge."

    if ch01_function_name == CH01_FUNCTION_COUNT:
        show yara neutral
        yara "Nome óbvio."
        show yara smug
        yara "Ótimo."
    elif ch01_function_name == CH01_FUNCTION_WAKE_UP:
        show yara neutral
        yara "Ela não acorda ninguém."
        "Ela fala isso com a mão no teclado. Tem um botão de renomear. Ela não aperta."
    elif ch01_function_name == CH01_FUNCTION_REALLY_HERE:
        show yara neutral
        yara "O nome é uma pergunta."
        yara "...Deixa assim."

    show yara explaining
    yara "Faltava um espaço. Depois da vírgula. Eu pus."

    menu:
        "Só isso?":
            show yara neutral
            yara "Só isso."
            "Ela percebe o que acabou de dizer. Abre a gaveta, fecha a gaveta."
            mc "Vou dizer pra Lia que foram duas palavras."
        "Obrigado por ler até o fim.":
            "A caneta dela para. Ela não estava escrevendo."
            show yara neutral
            yara "São nove linhas. É rápido."
            "Ela não disse quantas vezes."
        "Aquele espaço era estilo pessoal.":
            show yara smug
            yara "Era. Agora é estilo da casa."
            mc "Então a casa tem o meu estilo, menos um espaço."
            yara "Aceito essa conta."

    "Silêncio. Ela puxa a gola da jaqueta, uma vez, com dois dedos."
    show yara blush
    yara "Esta sala está quente."
    "O visor marca 16."

    if ch00_farewell == CH00_FAREWELL_YARA:
        mc "Você disse isso no domingo. Era pra ter aberto um chamado."
        yara "Estou abrindo."
    else:
        mc "Ali diz dezesseis."
        yara "O visor está com defeito. Vou abrir um chamado."
    "Ela abre. Na minha frente. Digitando com força."

    $ dj_open_chat("maintenance")
    chat_ticket "Nº 118. Yara: 'Sala de dados quente. Desde agora há pouco.'"
    chat_maintenance "Medimos. 16."
    chat_yara "Meçam de novo."

    menu:
        "Confirmo. Insuportável.":
            "Escrevo de casaco, com a respiração fazendo fumacinha."
            chat_maintenance "Dois votos. Vamos mandar um termômetro maior."
        "Aqui de dentro, 16.":
            chat_yara "Ninguém te perguntou."
            "Ela está a um metro de mim. Podia ter dito."
        "Tá prevista uma frente fria.":
            "Atrás do monitor, alguém faz um som que, em outra pessoa, seria uma risada."
            chat_maintenance "Qual é a relação com o chamado?"
            chat_yara "Nenhuma. Encerrem o comentário."

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Antes que a sexta comece de verdade"), "ch01_ep8_places") from after_ch01_ep8_free_time

    ## GANCHO
    scene bg pixelneko_data_room
    show yara neutral at left
    with dissolve
    $ dj_open_chat("general")
    chat_bento "Hoje, 17h, FESTA! 🎈 Vamos comemorar 50 mil jogadores ativos na semana!"
    chat_bento "Yara, me passa o número certinho pro discurso? 💛"
    $ dj_close_chat()
    mc "O número sai do seu relatório."
    "Ela olha pra tela onde, há dez minutos, estava fazendo sol."
    yara "E o relatório usa a sua função."
    "Do corredor vem um som de gás. Alguém já está enchendo os balões."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep8_bond
    jump expression dj_next_episode_label("ch01_ep9")

label ch01_ep8_break_room:
    scene bg pixelneko_break_room with dissolve
    "A máquina de vendas está cuspindo moedas. A Lia segura a camisa aberta embaixo, como quem colhe fruta."
    show lia excited at left with dissolve
    lia "Ela devolveu! Com JUROS! Eu fiz um carinho no botão de troco e ela se abriu!"
    call dj_ask_questions("ch01_ep8_coins_wheel", "Voltar") from after_ch01_ep8_coins_wheel
    return

label ch01_ep8_server_room:
    scene bg pixelneko_server_room with dissolve
    show yara neutral at left with dissolve
    "Ela está com a palma da mão encostada na lateral de um servidor e os olhos fechados. Abre um."
    yara "Dezenove."
    mc "O visor diz dezesseis."
    yara "O visor nunca encostou nele."
    call dj_ask_questions("ch01_ep8_racks_wheel", "Voltar") from after_ch01_ep8_racks_wheel
    return

label ch01_ep8_q_return_or_print:
    show lia explaining
    lia "Não! O `print` conta a novidade na janela! O `return` põe a coisa na sua mão!"
    mc "Se a função só imprime, eu fico sabendo, mas fico de mão vazia."
    show lia neutral
    lia "Igual à máquina. Ela disse obrigado. Cadê o biscoito?"
    return

label ch01_ep8_q_parentheses:
    show lia explaining
    lia "O ingrediente! Hoje você entrega os jogadores do servidor 1, amanhã os do 2! A receita não muda!"
    mc "E se eu entregar os parênteses vazios?"
    show lia grin
    lia "Ela reclama! Com razão! Ninguém cozinha promessa!"
    return

label ch01_ep8_q_why_int:
    show lia explaining
    lia "Porque nas fichas as partidas vêm como texto. Lembra do trenzinho de terça?"
    mc "Eu tento esquecer todo dia, por volta das dez."
    show lia neutral
    lia "Então põe o `int()`, que ele lembra por você."
    return

label ch01_ep8_q_fork:
    show lia grin
    lia "Respeito! Um minuto de silêncio pelo macarrão!"
    mc "Foram três segundos."
    show lia neutral
    lia "Era um macarrão pequeno."
    return

label ch01_ep8_q_all_right:
    "Ela mexe o caldo. Já não tem mais nada pra mexer."
    show lia neutral
    lia "Tudo. É que copiar é rápido, sabe? Na hora parece que alguém te salvou."
    show lia excited
    lia "Bora! Nome! Falta o nome!"
    return

label ch01_ep8_q_total_gone:
    show yara explaining
    yara "Não sumiu. Ele só existe enquanto a função roda. Quando ela termina, desmontam o escritório."
    mc "Trabalhou nove linhas e foi embora sem crachá."
    show yara neutral
    yara "Deixou o resultado na mesa. É mais do que muita gente faz."
    return

label ch01_ep8_q_same_name:
    show yara explaining
    yara "Pode. São dois potes em duas salas. Um não sabe do outro."
    mc "E eu sei qual é qual?"
    show yara smug
    yara "Às seis da tarde, não. Usa dois nomes."
    return

label ch01_ep8_q_reads_code:
    yara "Até a última linha."
    mc "Isso não respondeu."
    "Ela fecha a torneira. A garrafa está pela metade."
    return

label ch01_ep8_q_where_it_goes:
    show yara neutral
    yara "Pra minha caixa de entrada."
    mc "E depois?"
    yara "Depois é sexta."
    return

label ch01_ep8_q_legal:
    show lia neutral
    lia "É emocionante. Legal eu não sei."
    mc "Tem mais do que eu pus."
    show lia grin
    lia "Ela tava guardando isso há anos! Era só alguém perguntar!"
    return

label ch01_ep8_q_she_used_it:
    "A Lia larga as moedas. Todas. No chão. Algumas ainda estão rolando quando ela me abraça."
    show lia excited
    lia "Com o nome? Ela deixou o nome?!"
    mc "Só pôs um espaço."
    show lia neutral
    lia "No meu primeiro ela pôs vinte e sete comentários. ...Um espaço. Olha só pra você."
    return

label ch01_ep8_q_if_yours:
    show lia grin
    lia "Emoldurava! Com luzinha!"
    show lia neutral
    lia "...Não. Eu ia ler de novo. Pra ver se era meu mesmo."
    return

label ch01_ep8_q_by_hand:
    yara "Mão não quebra."
    "Ela pega o meu pulso e põe a minha palma no metal. Está morno. Ela solta antes de eu ter certeza de qual dos dois."
    show yara blush
    yara "Viu. Dezenove."
    return

label ch01_ep8_q_first_ticket:
    show yara smug
    yara "O primeiro meu. Os outros são quase todos da Lia. Sobre uma cadeira."
    mc "O que a cadeira tem?"
    show yara neutral
    yara "A Lia."
    return

label ch01_ep8_q_why_one:
    show yara explaining
    yara "Você errou em uma de nove. Quem viu?"
    mc "Eu. Porque o número ficou absurdo."
    show yara neutral
    yara "E se tivesse ficado só um pouco errado?"
    "Uma luzinha verde pisca no servidor. De repente eu desconfio dela."
    return

label ch01_ep8_q_friday:
    show yara neutral
    yara "Eu sei que dia é."
    "Ela tira um post-it do bolso, lê e guarda. Deu para ver a data de hoje."
    yara "Almoça direito."
    return
