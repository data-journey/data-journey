## Capítulo 2, episódio 2.4 — Todo mundo mora na ilha
## Texto: openspec/specs/story-script/dialogue/ch02-ep4.md. Spec: openspec/changes/add-ch02-ep4/proposal.md

define ch02_ep4_lia_wheel = QuestionWheel(
    Question("how_to_count", "Como conto sem saber os países antes?", "ch02_ep4_q_how_to_count", opens=("where_piles",)),
    Question("where_piles", "E onde ficam os montinhos?", "ch02_ep4_q_where_piles"),
    Question("where_from", "De onde você é?", "ch02_ep4_q_where_from"),
    Question("does_it_fit", "Cabe tanta gente lá?", "ch02_ep4_q_does_it_fit"),
    Question("come_along", "Você iria comigo?", "ch02_ep4_q_come_along"),
)

define ch02_ep4_yara_wheel = QuestionWheel(
    Question("why_id", "Por que cruzar por id e não por nome?", "ch02_ep4_q_why_id"),
    Question("on_paper", "Você anota tudo em papel?", "ch02_ep4_q_on_paper"),
    Question("who_lied", "Alguém mentiu o país?", "ch02_ep4_q_who_lied", opens=("why_tuvalu",)),
    Question("why_tuvalu", "E por que logo Tuvalu?", "ch02_ep4_q_why_tuvalu"),
    Question("five_minutes", "Posso ficar triste cinco minutos?", "ch02_ep4_q_five_minutes"),
)

define ch02_ep4_places = (
    FreeTimePlace(_("Mesa da Yara"), "yara", "ch02_ep4_yara_desk"),
    FreeTimePlace(_("Corredor"), "lia", "ch02_ep4_corridor"),
)

## Batidas do log de tempo do playtest
define CH02_EP4_BEAT_MAP = "2.4 O mapa e desafio A"
define CH02_EP4_BEAT_ISLAND = "2.4 A ilha"
define CH02_EP4_BEAT_MATCH = "2.4 Zero e desafio B"
define CH02_EP4_BEAT_HOOK = "2.4 Tempo livre e gancho"

label ch02_ep4:
    call dj_run_episode_opening("ch02_ep4") from after_ch02_ep4
    $ dj_playtest.start_chapter(CH02_EP4_BEAT_MAP)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — O mapa
    scene bg pixelneko_corridor with dissolve
    "Terça, três da tarde. Tem um mapa-múndi de papel no chão do corredor, embaixo do pôster do jogo."
    "É meu. Quer dizer, é da sala de reunião. Eu peguei emprestado da parede."
    "A Íris mandou dois arquivos. O que eu pedi, com o pessoal do ranking. E outro, 'para conferência', com o país de todas as contas do jogo."
    mc "{i}(Ela disse pra contar antes. Ela disse fora de numeração. Eu vou contar.){/i}"
    show lia excited at left with dissolve
    lia "Trouxe os jogadores!"
    "É um pacote de café em grão. Meio quilo. Ela já está rasgando com os dentes."
    mc "A cafeteira sabe disso?"
    show lia grin
    lia "Ela doou! Cada grão vale cem contas! Você canta o país, eu ponho!"
    "Ajoelho de um lado do mundo. Ela deita de bruços do outro, com o queixo na Antártida."
    mc "Brasil."
    "Ploc."
    mc "Japão. Brasil. Brasil. México."
    "Ploc. Ploc. Ploc. Ploc."
    "Na segunda página eu já não sei quantos foram. Ela também não. O Brasil virou um morro."
    show lia neutral
    lia "Quanto deu?"
    mc "Marrom."
    "São cinquenta mil fichas. Nesse ritmo a gente termina no aniversário do ano que vem."
    show lia explaining
    lia "Então deixa o computador brincar! É igualzinho! Um montinho por país, um grão por vez!"

    call dj_run_manga_panel("count_group") from after_count_group
    call dj_run_challenge("ch02_count_countries") from after_ch02_count_countries

    ## CENA 2 — A ilha
    $ dj_playtest.start_beat(CH02_EP4_BEAT_ISLAND)
    scene bg pixelneko_corridor
    show lia excited at left
    with dissolve
    "Rodo com o arquivo inteiro. O notebook fica no chão, em cima do Atlântico."
    on_screen "Brazil: 18200"
    lia "Cento e oitenta e dois grãos! Sai da frente!"
    on_screen "Japan: 9700"
    on_screen "Mexico: 5300"
    mc "Tudo normal. Os grandes são grandes. O próximo deve ser..."
    on_screen "Tuvalu: 4100"
    "Leio de novo. Aproximo o rosto da tela, como se o problema fosse a distância."
    mc "Onde fica Tuvalu?"
    show lia neutral
    "A Lia percorre o Pacífico com o nariz quase no papel. Para. Aponta um pontinho menor que a unha dela."
    lia "Aqui. Acho. Ou é migalha."
    "Não é migalha. Tem nome. Pesquiso: é um país inteiro, com praia, bandeira e uns dez mil habitantes."
    mc "Dez mil moradores. E 4.100 jogam o nosso jogo."
    show lia panic
    lia "São quarenta e um grãos! Num lugar que não cabe UM!"
    "Ela tenta. O primeiro grão cobre o país. O segundo cobre o mar em volta. No sexto ela desiste do chão e começa a empilhar."
    "Uma torre de café no meio do Pacífico. Treme quando alguém respira. Ninguém respira."
    mc "Lia. É a maior guilda da história."
    mc "Quase metade do país! Imagina o porteiro jogando. O prefeito. O prefeito tem uma SSR!"
    show lia excited
    lia "O avião pousa e todo mundo desce fazendo a dancinha da Luna!"
    mc "Eu preciso conhecer esse lugar."

    call dj_ask_questions("ch02_ep4_lia_wheel", "Segurar a pilha") from after_ch02_ep4_lia_wheel

    "Seguro a torre com as duas mãos em concha. Por isso, quem pega o celular é a Lia."
    show lia grin at left
    lia "Contei pro Bento!"
    mc "Lia, a gente acabou de descobrir!"
    lia "Por isso! Tava fresquinho!"
    $ dj_open_chat("general")
    chat_bento "TUVALU!! Quarto lugar do MUNDO! 🌴🏆"
    chat_bento "Já vejo: 1º Torneio Starlight do Pacífico Sul! A PixelNeko patrocina! Alguém cota passagem?"
    chat_bento "Alguém sabe dizer 'gacha' em tuvaluano? 🌴"
    "O canal inteiro manda palmeirinha. Aí entra um nome que nunca tinha aparecido ali."
    chat_iris "Primeiro. Aguarde."
    "As palmeirinhas param. Dá pra ouvir o ar-condicionado do andar de cima."
    hide lia
    show yara neutral at left
    with dissolve
    "Percebo que tem um par de sapatos parado na Austrália. Olho pra cima. É a Yara."
    yara "Alguém tem que responder."
    "Ela diz isso olhando pra mim. Só pra mim."

    menu:
        "Primeiro. Aguardando.":
            hide yara
            show lia panic at left
            with dissolve
            lia "Você numerou! Isso pra ela é quase um noivado!"
            chat_iris "Segundo. Boa postura."
        "Aguardo quanto?":
            chat_iris "O tempo de uma resposta correta."
            chat_bento "Perfeito! Uns cinco minutinhos, então? ⏳"
            "A bolinha da Íris apaga."
        "Não precisa! Era brincadeira.":
            chat_iris "Segundo. A pergunta não parecia. Terceiro. Não encontrei registro. Quarto. Continuo procurando."
            mc "Até quando ela procura?"
            yara "Você já viu ela escrever 'deixa pra lá'?"

    $ dj_close_chat()
    scene bg pixelneko_corridor
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "A Yara dá a volta no mapa sem pisar em nenhum país. Para na frente da torre."
    mc "Quatro mil pessoas numa ilha, Yara. É a maior guilda da história!"
    yara "Quantas jogaram?"
    mc "Todas! São quatro mil e cem..."
    yara "Contas. Quantas jogaram?"
    "A torre treme. Fui eu. Eu respirei."
    "Abro o ranking da Dora. Procuro a bandeira da ilha. Desço até o fim. Volto pro começo, mais devagar."
    mc "Deve ser o filtro."
    show lia panic
    lia "Eu tô sem Brasil, gente! Gastei o café todo na ilha!"
    show yara explaining
    yara "O ranking tem ids. A lista da ilha também. Pergunta pra uma lista quem está na outra."
    mc "E se não tiver ninguém?"
    show yara neutral
    yara "Aí você pergunta direito. E acredita."

    $ dj_playtest.start_beat(CH02_EP4_BEAT_MATCH)
    call dj_run_manga_panel("match_by_id") from after_match_by_id
    call dj_run_challenge("ch02_match_ids") from after_ch02_match_ids

    ## CENA 3 — Zero
    scene bg pixelneko_corridor with dissolve
    "Troco as quatro fichas do teste pela ilha inteira. Aperto."
    $ dj_silence_bgm()
    on_screen "0 of 4100: [[]"
    "Um colchete abre. Um colchete fecha. Não tem ninguém entre os dois."
    mc "Roda de novo."
    on_screen "0 of 4100: [[]"
    show lia neutral at right with dissolve
    lia "...Às vezes eles jogam mais tarde."
    mc "É! Fuso horário! Ou o wi-fi da ilha. Ou foi feriado. A semana toda."
    show yara neutral at left with dissolve
    "A Yara não fala nada. Ela só espera eu ouvir o que eu mesmo estou dizendo."
    mc "É que era bonito."

    menu:
        "Talvez eles só gostem da música.":
            "A Lia estica o braço. Tira um grão do alto da torre, com dois dedos, e guarda no bolso da camisa."
            lia "Esse aqui gosta."
        "Tá. Ninguém gosta de um jogo sem apertar nada.":
            yara "Não."
            "Ela diz isso baixo. É o 'não' mais gentil que eu já ouvi dela."
        "E se eles jogam escondido?":
            yara "De quem?"
            "Olho pra ilha. São dez mil pessoas. Todo mundo ali é primo de alguém. Não tem onde esconder."

    "A Yara se agacha. Pega o primeiro grão, abre o pacote e devolve. Depois o segundo."
    "Um por um. Sem piada."
    "Ninguém em Tuvalu fez nada. Alguém escreveu o nome da ilha numa ficha. Quatro mil e cem vezes."
    "Agacho do lado dela. Cada grão que volta pro pacote faz um barulhinho. São muitos."
    hide lia with dissolve
    call dj_ask_questions("ch02_ep4_yara_wheel", "Recolher em silêncio") from after_ch02_ep4_yara_wheel

    show yara neutral at left
    "O último grão cai no pacote. A ilha aparece de novo. É um pontinho azul, com nome."
    mc "Ela existe, pelo menos."
    yara "A ilha existe. As pessoas também. Essas 4.100 é que eu não sei."
    $ dj_play_bgm(DJ_BGM_OFFICE)
    show lia panic at right with dissolve
    "A Lia volta correndo da copa, com o celular esticado na frente do corpo, feito bomba."
    lia "O Bento fez um cartaz! Já tem coqueiro no cartaz! Alguém conta pra ele!"
    hide yara
    hide lia
    show lia neutral at left
    with dissolve
    $ dj_open_chat("general")
    chat_bento "Cartaz pronto! 🌴 Só falta a data! E o idioma! E os participantes!"

    menu:
        "Segura o torneio.":
            chat_bento "Seguro com as duas mãos! Por quê? 😅"
            $ dj_post_message(MEMBER_PLAYER, __("Nenhuma das 4.100 contas jogou."))
            chat_bento "...Nenhuma é um número muito específico."
        "Dá pra ser um torneio com zero participantes?":
            chat_bento "Dá! Fica baratíssimo!"
            chat_bento "Espera."
            chat_bento "Ah."
        "Deixar a Yara escrever." (is_action=True):
            chat_yara "Não."
            chat_bento "Entendido! Obrigado pela clareza! 💛"
            "Duas semanas de trabalho, e eu ainda escrevo parágrafos."

    "O cartaz some do canal. O coqueiro fica mais um minuto, sozinho. Depois some também."
    $ dj_close_chat()

    scene bg pixelneko_corridor
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "Sobra o mapa, com umas manchas de café onde era o Brasil."

    menu:
        "Dobrar e guardar.":
            "Mapa nunca volta pra dobra de antes. Na quarta tentativa, ele vira um leque."
            show lia grin
            lia "Ficou lindo! Agora a África encosta em todo mundo!"
        "Pregar no vidro do corredor.":
            yara "Por quê?"
            mc "Pra ilha não achar que a culpa foi dela."
            "Ela tira um rolo de fita do bolso e alinha o canto de cima. Não comenta."
        "Dar para a Lia.":
            show lia excited
            lia "Sério?! Vou embrulhar meu sanduíche no Pacífico!"
            mc "Lia."
            show lia neutral
            lia "...Mentira. Vai ficar na minha mesa. Com a ilha virada pra mim."

    scene bg pixelneko_data_room
    show yara neutral at left
    with dissolve
    "Na sala de dados, a Yara vai direto pro canto do quadro. O 611 de segunda continua lá."
    "Ela escreve embaixo, na mesma letra pequena: `4.100`."
    mc "Você vai somar?"
    yara "Ainda não sei se é a mesma conta."
    "A Dora ganha as bandeiras dela. Do ranking, com quem jogou. Ela responde com onze corações e uma bandeira ao contrário."
    "Fiquei com saudade de um lugar que eu conheci às três da tarde."

    ## TEMPO LIVRE
    $ dj_playtest.start_beat(CH02_EP4_BEAT_HOOK)
    call dj_spend_free_time(_("Terça, fim de tarde"), "ch02_ep4_places") from after_ch02_ep4_free_time

    ## Antes do gancho: o convite é para hoje à noite, e o gancho é às 3h07
    call dj_play_bond_event from after_ch02_ep4_bond

    ## GANCHO
    scene bg player_bedroom_night with dissolve
    $ dj_silence_bgm()
    "Três e sete da madrugada. O celular treme no criado-mudo até cair."
    "Atendo o chão. Não é ligação. É o Zeca."
    $ dj_open_chat("zeca")
    chat_zeca "o chat global enche às 3 e ninguém responde meu bom dia"

    menu:
        "Bom dia, Zeca.":
            chat_zeca "vc nao conta"
            "Ele manda um pudim. Apaga o pudim."
            chat_zeca "bom dia"
        "O que você tá fazendo acordado?":
            chat_zeca "dando bom dia. e vc"
            $ dj_post_message(MEMBER_PLAYER, __("Eu acordei com a sua mensagem."))
            chat_zeca "entao funcionou"
        "Cheio quanto?":
            chat_zeca "cheio de nao dar pra andar"
            "Vem um print. A praça está lotada, e o boneco dele acena pra um monte de costas."
            chat_zeca "acenei 10 min. to com caimbra no boneco"

    "Ponho o celular no peito. Doze horas atrás eu estava de joelhos, contando uma ilha."
    $ dj_close_chat()
    "Uma praça cheia. Nenhum bom dia."
    mc "{i}(Quem entra num jogo às três da manhã e não fala?){/i}"

    $ dj_playtest.finish_chapter()
    jump expression dj_next_episode_label("ch02_ep5")

label ch02_ep4_yara_desk:
    scene bg pixelneko_data_room with dissolve
    show yara neutral at left with dissolve
    "Na mesa da Yara tem um bloquinho de capa preta. Ela nunca deixa aberto. Hoje está aberto."
    "Só números. Um por linha, com a data do lado. `45`. `9.888`. `611`. `4.100`. O último ainda está com a tinta brilhando."
    mc "É a sua lista de números estranhos?"
    show yara explaining
    yara "No sistema, amanhã eles podem ser outros. Papel não atualiza."
    mc "E quando você descobre o que era?"
    yara "Risco."
    "Folheio pra trás. Páginas e páginas riscadas, com régua. É a estante de troféus mais discreta do mundo."
    mc "Só sobraram quatro."
    show yara neutral
    "Ela tampa a caneta e deixa em cima do bloquinho. Alinhada. Pronta."
    yara "Por enquanto."
    return

label ch02_ep4_corridor:
    scene bg pixelneko_corridor with dissolve
    show lia neutral at left with dissolve
    "A Lia varre o corredor com uma vassoura maior que ela. O pacote de café está do lado, com um bilhete: 'JOGADORES. NÃO BEBER'."
    lia "Falta um! Contei duas vezes! Tem um jogador perdido!"
    mc "É só um grão, Lia."
    show lia panic
    lia "São CEM contas!"
    "Procuramos embaixo do pôster, no vão da porta, no cabelo dela. Aí eu dou um passo, e o meu tênis faz 'croc'."
    "Levanto o pé. Ela se abaixa, olha a sola e fica muito séria."
    show lia neutral
    lia "Ele tava com você o tempo todo."
    mc "Metade dele, pelo menos."
    show lia grin
    lia "Cinquenta contas, então! Anota aí!"
    return

label ch02_ep4_q_how_to_count:
    show lia explaining
    lia "Não precisa saber! Apareceu país novo, abre um montinho. Já tem montinho? Mais um grão!"
    mc "E se eu esquecer de abrir?"
    show lia grin
    lia "O grão cai no chão e o Python grita com você!"
    return

label ch02_ep4_q_where_piles:
    show lia explaining
    lia "Num dicionário! O país é a etiqueta, o total é o que tem dentro!"
    mc "Igual à sua gaveta de cabos."
    show lia grin
    lia "Só que nessa tem o que tá escrito!"
    return

label ch02_ep4_q_where_from:
    show lia grin
    lia "Da copa! Nasci entre o filtro e o micro-ondas!"
    mc "E no mapa?"
    "Ela passeia com o dedo pelo papel, passa reto por algum lugar e põe um grão no meio do oceano."
    show lia neutral
    lia "Aqui. Tem vista."
    return

label ch02_ep4_q_does_it_fit:
    show lia neutral
    lia "Se ninguém abrir os braços, cabe."
    mc "Quatro de cada dez moradores jogam."
    show lia excited
    lia "Já pensou a fila do pão? Todo mundo discutindo banner!"
    return

label ch02_ep4_q_come_along:
    show lia excited
    lia "Pra ilha? Agora? Eu levo o café, você leva a fita!"
    mc "Que fita?"
    show lia grin
    lia "A do chão! A cafeteira vai com a gente, ué!"
    "Uma viagem romântica. Nós três."
    return

label ch02_ep4_q_why_id:
    show yara explaining
    yara "Nome muda, repete e vem com três corações. Id é um por pessoa."
    mc "E se o id não estiver do outro lado?"
    show yara neutral
    yara "Então você achou alguma coisa."
    return

label ch02_ep4_q_on_paper:
    show yara neutral
    yara "Só o que eu não quero que mude enquanto eu durmo."
    mc "E você dorme?"
    show yara smug
    yara "O papel, sim."
    return

label ch02_ep4_q_who_lied:
    show yara neutral
    yara "Alguém escreveu o país."
    mc "Qual é a diferença?"
    yara "Mentir, eu preciso provar. Escrever está na ficha."
    return

label ch02_ep4_q_why_tuvalu:
    show yara neutral
    yara "Não sei. A ilha também não deve saber."
    "Ela limpa o arquipélago com a manga, até sobrar só papel."
    return

label ch02_ep4_q_five_minutes:
    show yara neutral
    yara "Três."
    "Ela para de recolher. Olha o relógio. Fica ali, agachada, os três."
    yara "...Pronto. Me passa a Oceania."
    return
