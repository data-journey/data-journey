## Capítulo 1, episódio 1.7 — O vento mistura as pessoas
## Texto: openspec/specs/story-script/dialogue/ch01-ep7.md. Spec: openspec/changes/add-ch01-ep7/proposal.md

define ch01_ep7_drawer_wheel = QuestionWheel(
    Question("why_name", "Por que nome, e não posição?", "ch01_ep7_q_why_name", opens=("no_drawer",)),
    Question("no_drawer", "E se eu pedir uma gaveta que não existe?", "ch01_ep7_q_no_drawer"),
    Question("list_inside", "Dá pra pôr uma lista dentro da ficha?", "ch01_ep7_q_list_inside"),
    Question("cable_drawer", "O que mais tem na sua gaveta de cabos?", "ch01_ep7_q_cable_drawer"),
    Question("yesterday", "Você vai contar pra alguém sobre ontem?", "ch01_ep7_q_yesterday"),
)

define ch01_ep7_floor_wheel = QuestionWheel(
    Question("find_card", "Como eu acho uma ficha sem ler todas?", "ch01_ep7_q_find_card"),
    Question("change_one", "Se eu mudar a ficha 01, a 02 muda junto?", "ch01_ep7_q_change_one"),
    Question("siblings", "Você tem irmãos?", "ch01_ep7_q_siblings"),
    Question("coincidence", "Dez iguais ainda é coincidência?", "ch01_ep7_q_coincidence"),
)

define ch01_ep7_clouds_wheel = QuestionWheel(
    Question("that_cloud", "Aquela ali é o quê?", "ch01_ep7_q_that_cloud"),
    Question("kidney", "O rim já passou?", "ch01_ep7_q_kidney"),
    Question("ninth_card", "O que foi aquele silêncio na nona ficha?", "ch01_ep7_q_ninth_card"),
)

define ch01_ep7_bakery_wheel = QuestionWheel(
    Question("before_notice", "Você desceu antes do aviso?", "ch01_ep7_q_before_notice"),
    Question("alphabetical", "Em ordem alfabética, as iguais ficam juntas.", "ch01_ep7_q_alphabetical"),
    Question("baker", "O que o padeiro perguntou?", "ch01_ep7_q_baker"),
    Question("print_card", "Sobre aquela ficha do print...", "ch01_ep7_q_print_card"),
)

define ch01_ep7_places = (
    FreeTimePlace(_("Terraço"), "lia", "ch01_ep7_rooftop"),
    FreeTimePlace(_("Padaria da esquina"), "yara", "ch01_ep7_bakery"),
)

## Batidas do log de tempo do playtest
define CH01_EP7_BEAT_DRAWER = "1.7 Terraço, gavetas e desafio A"
define CH01_EP7_BEAT_STACK = "1.7 Campo errado, pilha e desafio B"
define CH01_EP7_BEAT_CLOTHESLINE = "1.7 Rajada, varal, tempo livre e gancho"

label ch01_ep7:
    call dj_run_city_morning("ch01_ep7", "ch01_cafe_thursday") from after_ch01_ep7_morning
    call dj_run_episode_opening("ch01_ep7") from after_ch01_ep7
    $ dj_playtest.start_chapter(CH01_EP7_BEAT_DRAWER)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — Quinta! Falta a Revisão da Lia, opcional: depende do sorteio (D5 de plan-python-chapters).
    scene bg pixelneko_rooftop with dissolve
    "A mesa grande da empresa está ocupada. Em cima dela tem um bolo do tamanho de um colchão. Na cobertura, em letra de confeiteiro: `QUINTA!`"
    show lia grin at left with dissolve
    mc "É aniversário de alguém?"
    lia "É quinta! O Bento descobriu que dá pra encomendar bolo sem motivo!"
    "Sobrou o terraço. Caixa d'água, cadeiras dobráveis, uma planta de plástico e um vento que já chegou irritado."
    "Trago duzentas e trinta e duas fichas numa caixa de sapato. A Lia traz um saco de pregadores e nenhuma preocupação."
    mc "Papel. No terraço."
    show lia excited
    lia "Ar fresco! Luz natural! E um varal, olha! Alguém pôs um varal aqui e nunca explicou!"

    menu:
        "Isso vai voar.":
            show lia neutral
            lia "Vai nada. Eu combinei com o vento."
            "Ela lambe o dedo, põe pra cima e acena com a cabeça, como quem fecha contrato."
        "Eu seguro a caixa. Você segura o resto.":
            lia "Que resto?"
            "Olho em volta. O resto é o terraço inteiro."
            mc "Pensando bem, me dá uns pregadores."
        "Terraço, sol, nós dois.":
            show lia neutral
            lia "...E duzentas e trinta e duas pessoas numa caixa de sapato."
            mc "Eu ia deixar elas de fora."
            "Ela prende um pregador na ponta do meu capuz e fica muito ocupada com a caixa."

    mc "Quantos pregadores tem aí?"
    show lia excited
    lia "Trinta!"
    mc "São duzentas e trinta e duas fichas."
    show lia neutral
    lia "Elas dividem."
    "Tiro a primeira ficha. A tesoura de ontem foi otimista. Tem ficha triangular."
    "Na folha está escrito `Kiko, 14, 3`."
    mc "Catorze é o nível e três são as partidas. Ou ele tem três anos e catorze partidas."
    show lia panic
    lia "Ou tem catorze gatos! Não dá pra saber! Tá tudo solto!"
    "Essa a gente usou de treino. O Kiko existe e joga. Três fichas depois, eu já não lembro qual número é o quê."
    show lia explaining
    lia "Falta etiqueta! Lista é fila, você acha pela posição. Dicionário é gaveta, você acha pelo nome!"
    show lia neutral
    lia "Na minha gaveta tem um garfo e a etiqueta diz 'cabos'. Mas a ideia é essa."

    call dj_ask_questions("ch01_ep7_drawer_wheel", "Montar a primeira gaveta") from after_ch01_ep7_drawer_wheel

    show lia excited
    lia "Faz uma de teste! De qualquer coisa! Uma coisa que você tá procurando!"
    "Tem uma coisa que eu procuro desde domingo."
    on_screen "{{\"item\": \"print\", \"lost_at\": \"lobby\", \"last_seen_with\": \"yara\"}"
    show lia neutral
    lia "Isso é... o print do ranking? Aquele do grampo?"
    mc "É referência profissional."
    if ch00_lia_reply == CH00_LIA_REPLY_CURIOUS:
        "Aproveito e faço mais uma: `{{\"story\": \"Ctrl+V\"}`. Entrego pra ela sem dizer nada."
        "Ela lê, põe a ficha no parapeito e pousa o copo de café em cima."

    call dj_run_manga_panel("dict") from after_dict
    call dj_run_challenge("ch01_player_card") from after_ch01_player_card

    ## CENA 2 — Campo errado
    $ dj_playtest.start_beat(CH01_EP7_BEAT_STACK)
    show lia neutral at left
    "Uma sombra cai em cima da ficha. O vento bagunça tudo nesse terraço, menos o rabo de cavalo dela."
    show yara neutral at right with dissolve
    yara "Quem é Kiko?"
    mc "Nível catorze, três partidas. Agora dá pra saber."
    show yara smug
    yara "Melhor. A de baixo tem um erro."
    "Ela puxa uma caneta do bolso, risca uma palavra da ficha do print e tampa a caneta. Clique."
    "A palavra é `lost_at`."
    show yara neutral
    yara "Campo errado. Não tá perdido."
    hide yara with dissolve
    "Ela sai. A porta do terraço fecha devagar, porque tem mola."
    "Olho pra Lia. A Lia olha pra uma nuvem."
    mc "Ela riscou o 'perdido'."
    lia "Aquela ali parece um rim."

    menu:
        "Pregar a ficha do print no varal, junto com as outras.":
            show lia grin
            lia "Isso! Anúncio público! 'Procura-se: vergonha, com grampo'!"
            "Prendo com dois pregadores. Cinco minutos depois, os dois pregadores continuam lá. A ficha, não."
            mc "Você viu alguém?"
            show lia neutral
            lia "Eu vi um rim."
        "Correr atrás da Yara e entregar a ficha do print.":
            scene bg pixelneko_stairwell
            show yara neutral at left
            with dissolve
            "Alcanço ela no segundo lance da escada. Estendo a ficha. Ela lê de novo, como se eu pudesse ter mudado alguma coisa."
            yara "Recebi. Não quer dizer nada."
            "Ela dobra em quatro antes de guardar. Coisa que não quer dizer nada a gente amassa."
            scene bg pixelneko_rooftop
            show lia neutral at left
            with dissolve
        "Guardar a ficha do print na carteira.":
            "Fica entre o vale-transporte e uma nota fiscal de gemas. É a parte importante da carteira."
            lia "Ela te corrigiu à mão, sabia? Em mim ela usa comentário."
            mc "Isso é bom?"
            show lia grin
            lia "A caneta é dela! Ela não empresta nem pra assinar o ponto!"

    ## CENA 3 — Uma pilha só
    show lia explaining
    lia "Agora faz com todas! Uma ficha por pessoa, todas com as mesmas gavetas, uma em cima da outra!"
    mc "Uma lista de dicionários."
    "Digo em voz alta e me assusto. Na segunda, eu achava que Python vinha com instruções de alimentação."
    show lia grin
    lia "Aí o `for` passa de ficha em ficha e abre sempre a mesma gaveta! Ele não cansa e não fofoca!"
    mc "A gaveta que eu quero é `matches`."

    call dj_run_manga_panel("list_of_dicts") from after_list_of_dicts
    call dj_run_challenge("ch01_player_stack") from after_ch01_player_stack

    $ dj_playtest.start_beat(CH01_EP7_BEAT_CLOTHESLINE)
    on_screen "232 players | matches: 0"
    show lia grin at left
    lia "Duzentas e trinta e duas pessoas de uma vez e você nem suou!"
    mc "Na segunda eu levei quinze minutos pra guardar o meu próprio nome."
    show lia excited
    lia "Isso é level up! Aceita e distribui os pontos!"
    mc "Todas com zero partidas. Isso eu já sabia. O que elas têm de diferente?"
    show lia neutral
    lia "Ué. O nome."
    "A pilha de papel está na cadeira, em ordem, bonita, conferida três vezes."
    "O vento, que tinha combinado com a Lia, lê as letras miúdas do contrato."
    "Rajada."
    show lia panic at left, hop
    lia "NÃO! Não, não! Segura o Norte! Eu pego o Sul!"
    "Tem papel no ar, na caixa d'água e dentro do meu capuz. Prendo quatro fichas com o pé. A Lia prende uma com um vaso e outra com o queixo."

    menu:
        "Salvar primeiro a que está quase caindo do prédio.":
            "Mergulho. Pego pela pontinha, com metade do corpo no parapeito e a outra metade arrependida."
            lia "É papel! Você é gente!"
            mc "Desculpa. Ela parecia com medo."
        "Salvar primeiro a maior pilha.":
            "Deito em cima de umas sessenta fichas, de braços abertos. O vento respeita. Uma pomba, não."
            show lia grin
            lia "Fica assim! Você é um ótimo peso de papel!"
            mc "Põe no meu currículo. Tem espaço."
        "Salvar primeiro a que grudou no cabelo da Lia.":
            show lia excited
            lia "Tira? Tá escrito o quê? É sorte?"
            "Tiro com cuidado. Diz nível 1, zero partidas."
            show lia neutral
            lia "...Já tirei biscoito pior."

    $ dj_silence_bgm()
    show lia neutral
    "O vento cansa. Fica aquele silêncio de festa depois que alguém derruba a mesa."
    "Levanto duas fichas, uma em cada mão, pra devolver no lugar certo."
    on_screen "{{\"name\": \"StarLuna_01\", \"level\": 1, \"matches\": 0}"
    on_screen "{{\"name\": \"StarLuna_02\", \"level\": 1, \"matches\": 0}"
    "Troco de mão. Troco de novo.{w=0.4} Se não fosse o número, agora ninguém no mundo saberia quem é quem."

    menu:
        "Cadastro repetido. Alguém clicou duas vezes.":
            show lia excited
            lia "Achei a três! E a quatro, no vaso!"
            mc "...Alguém clicou quatro vezes."
            show lia grin
            lia "Que dedo nervoso!"
        "Irmãs. É uma família grande.":
            show lia excited
            lia "Achei mais duas debaixo da cadeira! O Natal deve ser caótico!"
            mc "Imagina a chamada na escola."
            show lia grin
            lia "'StarLuna?' 'Presente!' 'Presente!' 'Presente!'"
        "Isso me dá um arrepio.":
            "A Lia ia rir. Ela já tinha aberto a boca."
            lia "...É. Um pouquinho."
            "Ela puxa a manga da camisa por cima da mão antes de pegar a próxima."

    "Cinco. Seis. A Lia comemora cada uma como se fosse figurinha. Sete. Oito."
    show lia neutral
    "Nove. Ela pendura a nona sem dizer nada."
    "Dez."
    mc "Nível 1, zero partidas. As dez."
    show lia grin
    lia "Entraram, leram os termos de uso e foram embora realizadas! Eu respeito!"
    "Foi rápido demais. Nem ela riu."

    ## CENA 4 — Roupa no varal. Na ilustração a Lia já aparece: nenhum sprite por cima.
    scene cg ch01_clothesline with dissolve
    "Sentamos no chão. Em cima da gente, as fichas balançam nos pregadores. De longe, parecem a roupa de uma família enorme e muito sem graça."

    menu:
        "Os Luna. Gente discreta.":
            lia "Moram há anos na rua e ninguém nunca viu eles tirando o lixo."
            mc "Eu tava brincando."
            lia "Eu também. Comecei brincando."
        "Não vou dar nome. Se eu der nome, eu me apego.":
            lia "Tarde demais! Aquela da ponta é a Cláudia!"
            "A Cláudia gira no pregador e fica de costas pra nós."
        "Elas já têm nome. É esse o problema.":
            "A Lia lê a fileira da esquerda pra direita. Depois da direita pra esquerda."
            lia "Não melhora."

    mc "O Zeca eu reconheço por um horário. Cinco e quarenta, todo dia. Nunca vi a cara dele."
    mc "Essas dez, eu não reconheço nem com o nome."
    lia "Se elas acenarem de volta, eu vou embora, tá? Aviso antes."
    mc "E se acenar só uma?"
    lia "Aí você cumprimenta. É falta de educação ignorar."

    $ dj_play_bgm(DJ_BGM_OFFICE)
    scene bg pixelneko_rooftop
    show lia neutral at left
    with dissolve
    call dj_ask_questions("ch01_ep7_floor_wheel", "Recolher a família") from after_ch01_ep7_floor_wheel

    "Conto as fichas. Conto de novo. Faltam onze."
    show lia grin
    lia "Vai ver foram jogar!"
    mc "Ia ser a primeira vez."

    $ dj_open_chat("general")
    chat_building "Prezados. Encontramos papéis de vocês na padaria da esquina. Um deles estava num sonho."

    menu:
        "Foi o vento. Assumo a culpa do vento.":
            chat_building "Registrado. O vento foi advertido."
            lia "Ele é reincidente!"
        "O sonho de creme ou o de doce de leite?":
            chat_building "Creme."
            "A Lia tira o chapéu que não está usando."
        "Os papéis são confidenciais. Já estou descendo.":
            chat_building "O padeiro já leu. Perguntou se a StarLuna_11 está bem."
            "Fico um tempo com o polegar em cima da tela. É uma boa pergunta."

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Papel, nuvem e pão"), "ch01_ep7_places") from after_ch01_ep7_free_time

    ## GANCHO
    scene bg pixelneko_rooftop
    show lia neutral at left
    with dissolve
    "De volta ao terraço, ponho a última ficha na caixa de sapato. Amarro com barbante, por causa do vento. Pelo menos é o que eu digo."
    show yara neutral at right with dissolve
    "A Yara está na porta, segurando a mola com o ombro. Olha a caixa como quem lê o preço."
    mc "Pronto. O servidor 7 inteiro. Só custou a manhã, meio telhado e um sonho."
    $ dj_silence_bgm()
    yara "Isso foi um servidor."
    mc "...Foi?"
    yara "São nove."
    "Olho pra caixa. Olho pra Lia. A Lia já está contando quantos pregadores sobraram."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep7_bond
    jump expression dj_next_episode_label("ch01_ep8")

label ch01_ep7_rooftop:
    scene bg pixelneko_rooftop with dissolve
    show lia excited at left with dissolve
    "Ela deita no chão com a mochila de travesseiro e aponta pra cima."
    lia "Regra: nuvem comum passa. Nuvem rara, a gente batiza. Só tem uma SSR por dia!"
    call dj_ask_questions("ch01_ep7_clouds_wheel", "Voltar") from after_ch01_ep7_clouds_wheel
    return

label ch01_ep7_bakery:
    scene bg corner_bakery with dissolve
    show yara neutral at left with dissolve
    "Ela já está no balcão. Do lado do café dela, onze fichas empilhadas. Alinhadas com a borda."
    yara "Onze. Em ordem alfabética. Uma tem creme."
    call dj_ask_questions("ch01_ep7_bakery_wheel", "Voltar") from after_ch01_ep7_bakery_wheel
    return

label ch01_ep7_q_why_name:
    show lia explaining
    lia "Porque posição muda! Alguém enfia o país no meio e o seu nível vira o Brasil!"
    mc "E com nome?"
    show lia grin
    lia "Pode enfiar o que quiser! `level` continua sendo `level`!"
    return

label ch01_ep7_q_no_drawer:
    show lia panic
    lia "Aí ele grita! `KeyError`! É o Python dizendo 'essa gaveta quem inventou foi você'!"
    mc "Última linha primeiro."
    "Ela põe a mão no peito, com três pregadores nos dedos. Prendeu a camisa."
    return

label ch01_ep7_q_list_inside:
    show lia explaining
    lia "Dá! Gaveta com fila dentro! Dá pra pôr até outra ficha!"
    mc "E outra dentro dessa?"
    show lia neutral
    lia "Dá. Mas uma hora você abre e tem um você lá dentro, abrindo."
    return

label ch01_ep7_q_cable_drawer:
    show lia grin
    lia "O garfo, um ímã, uma carta do banco e a chave de uma casa que eu não moro mais!"
    mc "E os cabos?"
    show lia neutral
    lia "Na geladeira. Eles esquentavam."
    return

label ch01_ep7_q_yesterday:
    show lia neutral
    lia "Eu? Eu não conto nada pra ninguém."
    "Espero."
    show lia panic
    lia "Eu contei pra cafeteira. Mas ela é da equipe!"
    return

label ch01_ep7_q_find_card:
    show lia explaining
    lia "Hoje? Passando por todas e perguntando 'é você?'. O computador faz isso rápido."
    mc "E se forem duzentas mil?"
    show lia grin
    lia "Aí ele faz rápido, só que você vai almoçar!"
    return

label ch01_ep7_q_change_one:
    show lia explaining
    lia "Não! São duas gavetas separadas! Elas só têm o mesmo recheio!"
    "Rabisco um sorriso na 01. A 02 continua séria. Prefiro a 02."
    return

label ch01_ep7_q_siblings:
    show lia grin
    lia "Três! Todos mais novos! Todos mais altos! É uma falta de respeito vertical!"
    mc "Dá pra confundir vocês?"
    show lia neutral
    lia "Por telefone. Pessoalmente, um quebra as coisas, outro esconde e a outra conta. Eu conserto com fita."
    "Ela olha pras dez fichas iguais. Nenhuma quebrou nada."
    return

label ch01_ep7_q_coincidence:
    show lia neutral
    "Ela tira um pregador do saco. Põe de volta. Tira outro."
    lia "Quer bolo? Lá embaixo tem bolo."
    mc "Lia."
    lia "É de quinta. Hoje é quinta. Isso, sim, faz sentido."
    return

label ch01_ep7_q_that_cloud:
    show lia neutral
    lia "Comum. Algodão genérico."
    mc "Tem um rabo de dragão."
    show lia excited
    lia "Onde?! ...SR! Você tem olho bom! Usa ele com moderação!"
    return

label ch01_ep7_q_kidney:
    show lia grin
    lia "Virou dois rins! Agora é um paciente completo!"
    "Ficamos um minuto torcendo pela saúde de uma nuvem."
    return

label ch01_ep7_q_ninth_card:
    show lia neutral
    lia "Eu rio de coisa repetida. Aí ela repete mais uma vez e fica séria. Não sei o número certo."
    mc "Foi nove."
    lia "Anota. Vai que serve pra piada."
    return

label ch01_ep7_q_before_notice:
    show yara neutral
    yara "Eu vi papel passando pela minha janela."
    mc "E o que você pensou?"
    show yara smug
    yara "'Lia.' Depois pensei em chover."
    return

label ch01_ep7_q_alphabetical:
    show yara neutral
    "Ela vira a pilha pra mim. As duas últimas: `StarLuna_11` e `StarLuna_12`. Lá em cima eu tinha parado na dez."
    yara "Por isso ordem alfabética."
    return

label ch01_ep7_q_baker:
    show yara neutral
    yara "Se era lista de convidados."
    mc "O que você disse?"
    yara "Que ninguém confirmou presença."
    return

label ch01_ep7_q_print_card:
    show yara blush
    yara "Dois pães de queijo. Um é seu. Come enquanto anda."
    hide yara with dissolve
    "Ela já está na calçada. O meu pão ainda está no balcão. O troco também. Ela nunca esquece troco."
    return
