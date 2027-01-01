## Capítulo 2, episódio 2.6 — Recibo
## Texto: openspec/specs/story-script/dialogue/ch02-ep6.md. Spec: openspec/changes/add-ch02-ep6/proposal.md

define ch02_ep6_yara_wheel = QuestionWheel(
    Question("csv_or_json", "CSV ou JSON: qual é o certo?", "ch02_ep6_q_csv_or_json", opens=("why_text",)),
    Question("why_text", "E por que os dois chegam como texto?", "ch02_ep6_q_why_text"),
    Question("fought_iris", "Você já brigou com a Íris?", "ch02_ep6_q_fought_iris"),
    Question("both_right", "As duas podem estar certas?", "ch02_ep6_q_both_right"),
    Question("with_open", "O que faz esse `with open` no começo?", "ch02_ep6_q_with_open"),
    Question("sorry_now", "Peço desculpa agora ou espero?", "ch02_ep6_q_sorry_now"),
)

define ch02_ep6_iris_wheel = QuestionWheel(
    Question("why_comma", "Por que a vírgula quebrou tudo?", "ch02_ep6_q_why_comma", opens=("travels_whole",)),
    Question("travels_whole", "E como ele viaja inteiro?", "ch02_ep6_q_travels_whole"),
    Question("why_senhor", "Por que 'o senhor'?", "ch02_ep6_q_why_senhor"),
    Question("leaves_trace", "Quem não voltou deixa rastro?", "ch02_ep6_q_leaves_trace"),
    Question("upset", "Você ficou chateada?", "ch02_ep6_q_upset"),
)

## Batidas do log de tempo do playtest
define CH02_EP6_BEAT_KING = "2.6 O Rei e desafio A"
define CH02_EP6_BEAT_TWO_SOURCES = "2.6 Duas fontes e desafio B"
define CH02_EP6_BEAT_TYPING = "2.6 Quatro minutos e sete itens"
define CH02_EP6_BEAT_HOOK = "2.6 Elevador, pausa e gancho"

label ch02_ep6:
    call dj_run_episode_opening("ch02_ep6") from after_ch02_ep6
    $ dj_playtest.start_chapter(CH02_EP6_BEAT_KING)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — O país de "o Breve"
    scene bg pixelneko_data_room with dissolve
    "Quarta, três da tarde. Volto do banheiro e tem uma pasta parda na minha mesa."
    "Dentro, um recibo impresso. 'Entregue: 1 arquivo digital. Assine.'"
    "Olho em volta. Ninguém. Só o elevador, fechando a porta bem devagar, como quem não quer ser notado."
    mc "{i}(Finalmente. Um uso pra caneta.){/i}"
    show lia neutral at left
    show yara neutral at right
    with dissolve
    lia "Quem trouxe?"
    mc "Ninguém."
    show yara smug
    yara "Íris."
    "O arquivo está no servidor. As instruções de cuidado estão no papel. Uma página inteira."
    "'Mantenha longe de tesouras.' Parece bula de planta. Ou de bicho. Leio essa linha e pulo o resto, que é o que se faz com bula."
    "São as contas novas da semana: nome, país e nível. Separados por vírgula. Então eu corto na vírgula. Simples."
    on_screen "Rei | o Breve | Portugal"
    mc "Tem um jogador chamado Rei que mora num país chamado o Breve."
    show lia excited
    lia "Onde fica?!"
    mc "Não sei. Mas já está no ranking da Dora."
    hide yara with dissolve
    $ dj_open_chat("dora")
    chat_dora "qual é a bandeira de 'o Breve'? não achei em lugar nenhum. preciso até as 15h38"

    menu:
        "É um país novo.":
            chat_dora "amei. que cor?"
            lia "Dourada! Com uma vírgula no meio!"
            yara "Esse país não existe. Ignora, Dora."
            chat_dora "já mandei fazer"
        "É erro meu. Conserto em dez minutos.":
            chat_dora "obrigada! 15h38 então"
            yara "São 15h31."
            mc "Eu falei dez do jeito que jogo promete fim de manutenção: com fé."
        "É o resto do nome de um rei.":
            chat_dora "que rei"
            "Eu explico a vírgula. Ela demora pra responder."
            chat_dora "e ele tá bem?"

    $ dj_close_chat()
    show lia grin at left
    show yara neutral at right
    with dissolve
    "Abro o arquivo cru. Linha 212. Está lá, entre aspas, com a vírgula e tudo: `\"Rei, o Breve\"`."
    lia "Rei, o Breve! Reinou por uma vírgula!"
    yara "As aspas dizem onde o nome acaba. Você cortou por cima."
    mc "Eu não vi as aspas."
    show yara smug
    yara "Estava na bula."
    hide lia with dissolve

    call dj_run_manga_panel("csv") from after_csv
    call dj_run_challenge("ch02_read_csv") from after_ch02_read_csv

    ## CENA 2 — Duas fontes
    $ dj_playtest.start_beat(CH02_EP6_BEAT_TWO_SOURCES)
    scene bg pixelneko_data_room
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "O Rei voltou pra Portugal. Inteiro. Aviso a Dora às 15h37. Ela manda um coração e uma coroa."
    "Conto as linhas do arquivo da Íris."
    on_screen "new accounts this week: 4812"
    mc "Quatro mil, oitocentas e doze contas novas."
    yara "Agora o servidor."
    "O registro do jogo não vem numa pasta. Não vem com bula. Chega de uma vez, um bloco de chaves e colchetes sem nem um bom-dia."
    show lia explaining
    lia "É JSON! Parece bagunça, mas é um armário! Dobrado!"
    yara "Ele diz quem jogou e em quantos dias. Separa quem veio mais de um."
    hide lia with dissolve

    call dj_run_manga_panel("json") from after_json
    call dj_run_challenge("ch02_who_came_back") from after_ch02_who_came_back

    ## CENA 3 — Quatro minutos de "digitando"
    $ dj_playtest.start_beat(CH02_EP6_BEAT_TYPING)
    scene bg pixelneko_data_room
    show yara neutral at left
    show lia neutral at right
    with dissolve
    on_screen "came back: 1377"
    "Mil, trezentas e setenta e sete. Olho pro número da Íris. Olho pro do servidor. Um deles está mentindo, e o do servidor tem menos bula."
    "Abro a conversa com ela. Digito. Apago. Digito a pior frase possível."
    $ dj_play_sfx(DJ_SFX_CHAT)
    "'Acho que o seu arquivo está errado.' Enviado."
    "O 'digitando' acende e não apaga. Passa um minuto inteiro. É uma tela de carregamento, só que com consequência."
    show lia panic
    lia "O que você escreveu pra ela?!"
    mc "Que o arquivo dela está errado. Mas eu pus um 'acho'."
    show lia neutral
    lia "O 'acho' é o lacinho no tijolo."
    "Dois minutos. A Yara puxa uma cadeira e senta de lado, entre mim e o monitor. Parece juíza de tênis."
    yara "Quatro mil, oitocentas e doze. Quem disse?"
    mc "A Íris."
    yara "Mil, trezentas e setenta e sete."
    mc "O servidor."
    show lia grin
    lia "Uuuh pro servidor! Eu torço pra quem numera!"
    yara "Sem torcida."
    yara "Você perguntou a mesma coisa pros dois?"
    "Abro a boca pra responder. Não tem nada lá dentro. Fecho."
    show lia neutral
    lia "Três minutos e meio. ...Alguém quer água? Eu quero água."
    hide lia with dissolve
    "Enquanto a Íris digita, a juíza aceita perguntas. Ela não disse isso. Só não levantou da cadeira."
    call dj_ask_questions("ch02_ep6_yara_wheel", "Olhar a tela") from after_ch02_ep6_yara_wheel

    "O 'digitando' apaga."
    $ dj_silence_bgm()
    $ dj_open_chat("iris")
    chat_iris "Primeiro. Meu arquivo não está errado. Ele está ouvindo."
    chat_iris "Segundo. Foi gerado hoje, às 9h02, e conferido às 9h04."
    chat_iris "Terceiro. Impresso na HP do segundo andar. O nome dela é Marlene."
    chat_iris "Quarto. 4.812 contas criadas em sete dias, até as 9h02 de hoje. Uma por linha."
    chat_iris "Quinto. O senhor perguntou: 'quem é novo?'. Está no seu pedido, com a pontuação antiga."
    chat_iris "Sexto. Ninguém perguntou quem voltou."
    chat_iris "Sétimo. Ela sabe quem chegou. O senhor quer saber quem ficou. Seja gentil com ela."
    "Leio o sétimo duas vezes. 'Ela' é a tabela."
    "Quem chegou: 4.812. Quem ficou: 1.377. Os dois números olham pra mim. Nenhum dos dois pisca."
    yara "As duas estão certas."
    "E a diferença entre as duas é gente que veio uma vez só. Três mil, quatrocentas e trinta e cinco."

    menu:
        "Eu errei a pergunta.":
            chat_iris "Sim. Ela era bonita. Só não era essa."
        "Desculpe. Com o arquivo também.":
            chat_iris "Ele aceita. Estava só um pouco amassado."
        "Qual item eu leio primeiro?":
            chat_iris "O primeiro."

    $ dj_play_bgm(DJ_BGM_OFFICE)
    chat_iris "Os sete itens terminaram. Se sobrou alguma dúvida, ela também tem lugar."
    hide yara with dissolve
    call dj_ask_questions("ch02_ep6_iris_wheel", "Pegar o recibo") from after_ch02_ep6_iris_wheel
    $ dj_close_chat()

    $ dj_playtest.start_beat(CH02_EP6_BEAT_HOOK)
    "Pego a caneta. Assino o recibo. Embaixo, no espaço que sobra, escrevo 'Desculpa'. A letra sai melhor do que eu esperava."
    scene bg pixelneko_corridor with dissolve
    show yara neutral at left
    show lia neutral at right
    with dissolve
    $ dj_play_sfx(DJ_SFX_ELEVATOR)
    "O elevador abre vazio. Ele vai levar o papel sozinho, no chão. Parece pouco."

    menu:
        "Mandar junto o biscoito da Lia.":
            show lia panic
            lia "O último?!"
            "O elevador sobe com o biscoito e volta com um guardanapo dobrado em quatro. Uma etiqueta diz: 'Farelo: 0'."
            show lia neutral
            lia "...Ela comeu tudo. Gostei dela."
        "Mandar junto a caneta nova.":
            mc "Ela era pra coisas importantes."
            "O elevador volta com a caneta deitada num papel limpo. Uma etiqueta diz: 'Escreve bem. Devolvida'."
            show yara smug
            yara "Ela testou."
        "Só o recibo, bem no meio do chão.":
            "Ajeito o papel. Saio. Volto e ajeito de novo."
            show yara smug
            yara "Quer a régua?"
            mc "...Você tem aí?"
            "Ela tem aí."

    "Antes de a porta fechar de vez, meu celular vibra. Uma mensagem só."
    "'Humano. Mas legível.' Da outra vez foi só 'legível'. Eu subi de categoria."
    "Pedi desculpa a uma tabela. Por escrito. E me senti melhor."

    ## PAUSA DO CAFÉ — a única escolha do episódio que paga pontos: 1 em qualquer opção
    scene bg pixelneko_data_room with dissolve
    show yara neutral at left
    show lia grin at right
    with dissolve
    "Quatro e meia. Hora do café. A Yara está diante do quadro branco com a caneta destampada. A Lia está com duas canecas e a cara de quem quer uma história."

    menu:
        "Ajudar a Yara com o quadro.":
            $ add_affinity(CH00_MENTOR_YARA, 1)
            hide lia with dissolve
            "Ela escreve 'QUEM CHEGOU'. Me passa a caneta. Eu escrevo 'QUEM FICOU' do lado, e a linha sobe como se tivesse pressa."
            "Ela olha pra inclinação. Olha pra mim. Não apaga."
            show yara smug
            yara "Está torto."
            mc "Quer que eu refaça?"
            yara "Não. Assim eu sei qual é a sua."
        "Contar à Lia a história do Rei, o Breve.":
            $ add_affinity(CH00_MENTOR_LIA, 1)
            hide yara
            show lia neutral at left
            with dissolve
            mc "Era uma vez um rei que foi cortado no meio por um estagiário."
            show lia excited
            lia "E a metade de baixo fundou um país! E a de cima ficou com a coroa! E elas se escreviam CARTAS!"
            mc "Separadas por vírgula."
            show lia panic
            lia "Para, eu vou chorar! Capítulo dois!"
            "Ela me entrega a segunda caneca pra ficar com as duas mãos livres. Novela precisa de gesto."

    ## GANCHO
    scene bg pixelneko_data_room with dissolve
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "Seis da tarde. No quadro, as duas perguntas, uma do lado da outra. No relatório do evento, um número só."
    mc "O relatório que o Bento recebe diz 'jogadores novos: 6.189'. De onde saiu isso?"
    "A Yara soma de cabeça. Eu somo no celular. Ela termina antes."
    yara "4.812 mais 1.377."
    mc "Alguém somou quem chegou com quem ficou?"
    show yara explaining
    yara "Duas fontes certas, um relatório errado. Quem junta as duas?"
    "É um script. Antigo. Roda sozinho toda madrugada, e ninguém mexe nele desde o lançamento."
    "A Yara olha pra Lia. A Lia olha pra um biscoito."
    show lia panic
    lia "Nossa, olha a hora! Alguém viu a hora? Que hora bonita!"

    scene bg player_bedroom_night with dissolve
    $ dj_play_bgm(DJ_BGM_NIGHT)
    "Nove e meia da noite. O celular vibra no travesseiro."
    $ dj_open_chat("iris")
    chat_iris "Oitavo. Recibo recebido. Desculpa arquivada. Não vence."

    menu:
        "E se eu errar de novo?":
            chat_iris "Nono. A pasta tem espaço."
            $ dj_post_message(MEMBER_PLAYER, __("Muito?"))
            chat_iris "Décimo. Eu escolhi o tamanho pensando no senhor."
        "Obrigado, Íris. Boa noite.":
            chat_iris "Nono. O expediente terminou às dezoito horas."
            "São nove e meia. Nenhum dos dois comenta."
            chat_iris "Décimo. Boa noite."
        "E o recibo da minha desculpa?":
            chat_iris "Nono. Justo."
            "De manhã vai ter um papel na minha mesa: 'Recebi: 1 desculpa. Estado: boa.'"
            "Não vai ter lugar pra eu assinar. Eu tenho uma caneta. Vou assinar."

    $ dj_close_chat()
    "Apago a luz. Duas fontes certas, um relatório errado."
    "E um script velho de que a Lia, que fala de tudo, não quis falar."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch02_ep6_bond
    jump expression dj_next_episode_label("ch02_ep7")

label ch02_ep6_q_csv_or_json:
    show yara explaining
    yara "CSV é corredor: uma linha atrás da outra, tudo no mesmo piso. JSON é prédio: tem andar, sala e gaveta dentro da sala."
    mc "E qual eu escolho, como arma no começo do jogo?"
    show yara neutral
    yara "Você recebe. Só não entra no prédio achando que é corredor."
    return

label ch02_ep6_q_why_text:
    show yara explaining
    yara "Texto passa em qualquer porta. Do outro lado, alguém monta de novo."
    mc "E esse alguém sou eu."
    show yara smug
    yara "Hoje, sim."
    return

label ch02_ep6_q_fought_iris:
    show yara neutral
    yara "Nós não brigamos. Trocamos documentos."
    mc "Quem ganhou?"
    yara "Ela arquivou os dois lados. E elogiou a minha margem."
    return

label ch02_ep6_q_both_right:
    show yara neutral
    yara "Que horas são? Que dia é hoje?"
    mc "São... duas perguntas."
    show yara smug
    yara "E alguma das respostas está errada?"
    return

label ch02_ep6_q_with_open:
    show yara explaining
    yara "Abre o arquivo e fecha quando o bloco acaba. Mesmo se der erro no meio."
    mc "E se eu abrir sem o `with`?"
    show yara neutral
    yara "Você fecha na mão. Todo mundo jura que lembra."
    return

label ch02_ep6_q_sorry_now:
    "Lá do bebedouro, com a boca cheia d'água, vem uma resposta."
    lia "Agora!"
    show yara neutral
    yara "Espera ela terminar."
    "O 'digitando' pisca, como se tivesse escutado."
    return

label ch02_ep6_q_why_comma:
    chat_iris "Nesse arquivo, a vírgula é a parede entre dois cômodos. O Rei trouxe uma parede no nome."
    $ dj_post_message(MEMBER_PLAYER, __("E eu cortei ele no meio."))
    chat_iris "O senhor o mudou de país. Acontece em mudança."
    return

label ch02_ep6_q_travels_whole:
    chat_iris "Embrulhado entre aspas. E quem abre a caixa precisa reconhecer o embrulho."
    lia "Plástico-bolha de rei!"
    return

label ch02_ep6_q_why_senhor:
    chat_iris "'Você' é para quem eu já vi. Do senhor, eu só tenho mensagens."
    $ dj_post_message(MEMBER_PLAYER, __("E se eu mandar uma foto?"))
    chat_iris "Foto é cópia. Eu espero o original."
    return

label ch02_ep6_q_leaves_trace:
    chat_iris "Deixa um. A chegada."
    chat_iris "Às vezes é tudo o que se tem de alguém."
    "A Lia ia fazer uma piada. Eu vi a piada chegar no rosto dela e dar meia-volta."
    return

label ch02_ep6_q_upset:
    chat_iris "De modo algum."
    yara "Foram sete itens."
    chat_iris "A impressora ficou."
    return
