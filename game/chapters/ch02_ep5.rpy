## Capítulo 2, episódio 2.5 — Onze fusos
## Texto: openspec/specs/story-script/dialogue/ch02-ep5.md. Spec: openspec/changes/add-ch02-ep5/proposal.md

define ch02_ep5_yara_wheel = QuestionWheel(
    Question("what_import_brings", "O que o `import` traz junto?", "ch02_ep5_q_what_import_brings"),
    Question("date_as_text", "Por que a data vem como texto?", "ch02_ep5_q_date_as_text", opens=("which_country",)),
    Question("which_country", "E a data sabe em que país ela está?", "ch02_ep5_q_which_country"),
    Question("wrong_side", "Você já consertou o lado errado de uma cópia?", "ch02_ep5_q_wrong_side"),
    Question("little_piece", "E se eu copiar só um pedacinho?", "ch02_ep5_q_little_piece"),
)

define ch02_ep5_lia_wheel = QuestionWheel(
    Question("change_the_file", "O que acontece se eu mudar o arquivo importado?", "ch02_ep5_q_change_the_file"),
    Question("why_cookies", "Por que você fala de biscoito quando fica nervosa?", "ch02_ep5_q_why_cookies"),
    Question("who_plays", "Quem joga às três da manhã?", "ch02_ep5_q_who_plays", opens=("eleven_at_once",)),
    Question("eleven_at_once", "E onze países de uma vez?", "ch02_ep5_q_eleven_at_once"),
    Question("was_it_ugly", "Foi muito feio, eu defender a ilha?", "ch02_ep5_q_was_it_ugly"),
)

define ch02_ep5_places = (
    FreeTimePlace(_("Terraço"), "lia", "ch02_ep5_rooftop"),
    FreeTimePlace(_("Sala de servidores"), "yara", "ch02_ep5_servers"),
)

## Batidas do log de tempo do playtest
define CH02_EP5_BEAT_THEORY = "2.5 A teoria na mão e desafio A"
define CH02_EP5_BEAT_GENIUS = "2.5 Gênio por um minuto e desafio B"
define CH02_EP5_BEAT_NIGHT = "2.5 Onze países"
define CH02_EP5_BEAT_HOOK = "2.5 Tempo livre e gancho"

label ch02_ep5:
    call dj_run_episode_opening("ch02_ep5") from after_ch02_ep5
    $ dj_playtest.start_chapter(CH02_EP5_BEAT_THEORY)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — A teoria na mão
    scene bg pixelneko_server_room with dissolve
    "Quarta, nove da manhã. Dormi três horas. Foram as três horas mais produtivas da minha vida."
    "Tenho uma teoria. Ela é tão boa que eu escrevi antes que fugisse. O papel mais perto era eu."
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "A Yara olha pra minha cara. Depois pro meu braço. Depois pro café que eu estou segurando com a outra mão, com muito cuidado."
    yara "O que você tem na mão?"

    menu:
        "Mostrar.":
            "Abro a mão. A teoria vai do dedinho até o pulso. A conclusão dobra a esquina."
            yara "Tem fonte?"
            mc "Caneta azul."
        "Esconder no bolso.":
            mc "Nada."
            show lia grin
            lia "O bolso tá ficando azul!"
            show yara smug
            yara "Tira daí. Vai borrar a prova."
        "Quer segurar pra ler melhor?":
            "A Yara considera a mão. Pega uma régua e vira o meu pulso com ela."
            show yara blush
            yara "Letra péssima. Sobe a manga."
            show lia panic
            lia "Eu não tô aqui! Eu sou um armário!"

    show yara neutral
    show lia neutral
    mc "Três da manhã aqui. Que horas são em Tuvalu?"
    "Ninguém responde. Eu sabia que ninguém ia responder. Ensaiei a pausa no ônibus."
    mc "Seis da tarde! Seis da tarde, Yara! Eles saem do trabalho e vão direto pro Abismo!"
    show lia excited
    lia "O chat do Zeca! É o povo da ilha chegando em casa!"
    yara "Ninguém de lá jogou."
    mc "Ninguém jogou o evento. Mas entrou! Eles entram pra... passear. Depois do expediente."
    show yara explaining
    yara "Dá pra testar. Você precisa da hora de lá a partir da hora daqui."
    mc "Já tenho! Fiz uma função de madrugada. `local_hour`. Passou de vinte e quatro, ela volta pro zero sozinha. Tá no outro arquivo, é só eu pegar."
    "Abro o `local_time.py`. Seleciono tudo. Levo a mão ao Ctrl."
    "Uma caneca desce em cima do teclado. Não bate. Pousa. Exatamente em cima do C."
    show yara neutral
    yara "Não."
    mc "É uma linha."
    yara "Hoje é uma linha. Na semana que vem o relógio muda, você conserta uma, e a outra fica errada. Calada. Ninguém vai lembrar que ela existe."
    yara "Cópia é código órfão. Um dia ele quebra e ninguém vai ao enterro."
    show lia panic
    lia "Quem quer biscoito? Eu quero biscoito! Vamos falar de biscoito!"
    "Ninguém tinha perguntado nada pra ela."
    mc "{i}(Anotado. Com a outra mão.){/i}"
    "A caneca continua em cima do meu Ctrl. Eu não ouso empurrar."
    hide lia with dissolve
    call dj_ask_questions("ch02_ep5_yara_wheel", "Importar") from after_ch02_ep5_yara_wheel

    call dj_run_manga_panel("import") from after_import
    call dj_run_challenge("ch02_import_hour") from after_ch02_import_hour

    scene bg pixelneko_server_room
    show yara neutral at left
    with dissolve
    "A Yara puxa o teclado dela, digita uma linha e aperta Enter."
    "Estico o pescoço. `from local_time import local_hour`."
    mc "Você tá me importando?"
    show yara blush
    yara "O arquivo. Estou importando o arquivo."

    ## CENA 2 — Gênio por um minuto
    $ dj_playtest.start_beat(CH02_EP5_BEAT_GENIUS)
    "Respiro fundo. Passo as 4.100 fichas da ilha pela minha função."
    on_screen "3h here = 18h in Tuvalu"
    mc "DEZOITO HORAS! Saiu do trabalho! Jantou cedo! ABRIU O JOGO!"
    show lia excited at right with dissolve
    lia "VOCÊ É UM GÊNIO! Eu conheço um GÊNIO!"
    "Ela me sacode pelos ombros. O café vai embora. Não faz mal. Gênio não precisa de café."
    "Olho pra Yara. Ela está quase sorrindo. Eu vou lembrar desse 'quase'."
    show yara neutral
    yara "Faz com as outras."
    mc "Que outras?"
    yara "As 611 sem nível. Elas também têm país."
    mc "Mas a teoria é da ilha."
    yara "Então não vai doer."
    "Abro o arquivo das 611. Cada uma tem a data em que foi criada. Tento pegar a hora, e o Python me devolve a data inteira, como quem devolve um prato que eu não pedi."
    show yara explaining
    yara "Isso é texto. Ainda não é data."
    hide lia with dissolve

    call dj_run_manga_panel("dates") from after_dates
    call dj_run_challenge("ch02_read_hour") from after_ch02_read_hour

    ## CENA 3 — Onze países
    $ dj_playtest.start_beat(CH02_EP5_BEAT_NIGHT)
    scene bg pixelneko_server_room
    show yara neutral at left
    show lia neutral at right
    with dissolve
    "Rodo com todas. As da ilha e as 611. A lista desce devagar, um país de cada vez."
    on_screen "Tuvalu: 3h"
    on_screen "Peru: 3h"
    on_screen "Finland: 3h"
    mc "Não. Espera. Essa é a hora daqui. Falta passar pra hora de lá."
    "Passo. Na Finlândia, oito da manhã. No Peru, uma da madrugada. No Japão, três da tarde."
    mc "Então um cara no Peru acordou à uma, e uma moça na Finlândia pediu licença no meio do expediente..."
    "Ouço a minha voz ficar mais lenta."
    mc "...e todos criaram a conta na mesma hora que o pessoal da ilha."
    $ dj_silence_bgm()
    show yara explaining
    yara "Onze países. Uma madrugada só. A nossa."
    "Se fosse gente, ia ter manhã. Ia ter hora do almoço. Ia ter alguém que esqueceu a senha às cinco da tarde."
    "Não tem. Tem das três às quatro. Mais nada."
    show yara neutral
    "Ninguém em Tuvalu saiu do trabalho. A ilha nem sabe que a gente existe."

    menu:
        "Eu estava certo por um minuto.":
            yara "Cinquenta segundos."
            mc "Você cronometrou?"
            yara "Foi um bom tempo."
        "Vou guardar pra outra ilha.":
            show lia grin
            lia "Tem um monte! Uma há de dar certo!"
        "Refaz, eu quero ver cair de novo.":
            "A Yara roda de novo. Três. Três. Três. Cai igual. Com a mesma elegância."
            yara "Satisfeito?"
            mc "Foi melhor da segunda vez."

    $ dj_play_bgm(DJ_BGM_OFFICE)
    show yara neutral
    show lia neutral
    "Pego um lenço e esfrego a mão. A teoria não sai. Esfrego com álcool. Agora ela está brilhando."
    mc "A caneta era boa."
    lia "Ela precisa de um nome. Toda teoria que morre merece um."

    menu:
        "Abismo Depois do Expediente.":
            show lia excited
            lia "É nome de banda! O primeiro disco é triste!"
            show yara smug
            yara "E o último."
        "Rascunho 1.":
            yara "Um?"
            mc "Vai ter outros."
            "A Yara empurra a caneca dela dois centímetros pro lado. Agora cabe a minha."
        "Não quero dar nome. Eu me apego.":
            lia "Um minuto de silêncio, então."
            yara "Quinze segundos. Eu conto."
            "Ela conta mesmo. Bem baixinho."

    hide yara
    hide lia
    show lia neutral at left
    with dissolve
    lia "Toma. Biscoito de velório. É o mesmo de sempre, só que a gente mastiga devagar."
    call dj_ask_questions("ch02_ep5_lia_wheel", "Mastigar devagar") from after_ch02_ep5_lia_wheel

    show lia neutral at left
    show yara neutral at right
    with dissolve
    "Onze países. Viro a folha da Yara e tento pensar numa pergunta que não seja bonita. Só útil."

    menu:
        "Quem trabalha às três da manhã?":
            show lia grin
            lia "Eu!"
            yara "Você trabalha às três porque dorme às nove da manhã."
            lia "Trabalho!"
        "O que mais acontece às três da manhã?":
            show yara explaining
            yara "Aqui? Manutenção. Backup. Nada que crie conta."
            "Ela para de escrever no meio da palavra 'nada'. Depois termina."
        "Contar os países nos dedos.":
            "Brasil não. Tuvalu, Peru, Finlândia, Japão... No décimo, acabam os dedos."
            "A Lia estende o dela. O indicador, com um band-aid de gatinho."
            lia "Onze."

    "A Yara arranca a folha, dobra e guarda no bloquinho. Não risca nada."
    yara "Entraram todas na mesma hora. Falta saber se voltaram."

    ## CENA 4 — Destinatário errado
    hide lia
    hide yara
    with dissolve
    "Estou lavando a mão pela quarta vez quando o celular vibra. É uma mensagem da Yara. Ela está a dois passos de mim."
    show yara neutral at left with dissolve
    $ dj_open_chat("yara")
    chat_ticket "Chamado 'Tá quente aqui': em análise. Temperatura medida: 16 graus. O solicitante confirma o calor?"
    "Eu leio. Ela vê que eu li. Ela vê o que mandou."
    chat_yara "Destinatário errado. Apaga."

    menu:
        "Confirma?":
            "A bolinha dela fica cinza. Levanto a cabeça: ela está ali, a dois passos de mim, offline."
            "Três minutos depois, a bolinha volta."
            chat_yara "Em análise."
        "Apagado. E eu confirmo o calor.":
            chat_yara "Você está de casaco."
            "Ela não virou a cabeça pra saber."
        "Dezesseis é quente?":
            chat_yara "Depende do dia."
            hide yara
            show lia neutral at left
            with dissolve
            "A Lia passa entre nós dois soprando as mãos. A Yara acompanha com os olhos e fica offline por três minutos."

    $ dj_close_chat()
    "O visor da parede marca 16. Eu tiro o casaco. Por solidariedade."

    ## TEMPO LIVRE
    $ dj_playtest.start_beat(CH02_EP5_BEAT_HOOK)
    call dj_spend_free_time(_("Quarta, hora do almoço"), "ch02_ep5_places") from after_ch02_ep5_free_time

    ## GANCHO
    scene bg pixelneko_server_room with dissolve
    show yara neutral at left with dissolve
    "Duas e meia da tarde. A Yara está parada na frente dos servidores, com o bloquinho aberto na página nova."
    yara "Elas chegaram de madrugada. Alguma voltou no dia seguinte?"
    mc "A Íris deve saber."
    yara "O banco da Íris guarda quem elas são. Não guarda quando elas vêm."
    mc "E quem guarda?"
    "Ela encosta dois dedos na porta do rack. Lá dentro, uma luzinha verde pisca sem parar, como se estivesse anotando a conversa."
    show yara explaining
    yara "O servidor do jogo. Ele anota todo mundo que entra."
    mc "Tipo um porteiro?"
    show yara smug
    yara "Um porteiro que nunca resumiu nada na vida."
    "Olho pra minha mão. Ainda dá pra ler 'Tuvalu'."
    "Eu tinha uma teoria na mão. Literalmente. Ficou lá até quinta."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch02_ep5_bond
    jump expression dj_next_episode_label("ch02_ep6")

label ch02_ep5_rooftop:
    scene bg pixelneko_rooftop with dissolve
    show lia explaining at left with dissolve
    lia "Tirar tinta da mão é fácil! Você precisa de guardanapo e fé!"
    "Ela molha o guardanapo no café, pega a minha mão e esfrega como quem lustra uma lâmpada mágica."
    mc "Tá saindo?"
    show lia neutral
    lia "Tá espalhando. Mas com fé."
    "Ela para no 'seis da tarde', bem no meio da palma. Passa em volta. Não esfrega em cima."
    mc "Faltou ali."
    show lia grin
    lia "Essa parte tava certa! Lá eram seis da tarde mesmo!"
    "Vou andar o resto do dia com um horário tatuado na mão. Foi a única coisa que sobreviveu."
    return

label ch02_ep5_servers:
    scene bg pixelneko_server_room with dissolve
    show yara neutral at left with dissolve
    "Atrás do último rack tem uma parede que eu nunca tinha visto. São onze relógios. Cada um com uma etiqueta: Tóquio, Lima, Helsinque."
    mc "Você pendurou isso hoje?"
    yara "Estavam aqui. Da época em que alguém achou que ia ficar bonito."
    "Comparo com o celular. Tóquio está atrasado. Lima parou. Helsinque anda pra trás."
    mc "Algum tá certo?"
    show yara smug
    yara "Um."
    mc "Qual?"
    yara "Descobre. Você já tem a função."
    "Fico ali vinte minutos, contando nos dedos. É o do canto, sem etiqueta. Marca a hora daqui."
    return

label ch02_ep5_q_what_import_brings:
    show yara explaining
    yara "O arquivo inteiro. Ele lê de cima a baixo e te entrega o que tem dentro."
    mc "Tudo?"
    show yara smug
    yara "Até o `print` de teste que você esqueceu lá."
    return

label ch02_ep5_q_date_as_text:
    show yara explaining
    yara "Arquivo só guarda letra. Pra ele, três da manhã é um desenho com dois-pontos."
    mc "E dá pra perguntar a hora pro desenho?"
    show yara neutral
    yara "Não. Primeiro vira data. Depois você pergunta."
    return

label ch02_ep5_q_which_country:
    show yara neutral
    yara "Só se alguém contou pra ela."
    show yara explaining
    yara "Hora sem fuso é endereço sem cidade. Você chega. No lugar errado."
    return

label ch02_ep5_q_wrong_side:
    show yara neutral
    "Ela pega a caneca. Dá um gole comprido demais pra uma caneca daquele tamanho."
    yara "O seu `import` está sem o nome do arquivo."
    mc "Eu ainda não escrevi o `import`."
    yara "Então escreve."
    "A caneca volta pra cima do C."
    return

label ch02_ep5_q_little_piece:
    show yara neutral
    yara "Um pedacinho."
    "Na mesa ao lado, um pacote de biscoito cai no chão. Ninguém tinha encostado nele."
    show yara smug
    yara "Nem o biscoito concorda."
    return

label ch02_ep5_q_change_the_file:
    show lia explaining
    lia "Muda pra todo mundo que importa! Na próxima vez que rodar, já vem o novo!"
    mc "Tipo patch: sai pra todo servidor. E se eu estragar?"
    show lia grin
    lia "Vem estragado pra todo mundo! Mas pelo menos você conserta num lugar só!"
    return

label ch02_ep5_q_why_cookies:
    show lia panic
    lia "Eu não fico nervosa! Quer biscoito?"
    "Espero. Ela olha pro que tem na mão, como se ele tivesse contado alguma coisa."
    show lia neutral
    lia "...Biscoito nunca pergunta de volta."
    return

label ch02_ep5_q_who_plays:
    show lia grin
    lia "Padeiro! Mãe de bebê! Eu!"
    mc "E vocês respondem o bom dia do Zeca?"
    show lia neutral
    lia "Às três da manhã eu dou bom dia até pro micro-ondas."
    return

label ch02_ep5_q_eleven_at_once:
    show lia neutral
    lia "Aí é festa. E ninguém chamou a gente."
    yara "Nem o Zeca."
    return

label ch02_ep5_q_was_it_ugly:
    show lia excited
    lia "Foi lindo! Errado, mas com mapa!"
    show lia neutral
    lia "Eu queria que alguém defendesse código meu assim."
    "Ela já está rindo quando termina a frase. Começou a rir um pouco antes da hora."
    return
