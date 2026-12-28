## Capítulo 1, episódio 1.1 — Bom dia, VISITOR
## Texto: openspec/specs/story-script/dialogue/ch01-ep1.md. Spec: openspec/changes/add-ch01-ep1/proposal.md

define ch01_ep1_lia_wheel = QuestionWheel(
    Question("python", "Antes de tudo: o que é Python?", "ch01_ep1_q_python", opens=("answers",)),
    Question("answers", "E ele responde como?", "ch01_ep1_q_answers"),
    Question("store", "Como assim, guardar um nome?", "ch01_ep1_q_store", opens=("swap", "quotes")),
    Question("swap", "E se eu trocar o que tem no pote?", "ch01_ep1_q_swap"),
    Question("quotes", "Pra que servem as aspas?", "ch01_ep1_q_quotes"),
    Question("yara", "Como é trabalhar com a Yara?", "ch01_ep1_q_yara", opens=("good",)),
    Question("good", "E isso é bom?", "ch01_ep1_q_good"),
    Question("lia", "E você? O que faz quando não tá salvando visitante?", "ch01_ep1_q_lia"),
    Question("ctrl_v", "E o tal do Ctrl+V?", "ch01_ep1_q_ctrl_v"),
)

define ch01_ep1_yara_wheel = QuestionWheel(
    Question("who", "Quem recebe isso?", "ch01_ep1_q_who", opens=("anyone",)),
    Question("anyone", "Ele manda pra qualquer um?", "ch01_ep1_q_anyone"),
    Question("mistake", "E se eu errar com jogador de verdade?", "ch01_ep1_q_mistake"),
    Question("each", "Eu não posso escrever o nome de cada um?", "ch01_ep1_q_each"),
    Question("shy", "E se eu tiver vergonha de chamar?", "ch01_ep1_q_shy"),
)

define ch01_ep1_both_wheel = QuestionWheel(
    Question("good_news", "Isso é bom, né?", "ch01_ep1_q_good_news"),
    Question("expected", "Quanto você esperava?", "ch01_ep1_q_expected", opens=("who_are",)),
    Question("who_are", "Dá pra saber quem são?", "ch01_ep1_q_who_are"),
    Question("counts", "Como ele conta sozinho?", "ch01_ep1_q_counts"),
    Question("slept", "Yara, você dormiu?", "ch01_ep1_q_slept"),
)

define ch01_ep1_lobby_wheel = QuestionWheel(
    Question("tape", "Quem pôs a fita?", "ch01_ep1_q_tape"),
    Question("allowed", "Um dia eu vou poder usar?", "ch01_ep1_q_allowed"),
    Question("forget", "E se amanhã eu esquecer tudo?", "ch01_ep1_q_forget"),
    Question("early", "Por que você chegou cedo por mim?", "ch01_ep1_q_early", opens=("tomorrow",)),
    Question("tomorrow", "Amanhã eu chego cedo por você.", "ch01_ep1_q_tomorrow"),
)

define ch01_ep1_corridor_wheel = QuestionWheel(
    Question("went_well", "Fui bem?", "ch01_ep1_q_went_well"),
    Question("same_thing", "Variável e f-string são a mesma coisa?", "ch01_ep1_q_same_thing"),
    Question("other_half", "A outra metade da queda. O que é?", "ch01_ep1_q_other_half"),
    Question("complaint", "Você leu mesmo a minha reclamação do beta?", "ch01_ep1_q_complaint"),
    Question("smile", "Você sorriu. Na hora do 'três certas'.", "ch01_ep1_q_smile"),
)

define ch01_ep1_places = (
    FreeTimePlace(_("Lobby"), "lia", "ch01_ep1_lobby"),
    FreeTimePlace(_("Corredor"), "yara", "ch01_ep1_corridor"),
)

## O que ele digitou no primeiro `print`; a Yara lembra do dragão na cena 3.
define CH01_PRINT_HELLO = "hello"
define CH01_PRINT_DRAGON = "dragon"
define CH01_PRINT_HELP = "help"

## Batidas do log de tempo do playtest
define CH01_EP1_BEAT_LOBBY = "1.1 Lobby, visitante e desafio A"
define CH01_EP1_BEAT_NINE = "1.1 Nove em ponto e desafio B"
define CH01_EP1_BEAT_QUEUE = "1.1 A fila, tempo livre e gancho"

label ch01_ep1:
    call dj_run_city_morning("ch01_ep1", "ch01_cafe_monday") from after_ch01_ep1_morning
    call dj_run_episode_opening("ch01_ep1") from after_ch01_ep1
    $ dj_playtest.start_chapter(CH01_EP1_BEAT_LOBBY)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — Três metros
    scene bg pixelneko_lobby with dissolve
    "Oito e quarenta e quatro. O prédio ainda está bocejando. Metade das luzes acesa, a outra metade pensando no assunto."
    "No chão do lobby tem um semicírculo de fita isolante em volta da cafeteira. Uma etiqueta diz: `3 m`."
    "Alguém mediu três metros exatos.{w=0.4} Alguém usou uma régua pensando em mim."
    if ch00_first_impression == CH00_IMPRESSION_COFFEE:
        mc "Eu ofereci café uma vez. Uma."
    else:
        mc "Eu nem encostei nela. A gente só trocou olhares."
    "Encosto a ponta do tênis na fita. Do lado de dentro, a Lia enche um copo devagar, como quem dá mamadeira pra uma onça."
    show lia grin at center with dissolve
    lia "Shhh. Ela acordou agora. Se você falar alto, sai descafeinado."
    mc "Isso é possível?"
    show lia neutral
    lia "Aconteceu com o Bento. Ele nunca mais foi o mesmo."
    if ch00_farewell == CH00_FAREWELL_LIA:
        show lia excited
        lia "E você VEIO! Eu tinha apostado comigo mesma! Ganhei! Perdi também, mas foco no ganhei!"
    elif ch00_farewell == CH00_FAREWELL_YARA:
        show lia grin
        lia "Dormiu bem? Soube que a chefe falou mais de duas frases com você ontem. Seguidas!"
        mc "Como você soube?"
        lia "O ar-condicionado me contou."
    else:
        show lia excited
        lia "Sobrevivente! Dormiu? Eu não! Vamos nessa!"
    "Ela estica o braço por cima da fita. O café atravessa a fronteira. Eu, não."
    mc "Obrigado. Cadê a aula?"
    "Ela aponta com o queixo. A aula é um banquinho de plástico, com um notebook em cima e um calço de guardanapo."
    mc "Não era melhor na copa?"
    show lia neutral
    lia "Copa tem testemunha."

    menu:
        "Me ensina a parecer que eu sei.":
            show lia grin
            lia "Fácil! Franze a testa e fala 'estranho, ontem funcionava'."
            mc "Só isso?"
            lia "Eu tô nessa há anos!"
        "Me ensina de verdade. Do zero.":
            "Ela para com o copo no ar."
            show lia neutral
            lia "...Do zero eu sei. Do zero é onde eu moro."
            show lia grin
            lia "Senta! Tem um banquinho só, então senta no espírito!"
        "Tô com medo de quebrar alguma coisa.":
            show lia neutral
            lia "Você não quebra. Você só descobre onde já tava rachado."
            mc "E se for caro?"
            show lia grin
            lia "Aí a gente chama de teste!"

    ## CENA 2 — Visitante
    "Abro o notebook. Ele acende, pensa e me cumprimenta."
    on_screen "Good morning, VISITOR"
    "Rio um segundo atrasado."
    mc "Ele me chamou de visitante."
    show lia neutral
    lia "Ele chama todo mundo assim. Chamou a moça do RH. Ela trabalha aqui desde a fundação."
    "O crachá no meu peito também diz provisório. Pelo menos os dois combinaram a versão."
    mc "Então ele não errou."
    show lia panic
    lia "Errou SIM! Você tem nome! Seu nome só não tá guardado em lugar nenhum ainda!"
    show lia neutral at left
    call dj_ask_questions("ch01_ep1_lia_wheel", "Vamos digitar", () if ch00_lia_reply == CH00_LIA_REPLY_CURIOUS else ("ctrl_v",)) from after_ch01_ep1_lia_wheel
    show lia excited at center
    lia "Agora a melhor parte! Faz ele falar! Escreve `print`, abre parêntese, aspas, e o que você quiser!"
    "O cursor pisca. Está esperando. É muita pressão pra um risquinho."

    menu:
        "Hello, PixelNeko":
            $ ch01_first_print = CH01_PRINT_HELLO
            on_screen "Hello, PixelNeko"
            show lia grin
            lia "Clássico! O prédio não respondeu, mas ele é tímido!"
            mc "Ele obedeceu. Uma máquina me obedeceu."
        "Starlight Dragon is Light":
            $ ch01_first_print = CH01_PRINT_DRAGON
            on_screen "Starlight Dragon is Light"
            show lia excited
            lia "Isso! Agora é oficial! Tá na tela, é lei!"
            mc "O fórum discute isso há meses. Eu resolvi em uma linha."
        "help":
            $ ch01_first_print = CH01_PRINT_HELP
            on_screen "help"
            show lia neutral
            lia "Sincero. Eu começo o dia assim também."
            mc "E alguém responde?"
            show lia grin
            lia "Hoje respondeu!"

    show lia explaining
    lia "Agora o de verdade. Bota o seu nome num pote. O pote chama `player_name`. E manda ele falar o pote, não o visitante!"
    "Oito e cinquenta e dois. Digito com dois dedos. Um deles é corajoso."

    call dj_run_manga_panel("variable_text") from after_variable_text
    call dj_run_challenge("ch01_greeting_label") from after_ch01_greeting_label

    "Rodo de novo, só pra ouvir."
    on_screen "Good morning, [player_name]"
    "A máquina não perguntou se eu sou daqui.{w=0.4} Ela só leu o que eu escrevi."
    "Tiro uma foto da tela. Percebo que quem tira foto é turista. Guardo o celular.{w=0.5} Pego de novo."
    show lia neutral
    lia "A minha primeira saiu com o meu nome errado. Eu guardei mesmo assim."

    menu:
        "Errado como?":
            show lia grin
            lia "'Lai'! Fui Lai por dois dias!"
            show lia neutral
            lia "A Lai era mais organizada."
        "Tira uma comigo?":
            show lia excited
            lia "Vem! Encolhe! Não encosta na fita!"
            "Na foto saem meia Lia, meia testa minha e, bem no meio, o bico da cafeteira. Ela saiu melhor que a gente."
            show lia neutral
            lia "Manda pra mim? ...É pra conferir a resolução."
        "Vou mandar pra minha mãe.":
            mc "Ela já respondeu: 'lindo filho. que é isso'."
            show lia excited
            lia "Fala que é Python!"
            mc "Agora ela perguntou se morde."

    ## CENA 3 — Nove em ponto
    $ dj_playtest.start_beat(CH01_EP1_BEAT_NINE)
    "O relógio da recepção vira para nove horas. A porta abre no mesmo instante. Não sei qual dos dois obedeceu ao outro."
    show lia panic at right
    lia "A gente nunca se viu. O café veio sozinho."
    show yara neutral at left with dissolve
    yara "Bom dia. O café veio sozinho?"
    "A Lia olha para o café como se ele tivesse confessado."
    show yara smug
    yara "Muito perto da borda. Nota quatro."
    mc "O código?"
    yara "O copo."
    "Ela afasta o copo dois dedos com a ponta da caneta. Depois aponta para cima. No canto do teto, uma câmera pisca uma luzinha vermelha."
    mc "Você viu tudo pela câmera?"

    menu:
        "Desde quando?":
            yara "Desde o elevador. Você ensaiou o bom-dia."
            mc "...Qual versão ficou melhor?"
            yara "A terceira. Você usou a primeira."
        "Viu a parte em que deu certo?":
            yara "Quatro segundos. Eu contei."
            "Ela contou.{w=0.4} Vou pensar nisso até o almoço."
        "Então você viu a Lia ajudando.":
            show yara neutral
            yara "Vi. Ela explicou variável com iogurte."
            show lia panic
            lia "É didático!"
            yara "Eu não disse que estava errado."
            "A Lia abre a boca. Não sai nada. Ela põe café dentro."

    if ch01_first_print == CH01_PRINT_DRAGON:
        show yara smug
        yara "Aliás. A frase do dragão ficou registrada em log. Infelizmente."

    show yara neutral
    yara "Até sexta é teste. Sexta sai contrato."
    mc "Ou?"
    yara "Ou não sai."

    menu:
        "Cinco dias te vendo às nove? Fechado.":
            "A Yara procura alguma coisa na prancheta. A prancheta está vazia."
            yara "...Nove em ponto. Não é um passeio."
            show lia grin
            lia "Oito e quarenta e cinco comigo, hein! Eu cheguei primeiro!"
        "E se até sexta eu ainda não souber nada?":
            yara "São nove e três de segunda. Você já digitou."
            show lia excited
            lia "Com dois dedos! Os dois foram ótimos!"
        "O copo tirou quatro. Quanto eu preciso?":
            show yara smug
            yara "Cinco."
            show lia excited
            lia "Dá! É só ficar longe da borda!"

    yara "Uma regra. Travou dez minutos, chama. Travou uma hora, foi teimosia."
    show yara explaining
    yara "Você ensinou a máquina a dizer um nome. O seu. Agora faz isso pra quem não é você."
    "Ela vira a tela. É a mensagem que todo jogador novo recebe. Está lá, igual para todos: `Welcome, player!`"
    mc "Eu recebi essa. No beta. Achei fria."
    yara "Abriu chamado?"
    mc "Abri reclamação."
    show yara smug
    yara "Eu li. Tinha rima."
    show yara neutral
    show lia neutral
    call dj_ask_questions("ch01_ep1_yara_wheel", "Pode deixar comigo") from after_ch01_ep1_yara_wheel
    "Ela tira a cadeira do caminho da Lia e a gira pra mim. Tem rodinhas. É a primeira coisa aqui dentro que vem na minha direção."
    yara "Uma frase só. Um lugar vago pro nome. Nove e seis, digita."

    call dj_run_manga_panel("f_string") from after_f_string
    call dj_run_challenge("ch01_welcome_message") from after_ch01_welcome_message

    on_screen "Welcome, Test_01!"
    on_screen "Welcome, Test_02!"
    on_screen "Welcome, Capivara!"
    mc "Quem é Capivara?"
    show lia grin
    lia "Uma conta de teste muito querida."
    show yara smug
    yara "Três certas. Manda pra todos."
    mc "Todos... todos?"
    show lia excited
    lia "Todos os novos! Pode mandar! O serviço de boas-vindas é um amor, nunca disse não pra ninguém!"

    menu:
        "Apertar de uma vez.":
            "Aperto antes que o medo termine de subir a escada."
            yara "Rápido. Conferiu?"
            mc "Com você olhando, eu conferi até o batimento."
        "Confere comigo?":
            "A Yara chega perto da tela. Lê a linha inteira. É uma linha. Ela lê duas vezes."
            show yara neutral
            yara "...Manda."
        "Aperta comigo, Lia.":
            show lia excited
            lia "No três! Um—{w=0.2}{nw}"
            "Ela aperta no um."
            show lia grin
            lia "Eu fico ansiosa!"

    ## CENA 4 — A fila
    $ dj_playtest.start_beat(CH01_EP1_BEAT_QUEUE)
    "No canto da tela, um contador começa a subir. Dez. Cinquenta. Duzentos."
    mc "Isso tudo é gente recebendo o próprio nome?"
    show lia excited
    lia "Pelo seu código! Sente o PODER!"
    "Quatrocentos. Setecentos. A Lia para de comemorar pra respirar. O contador, não."
    mc "Quantos jogadores novos entraram desde ontem?"
    "A Yara demora. Ela nunca demora."
    show yara neutral
    yara "...Mais do que eu esperava."
    show lia neutral
    call dj_ask_questions("ch01_ep1_both_wheel", "Ficar olhando o número") from after_ch01_ep1_both_wheel
    "Olhamos os três. Ninguém me manda sair. O contador passa de mil."
    "O NekoSlack apita. Minha conta de visitante sumiu. No lugar dela tem um nome. O meu."

    ## Quem fala em voz alta fica à esquerda, com a janela do chat à direita.
    hide yara
    show lia neutral at left
    $ dj_open_chat("general")
    chat_bento "Temos gente nova! 🎉 Bem-vindo, VISITOR! 🚀"

    menu:
        "Oi! É [player_name]. Consertei hoje cedo.":
            chat_bento "Adorei! Que nome diferente era aquele! 😄"
            show lia grin
            lia "Ele quis dizer 'bem-vindo'. Eu acho."
        "Obrigado! Feliz de estar aqui!":
            chat_bento "A gente também, VISITOR! 💛"
            show lia neutral
            lia "Ele digita com o polegar e com o coração. Com o olho, nunca."
        "Obrigado! Ass.: ex-VISITOR":
            "A Lia reage com um gatinho. A Yara reage com um ponto."
            mc "Dá pra reagir com um ponto?"
            show lia neutral
            lia "Só ela consegue."

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Dez minutos até a próxima tarefa"), "ch01_ep1_places") from after_ch01_ep1_free_time

    ## GANCHO
    scene bg pixelneko_lobby with dissolve
    show lia neutral at center
    "Chega a primeira resposta de um jogador. Meu primeiro leitor. Eu me ajeito na cadeira."
    on_screen "por que vocês estão GRITANDO meu nome?"
    "Olho a mensagem que saiu pra essa pessoa."
    on_screen "Welcome,\ \ \ \ LuNaStArR\ \ \ !"
    mc "Lia."
    show lia panic
    lia "Vi."
    mc "A Yara viu?"
    "Atrás de nós, alguém afasta um copo da borda da mesa."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep1_bond
    jump expression dj_next_episode_label("ch01_ep2")

label ch01_ep1_lobby:
    scene bg pixelneko_lobby with dissolve
    show lia neutral at left with dissolve
    lia "Vem. Vou te ensinar a negociar com ela. De longe."
    show lia explaining
    lia "Regra um: elogia. Regra dois: nunca fala a palavra 'cápsula' perto dela."
    show lia neutral
    call dj_ask_questions("ch01_ep1_lobby_wheel", "Voltar") from after_ch01_ep1_lobby_wheel
    return

label ch01_ep1_corridor:
    scene bg pixelneko_corridor with dissolve
    "Ela anda rápido. Conversar com a Yara é um esporte."
    show yara neutral at left with dissolve
    yara "Tem uma pergunta. Dá pra ouvir daqui."
    call dj_ask_questions("ch01_ep1_corridor_wheel", "Voltar") from after_ch01_ep1_corridor_wheel
    return

label ch01_ep1_q_python:
    show lia explaining
    lia "É dar ordem pro computador por escrito! Ele lê de cima pra baixo e faz igualzinho ao que você escreveu!"
    mc "E não ao que eu quis dizer?"
    show lia panic
    lia "Nunca! É a maior dor da minha vida!"
    return

label ch01_ep1_q_answers:
    show lia explaining
    lia "Com `print`! É a boca do programa! O que você puser ali, ele fala na tela!"
    show lia neutral
    lia "Na tela. Eu esperei vinte minutos do lado da impressora. Pra você não precisar."
    return

label ch01_ep1_q_store:
    show lia explaining
    lia "Variável é etiqueta em pote! Você escreve o nome no pote e ninguém come o seu iogurte!"
    mc "Funciona?"
    show lia grin
    lia "Comem. Mas aí é crime!"
    return

label ch01_ep1_q_swap:
    show lia excited
    lia "Pode! A etiqueta fica, o recheio muda! Hoje iogurte, amanhã pudim!"
    show lia neutral
    lia "...Bate uma culpa. Mas pode."
    return

label ch01_ep1_q_quotes:
    show lia explaining
    lia "Com aspas é texto. Sem aspas, o Python acha que é a etiqueta de um pote e sai procurando!"
    show lia grin
    lia "Se não achar, ele grita. Mas isso é a aula das duas da tarde!"
    return

label ch01_ep1_q_yara:
    show lia neutral
    lia "Sabe chefão que não tem segunda fase? A primeira já é a segunda."
    "Ela olha pra porta. Depois pro teto. Depois pro copo."
    show lia grin
    lia "Mas ela lê tudo o que eu escrevo. Ninguém lia antes."
    return

label ch01_ep1_q_good:
    show lia neutral
    lia "É ótimo!"
    "Demorou um segundo a mais do que uma resposta da Lia costuma demorar."
    return

label ch01_ep1_q_lia:
    show lia excited
    lia "Jogo Starlight! Eu saio do jogo às seis e entro no jogo às seis e dez!"
    mc "Então a gente já pode ter caído na mesma raid."
    show lia grin
    lia "Se alguém te curou sem querer, mirando no chefe, fui eu!"
    return

label ch01_ep1_q_ctrl_v:
    show lia panic
    lia "Olha a hora! Oito e cinquenta! Como o tempo voa quando a gente muda de assunto!"
    mc "Você olhou pro pulso. Você não usa relógio."
    lia "É mental!"
    return

label ch01_ep1_q_who:
    show yara explaining
    yara "Toda conta nova. O serviço de boas-vindas manda a mensagem e um bônus de gemas."
    mc "O meu bônus durou dois minutos."
    yara "Todo mundo gasta."
    return

label ch01_ep1_q_anyone:
    show yara neutral
    yara "Pra qualquer conta nova. É pra isso que ele existe."
    "Ela responde olhando para outra janela, uma cheia de números. Fecha antes de eu ler."
    return

label ch01_ep1_q_mistake:
    yara "Não vai. Primeiro sai pra três contas de teste. Se as três vierem certas, eu libero."
    mc "E se vierem erradas?"
    show yara smug
    yara "Três contas de teste vão ficar muito magoadas."
    return

label ch01_ep1_q_each:
    yara "Pode. Começa agora, termina quando o jogo fechar."
    show lia explaining
    lia "Você escreve a frase uma vez só e deixa um buraco no lugar do nome! Aí cada um cai no seu buraco!"
    show yara neutral
    yara "...A frase tem um `f` na frente. Usa chaves no buraco. Ninguém cai."
    return

label ch01_ep1_q_shy:
    yara "Chama com vergonha."
    mc "Você chamava, no começo?"
    show yara neutral
    yara "Digita, [player_name]."
    return

label ch01_ep1_q_good_news:
    yara "Devia ser."
    "A Lia abre um pacote de bolacha bem devagar, pra não fazer barulho em cima do 'devia'."
    return

label ch01_ep1_q_expected:
    yara "Numa segunda? Um terço disso."
    show lia grin
    lia "O fim de semana foi animado, ué!"
    return

label ch01_ep1_q_who_are:
    yara "Eu sei quantos. Quem, ainda não."
    "Ela anota o número num papel. Tem quatro monitores na sala dela, e ela anota num papel."
    return

label ch01_ep1_q_counts:
    show lia explaining
    lia "Saiu uma mensagem, soma um! É o placar do auto-battle de ontem!"
    yara "Sem zerar a cada round. Alguém aprendeu."
    return

label ch01_ep1_q_slept:
    yara "Ficou fora do escopo."
    "A Lia empurra o próprio copo pra perto dela. A Yara bebe sem ver de quem é."
    return

label ch01_ep1_q_tape:
    show lia grin
    lia "Eu colei. A Yara mediu. Ela refez duas vezes."
    mc "Três metros até qual parte de mim?"
    lia "Ela usou o nariz!"
    return

label ch01_ep1_q_allowed:
    show lia neutral
    lia "Tem um caminho. É longo. Passa por uma xícara."
    return

label ch01_ep1_q_forget:
    show lia grin
    lia "Vai esquecer! Eu esqueço as aspas toda semana!"
    mc "E faz o quê?"
    show lia neutral
    lia "Erro, leio o grito e ponho as aspas. Ninguém decora. A gente só volta mais rápido."
    return

label ch01_ep1_q_early:
    "Ela mexe num adesivo solto do notebook."
    show lia neutral
    lia "No meu primeiro dia, eu fiquei uma hora parada nessa porta. Ninguém vinha."
    show lia grin
    lia "Aí eu fiz amizade com a cafeteira!"
    return

label ch01_ep1_q_tomorrow:
    "Ela ri dentro do copo. É a primeira risada dela hoje que não faz barulho."
    show lia neutral
    lia "...Bebe, que esfria."
    return

label ch01_ep1_q_went_well:
    yara "Funcionou."
    mc "Isso é um sim?"
    show yara smug
    yara "É um fato. Sim é outra coisa."
    return

label ch01_ep1_q_same_thing:
    show yara explaining
    yara "Não. Uma guarda o nome. A outra põe o nome na frase."
    mc "Só isso?"
    yara "Posso enrolar, se você preferir."
    return

label ch01_ep1_q_other_half:
    "O passo dela falha. Meio degrau, num corredor sem escada."
    show yara neutral
    yara "Não sei."
    yara "Quando eu souber, vira relatório. Até lá você não ouviu."
    return

label ch01_ep1_q_complaint:
    yara "Essa e as três do chapéu. A segunda tem argumento."
    "Ela anda mais rápido. Eu quase corro."
    return

label ch01_ep1_q_smile:
    show yara blush
    yara "Era o brilho da tela."
    mc "Tela sorri?"
    yara "Aquela, sim. Próxima pergunta."
    return
