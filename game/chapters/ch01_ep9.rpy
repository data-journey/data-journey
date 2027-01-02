## Capítulo 1, episódio 1.9 — Ninguém queria
## Texto: openspec/specs/story-script/dialogue/ch01-ep9.md. Spec: openspec/changes/add-ch01-ep9/proposal.md

define ch01_ep9_witnesses_wheel = QuestionWheel(
    Question("answer_first", "Por que escolher a resposta antes de rodar?", "ch01_ep9_q_answer_first"),
    Question("test_fails", "E se o teste der errado, o que acontece?", "ch01_ep9_q_test_fails"),
    Question("ten_thousand", "Lia, dez mil é muito mesmo?", "ch01_ep9_q_ten_thousand"),
    Question("already_knew", "Yara, você já sabia?", "ch01_ep9_q_already_knew", opens=("why_silent",)),
    Question("why_silent", "Por que você não falou?", "ch01_ep9_q_why_silent"),
)

define ch01_ep9_fork_wheel = QuestionWheel(
    Question("test_proves", "Um teste prova que tá tudo certo?", "ch01_ep9_q_test_proves"),
    Question("line_fell", "Por que a linha caiu, se ninguém saiu hoje?", "ch01_ep9_q_line_fell"),
    Question("why_812", "Por que 8h12?", "ch01_ep9_q_why_812"),
    Question("bento_ok", "O Bento vai ficar bem?", "ch01_ep9_q_bento_ok"),
)

define ch01_ep9_slice_wheel = QuestionWheel(
    Question("other_zero", "E o outro zero? Eram dois.", "ch01_ep9_q_other_zero"),
    Question("afraid", "Você ficou com medo de eu ir embora?", "ch01_ep9_q_afraid"),
    Question("day_zero", "Por que você chama de dia zero?", "ch01_ep9_q_day_zero"),
)

define ch01_ep9_parapet_wheel = QuestionWheel(
    Question("monday", "Segunda vai ser mais fácil?", "ch01_ep9_q_monday"),
    Question("in_my_place", "Você ia falar o número no meu lugar.", "ch01_ep9_q_in_my_place"),
    Question("standing", "Dá pra ficar parado aqui sem ninguém perguntar?", "ch01_ep9_q_standing"),
)

define ch01_ep9_places = (
    FreeTimePlace(_("Lobby"), "lia", "ch01_ep9_lobby"),
    FreeTimePlace(_("Terraço"), "yara", "ch01_ep9_rooftop"),
)

## O cargo muda quando ele assina o contrato
define CH01_ROLE_INTERN = "estagiario_sobrevivente"

## Batidas do log de tempo do playtest
define CH01_EP9_BEAT_PROOF = "1.9 Quarenta mil e desafio A"
define CH01_EP9_BEAT_REPORT = "1.9 Relatório e desafio B"
define CH01_EP9_BEAT_PARTY = "1.9 Dezessete horas, o ok e o elevador"
define CH01_EP9_BEAT_ZERO = "1.9 Dia zero, tempo livre e gancho"

label ch01_ep9:
    call dj_run_episode_opening("ch01_ep9") from after_ch01_ep9
    $ dj_playtest.start_chapter(CH01_EP9_BEAT_PROOF)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — Cinquenta mil
    scene bg pixelneko_data_room with dissolve
    "Do outro lado do vidro tem uma fileira de balões dourados. `50 MIL`. O zero está murchando."
    "Quatro e dez. A semana fechou às quatro. A função começa a passar pelos nove servidores, um de cada vez."
    "Hoje sai o contrato. Tô de camisa passada. Minha mãe passou por vídeo, me dando ordens."
    show yara neutral at right
    show lia excited at left
    with dissolve
    lia "Vai, [ch01_function_name]! Cinquenta mil! Cinquenta mil!"
    on_screen "active_this_week = 40112"
    "A Lia continua com os braços pra cima. Eles descem um de cada vez."
    show lia neutral
    lia "...Falta carregar o resto, né?"
    yara "Não tem resto. São nove."

    menu:
        "Eu quebrei. Onde foi que eu quebrei?":
            "Já tô rolando a tela. Seis linhas. Rolo de novo, como se pudesse aparecer uma sétima com a culpa."
            show yara neutral
            yara "Tira a mão do teclado. Lê primeiro."
        "A função funcionou ontem com vocês duas olhando.":
            show lia neutral
            lia "Funcionou. Eu chorei de pimenta e tudo."
            mc "Então ela tá certa. Eu odeio essa frase."
        "Olhar pros balões.":
            "O Bento escolheu dourado. Alguém subiu numa cadeira pra pendurar. Alguém soprou aquele zero."
            "A Lia vem pro meu lado e olha também. Ela segurou a escada, eu acho. Ela sempre segura a escada."

    mc "Eu queria muito que tivesse um bug."
    show yara neutral
    yara "Eu também."
    "Ela não está surpresa. Está cansada, como quem recebe uma carta que já sabia que vinha."
    show lia panic
    lia "Dez mil a menos! Isso é um ginásio! Um ginásio que comprou ingresso e não tem ninguém sentado!"
    show yara explaining
    yara "Antes de falar o que ninguém quer ouvir, prova pra você."
    mc "Como se prova uma conta?"
    yara "Com uma pequena. Cinco fichas que você conhece. Você decide a resposta à mão, antes. Depois roda."

    ## As duas respondem, uma de cada vez, à esquerda; a direita é da roda.
    hide yara
    show lia neutral at left
    with dissolve
    call dj_ask_questions("ch01_ep9_witnesses_wheel", "Escolher as cinco fichas") from after_ch01_ep9_witnesses_wheel
    show lia neutral at left
    show yara neutral at right
    with dissolve

    "Escolho as minhas testemunhas. A primeira é o ZecaPudim. Cinco e quarenta, todo dia. Se alguém joga nesse mundo, é ele."
    lia "Põe a minha. Eu joguei ontem. Perdi, mas joguei."
    "A Yara digita uma conta nível 12 e não diz de quem é. A gente também não diz."
    "A quarta é a `StarLuna_01`."
    mc "E a quinta sou eu."
    "Preencho a minha ficha. Partidas nesta semana: zero. Passei cinco dias aprendendo a contar jogadores e não fui um."
    "Faço a conta nos dedos e anoto num papel. Viro o papel pra baixo."

    ## A nota é a do Cap. 0: `after_testing_debugging` já existe lá, então o ponto de volta daqui tem outro nome.
    call dj_run_manga_panel("testing_debugging") from after_ch01_ep9_testing_debugging
    call dj_run_challenge("ch01_first_assert") from after_ch01_first_assert

    on_screen "1 passed"
    "Desviro o papel. Três. A tela diz três. Zeca, Lia e a conta de ninguém."
    "Teste verde. Nunca odiei tanto uma cor."
    show lia neutral
    lia "Então é isso mesmo."
    show yara neutral
    yara "É isso mesmo. Quatro e trinta e um. Agora escreve."

    ## CENA 2 — Dezesseis e cinquenta e oito
    $ dj_playtest.start_beat(CH01_EP9_BEAT_REPORT)
    "Limpar os nomes. Separar quem jogou. Contar. Escrever. É tudo o que eu fiz nesta semana, só que em fila e sem respirar."
    show lia explaining
    lia "Você já fez cada pedaço! Agora é só uma raid com os cinco dias de uma vez!"

    call dj_run_challenge("ch01_weekly_report") from after_ch01_weekly_report

    "O relatório tem quatro partes. Falta a primeira linha. É a única que o Bento vai ler."

    menu:
        "Só o número.":
            on_screen "Active players this week: 40,112."
            show yara neutral
            yara "Cabe na tela. Bom."
            "Parece pequeno, sozinho ali. Deixo mesmo assim."
        "O número e um pedido de desculpas.":
            on_screen "Active players this week: 40,112. We are sorry."
            "A Yara põe o dedo no `backspace` e segura. As desculpas vão embora de trás pra frente."
            show yara neutral
            yara "Você não fez os dez mil sumirem. Você contou."
        "O número e uma pergunta.":
            on_screen "Active players this week: 40,112. Who are the others?"
            "O dedo da Yara vai até o `backspace`. Fica em cima dele. Sai."
            show yara neutral
            yara "Deixa."

    "A impressora solta a folha. Dezesseis e cinquenta e oito."
    yara "É esse. Não muda nem uma vírgula daqui até lá."
    show lia neutral
    lia "Quer que eu entre com você ou quer que eu entre na frente?"
    mc "Do lado tá bom."

    ## CENA 3 — Dezessete horas
    $ dj_playtest.start_beat(CH01_EP9_BEAT_PARTY)
    scene bg pixelneko_meeting_room
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "A mesma mesa de terça. A caixinha de som no centro ganhou um laço de fita. A sala está cheia, e o pessoal de Arte trouxe apito."
    bento "Boa tarde, família! Prontos pra gritar? Yara, [player_name], cadê o meu número?"

    if ch01_bad_news == CH01_BAD_NEWS_DIRECT:
        bento "Ih, silêncio. É o [player_name] que vai falar, né? Tá. Já tô sentado."
        mc "{i}(Terça ele disse que doeu. Mesmo assim, sentou.){/i}"
    elif ch01_bad_news == CH01_BAD_NEWS_JOKE:
        bento "Vai, [player_name]! Manda aquela sua! A das velas foi ótima!"
        "Ele espera a piada. Eu procuro uma. Tem um balão murcho, tem um laço na caixinha. Não falta material."
        mc "Hoje eu não trouxe."
    elif ch01_bad_news == CH01_BAD_NEWS_PRIVATE:
        bento "...Você quer me levar pro corredor de novo?"
        "Ele perguntou baixinho. A sala inteira ouviu, porque ele é uma caixa de som."
        mc "Não. Desta vez é pra todo mundo."

    "A Yara abre a boca. Ela ia dizer. Ela ia pôr o nome dela na frente do meu."
    mc "Quarenta mil."
    "O zero do balão termina de murchar. Leva quatro segundos e faz barulho o tempo todo."
    mc "O número é quarenta mil. Eu conferi de dois jeitos. Desculpa pelos balões."
    bento "Quarenta... Mas a gente encomendou cin—{nw}"
    "A caixinha chia e desliga. Ninguém encostou nela."

    ## CENA 4 — "ok". Sem música daqui até a Lia chegar no lobby.
    $ dj_silence_bgm()
    "O telefone da Yara acende em cima da mesa. Depois o da Lia. Depois todos."
    on_screen "Bento está digitando..."
    "Um minuto. Alguém de Arte guarda o apito no bolso."
    "Quatro minutos."

    $ dj_open_chat("general")
    chat_bento "ok"
    "Minúsculo. Sem ponto. Sem emoji."
    "A sala inteira relê duas letras, procurando a terceira."
    $ dj_close_chat()

    menu:
        "Escrever alguma coisa.":
            "Escrevo 'desculpa'. Apago. Escrevo 'obrigado'. Apago. Mando um ponto, sem querer."
            "A Yara reage ao meu ponto com um ponto. Hoje eu entendo o que ele quer dizer."
        "Virar o celular pra baixo.":
            "A tela encosta na madeira. O silêncio continua do mesmo tamanho."
            show lia neutral
            lia "Ele nunca esqueceu o emoji. Nem no dia em que o prédio alagou."
        "Levantar e soltar os balões da parede.":
            "Ninguém pediu. Desço o cinco. Desço o zero murcho. Alguém de Arte vem e pega o `MIL` do outro lado."
            "A gente dobra o `MIL` ao meio, feito lençol. Ele não olha pra mim. Também não vai embora."

    scene bg pixelneko_meeting_room with dissolve
    "As pessoas saem de lado, em silêncio."
    "A Lia foi chamada no telefone. A Yara ficou relendo a folha. Ninguém está olhando pra mim."
    "Hoje saía o contrato."

    ## CENA 5 — O elevador. Quase muda: a ilustração já traz a Yara, nenhum sprite por cima.
    "Tiro o crachá provisório do pescoço. Ponho na mesa, alinhado com a borda. O RH cobra."
    "O gato do crachá continua sorrindo. Ele não leu o relatório."
    scene bg pixelneko_lobby with dissolve
    "Desço sem casaco. Só percebo no meio do lobby."
    "Aperto o botão do elevador. No domingo eu apertei esse mesmo botão torcendo pra ele demorar."
    "Ele vem rápido."
    "Entro. Não olho pro telão. A porta começa a fechar."
    "Um pé."

    scene cg ch01_elevator_door with dissolve
    "A porta bate no sapato da Yara e abre de novo. Ela veio pela escada. Dá pra ouvir a respiração. Ela não quer que dê."
    "O meu crachá está numa mão. Na outra, um papel."
    yara "Você trouxe o número certo."
    "{w=0.6}..."
    yara "Ninguém queria."
    "Ela estende o papel. A porta tenta fechar outra vez. Ela não tira o pé."
    "'Contrato de estágio.' O meu nome, inteiro, sem erro. Embaixo, uma assinatura curta, que não perde tempo. A dela."

    if ch00_first_impression == CH00_IMPRESSION_BOLD:
        yara "Você pediu pra ser testado. Acabou o teste."
    else:
        yara "Até sexta era teste. É sexta."

    menu:
        "Isso é pena?":
            yara "Pena não tem cláusula de vale-transporte."
            "Procuro. Cláusula sete. Tem."
            "Ela conferiu o preço do meu ônibus. Os centavos estão certos."
        "Posso ler antes?":
            "Ela não esperava essa. O pé dela quase sai da porta."
            yara "...Até o fim. Quase ninguém lê."
            "Leio. Ela fica ali. A porta bate no sapato dela mais três vezes, e ela não me apressa nenhuma."
        "Achei que eu era turista.":
            yara "Turista não assina ponto."
            "Ela passa o cordão do crachá por cima da minha cabeça, rápido, e recolhe a mão como se o plástico queimasse."
            yara "Segunda. Nove."

    "No rodapé tem uma linha pequena, dessas que a impressora põe sozinha. A data de hoje. A hora: 8h12."
    "Oito e doze. Antes da festa. Antes do número. Antes de eu bater no vidro."
    mc "Foi impresso às 8h12."
    "Ela olha o papel. Olha o Dragão. Não tem ar-condicionado perto pra culpar."
    yara "A impressora adianta."

    ## CENA 6 — Dia zero
    $ dj_playtest.start_beat(CH01_EP9_BEAT_ZERO)
    scene bg pixelneko_lobby
    show yara neutral at right
    with dissolve
    "Saio do elevador. Crachá de volta no pescoço."
    "Assino na parede, embaixo do Dragão, porque o balcão ficou longe de repente. A caneta falha no sobrenome."
    $ set_player_role(CH01_ROLE_INTERN)

    if ch00_lobby_focus == CH00_LOBBY_POSTER:
        mc "{i}(Domingo eu vim ver a asa. Hoje ela segurou a folha pra mim.){/i}"

    $ dj_play_bgm(DJ_BGM_OFFICE)
    show lia panic at left, hop
    lia "Não vai EMBORA! Eu trouxe— ele já foi?— você tá aqui!"
    "A Lia freia no piso com um prato na mão. Em cima, a última fatia do bolo de quinta. Na cobertura ainda dá pra ler `TA!`."
    show lia neutral
    lia "Eu fui buscar isso. Aí voltei e tinha só a sua cadeira. E o seu casaco."
    "Ela estava com o meu casaco nos ombros. Veste ele em mim, torto, com o prato na outra mão."
    mc "Eu assinei, Lia."
    "Ela lê a assinatura. Lê de novo. Procura alguma coisa no bolso da camisa."
    "É uma vela. Tem um pouco de cobertura velha na base. Terça-feira, 30050. O zero que ela tirou do bolo."
    show lia excited
    lia "Dia zero! Igual lista!"
    mc "Você guardou."
    show lia grin
    lia "Eu disse que uma hora faltava um zero!"
    "Ela acende. A chama treme com o ar-condicionado. Nós três fazemos uma parede em volta, sem combinar."

    menu:
        "Fazer um pedido em silêncio.":
            "Fecho os olhos. Era pra pedir um SSR. Peço segunda-feira."
            show lia excited
            lia "Pediu o quê? Não conta! Conta!"
            show yara smug
            yara "Se foi a cafeteira, foi negado."
        "Soprem comigo.":
            "A Lia sopra com o corpo inteiro. A Yara inclina a cabeça cinco graus e solta o ar pelo nariz."
            show lia grin
            lia "Ela participou! Eu vi! Você viu!"
            show yara blush
            yara "Eu respirei."
        "Esse zero é por quem não estava na cadeira do ginásio.":
            "Ninguém ri. A Lia segura o prato mais alto."
            show lia neutral
            lia "...Tá. Mas o próximo é por você."

    "Fumaça. Cheiro de aniversário. A Yara vai até o painel atrás do telão e tira um cabo do lugar."
    show yara neutral
    yara "Essa linha mostra a semana. Até hoje, ela lia do sistema antigo. Agora lê da sua conta."
    yara "Você quer apertar ou eu aperto?"
    "A gente olha os três. Tem gente de Arte parada na porta. O segurança. A moça do RH."
    "Aperto."
    "A linha vermelha despenca. Desce, desce, passa por onde eu achava que era o chão e continua."
    mc "{i}(É a primeira vez que ela diz a verdade. Ela é feia.){/i}"
    lia "Oi, linha."
    "Em cima dela, em letras grandes, o total de jogadores não se mexeu. `200 MIL`. Azul, com sombra, muito bem vestido."
    yara "É uma semana. Uma semana não é o jogo inteiro."
    "Ela disse isso pra mim. Olhando pro telão. Por um segundo a mais. Depois, põe o cabo antigo no bolso. Hoje ninguém mexe naquele número."

    hide yara
    show lia neutral at left
    with dissolve
    call dj_ask_questions("ch01_ep9_fork_wheel", "Guardar a vela") from after_ch01_ep9_fork_wheel
    ## O chat ocupa a direita: a Lia fica sozinha à esquerda.
    show lia neutral at left

    "Dezoito e vinte e sete. Todos os celulares do lobby acendem de uma vez."

    $ dj_open_chat("general")
    chat_bento "Obrigado por me contar. Foi só uma semana fraca! 40 mil é MUITA gente! 🥹"
    "Um emoji. A Lia abraça o celular."

    menu:
        "40.112. Eu contei.":
            chat_bento "E DOZE! Eu adorei os doze! 💛"
            "A Yara lê a minha mensagem e a dele. Dá um ponto só na minha."
        "Desculpa pelo silêncio de quatro minutos.":
            chat_bento "Era eu que tava digitando! Escrevi dezesseis versões! Fiquei com a menor 😅"
            show lia neutral
            lia "Eu queria ler a número sete. Aposto que tinha gatinho."
        "Obrigado por ter sentado pra ouvir.":
            chat_bento "Depois eu levantei! Depois sentei de novo! 🪑"
            "Imagino o Bento sozinho numa sala que eu nunca vi, com uma cadeira e um apito que ele não usou."

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Sexta, depois"), "ch01_ep9_places") from after_ch01_ep9_free_time

    ## GANCHO
    $ dj_silence_bgm()
    scene bg pixelneko_lobby_night with dissolve
    "Oito da noite. O lobby está vazio. No pedestal do gato, uma vela apagada em forma de zero."
    show lights_out zorder 5
    "A luz apaga. Levanto o braço."
    hide lights_out
    show lobby_player_line at lobby_screen_line
    "No telão, a linha continua no fundo do gráfico."
    mc "Dez mil contas entram e ninguém joga."
    "Penso na caixa de sapato. No barbante."
    mc "Se não são jogadores... quem são?"

    if ch01_dalva_rule:
        mc "{i}(Uma eu sei. Ela manda pão.){/i}"

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep9_bond
    jump expression dj_next_episode_label("ch02_ep1")

label ch01_ep9_lobby:
    scene bg pixelneko_lobby with dissolve
    show lia neutral at left with dissolve
    "Dividimos a fatia no chão, encostados no pedestal do gato. Um garfo só. Ela insiste que é o da gaveta de cabos."
    lia "Metade, metade. E o `!` é meu, que eu gritei mais."
    call dj_ask_questions("ch01_ep9_slice_wheel", "Voltar") from after_ch01_ep9_slice_wheel
    return

label ch01_ep9_rooftop:
    scene bg pixelneko_rooftop with dissolve
    show yara neutral at left with dissolve
    "Um pregador ficou esquecido no varal. Ela passa por ele, volta e o alinha com a parede."
    "Lá embaixo, a rua acende. Encostamos no parapeito, com um metro entre os cotovelos."
    call dj_ask_questions("ch01_ep9_parapet_wheel", "Voltar") from after_ch01_ep9_parapet_wheel
    return

label ch01_ep9_q_answer_first:
    hide lia
    show yara explaining at left
    yara "Se você olha o resultado primeiro, vai achar que sempre concordou com ele."
    mc "Eu faço isso com roupa."
    hide yara
    show lia grin at left
    lia "Eu faço com franja!"
    return

label ch01_ep9_q_test_fails:
    hide yara
    show lia explaining at left
    lia "O `assert` para tudo e fica vermelho! Ele é aquele amigo que não deixa você sair com a blusa do avesso!"
    mc "E se der certo?"
    show lia neutral
    lia "Aí ele não fala nada. É o silêncio bom."
    return

label ch01_ep9_q_ten_thousand:
    hide yara
    show lia neutral at left
    "Ela começa a desenhar cadeirinhas no quadro. Enche um canto. Enche outro. Olha pro quadro. Olha pra caneta."
    lia "Vai faltar quadro."
    return

label ch01_ep9_q_already_knew:
    hide lia
    show yara neutral at left
    yara "Desconfiar não é saber."
    mc "Desde quando você desconfia?"
    "Ela puxa da gaveta um papel dobrado. São números, com data. O de cima é de domingo. O papel já está mole nas dobras."
    yara "Agora tem uma conta. Antes, tinha só isso."
    return

label ch01_ep9_q_why_silent:
    hide lia
    show yara neutral at left
    yara "Eu ia falar o quê? 'Eu acho'?"
    "Ela dobra o papel pelas mesmas linhas."
    return

label ch01_ep9_q_test_proves:
    hide lia
    show yara explaining at left
    yara "Prova que está certo pras cinco fichas que você imaginou."
    mc "E pras que eu não imaginei?"
    show yara neutral
    yara "Essas aparecem sozinhas. Em geral, segunda."
    return

label ch01_ep9_q_line_fell:
    hide yara
    show lia explaining at left
    lia "Ninguém saiu! A gente que parou de contar cadeira vazia! O ginásio sempre teve esse tanto de gente!"
    mc "Então a gente não perdeu dez mil jogadores."
    show lia neutral
    lia "Não. Foi isso que eu não consegui explicar pro pessoal do apito."
    return

label ch01_ep9_q_why_812:
    hide lia
    show yara neutral at left
    "A Yara corta um pedaço de bolo com muita precisão. Não come."
    yara "Às 8h10 eu terminei de ler a sua função."
    "Às 8h50 ela me mostrou um sol, uma nuvem e a palavra 'sábado'."
    return

label ch01_ep9_q_bento_ok:
    hide yara
    show lia neutral at left
    lia "Ele tá relendo o próprio 'ok'. Eu aposto. Ele deve ter estranhado também."
    hide lia
    show yara neutral at left
    yara "Ele abriu o relatório às 17h09. Está na página três. Ninguém nunca chegou na página três."
    return

label ch01_ep9_q_other_zero:
    "Ela bate no bolso da camisa. Faz um barulhinho de cera."
    show lia grin
    lia "Reserva! Você acha que esse foi o último dia zero?"
    return

label ch01_ep9_q_afraid:
    show lia grin
    lia "Eu? Eu corri por esporte!"
    "Ela separa a cobertura do bolo com o garfo. Separa bem direitinho."
    show lia neutral
    lia "Aquela porta fecha rápido. Eu só não queria que ela fechasse e eu tivesse ido buscar bolo."
    return

label ch01_ep9_q_day_zero:
    show lia explaining
    lia "Porque é o único dia em que ninguém errou ainda! Ele tá procurando o outro pé do tênis!"
    mc "E esta semana?"
    show lia neutral
    lia "Foi a porta de casa."
    return

label ch01_ep9_q_monday:
    show yara neutral
    yara "Segunda vai ser pior."
    "Ela fala olhando a rua. Do jeito que os outros dizem 'aparece lá em casa'."
    mc "Nove em ponto?"
    show yara smug
    yara "Oito e cinquenta e nove também serve."
    return

label ch01_ep9_q_in_my_place:
    show yara neutral
    yara "Ia."
    mc "Por quê?"
    yara "Você não tinha contrato."
    "Ela tinha. No bolso. Desde as 8h12."
    return

label ch01_ep9_q_standing:
    yara "Dá."
    "Ficamos."
    "Quando esfria, o metro entre os cotovelos já não é um metro. Não vi quem mediu."
    return
