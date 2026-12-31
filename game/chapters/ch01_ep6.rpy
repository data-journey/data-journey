## Capítulo 1, episódio 1.6 — Mil e duzentos, menos alguém
## Texto: openspec/specs/story-script/dialogue/ch01-ep6.md. Spec: openspec/changes/add-ch01-ep6/proposal.md

## As mesmas três perguntas; a resposta é de quem ele chamou.
define ch01_ep6_yara_wheel = QuestionWheel(
    Question("back_to_zero", "Por que o total voltava pro zero?", "ch01_ep6_q_yara_zero"),
    Question("this_late", "O que você tava fazendo aqui a essa hora?", "ch01_ep6_q_yara_late"),
    Question("wrong_before", "O telão já errou antes?", "ch01_ep6_q_yara_screen"),
)

define ch01_ep6_lia_wheel = QuestionWheel(
    Question("back_to_zero", "Por que o total voltava pro zero?", "ch01_ep6_q_lia_zero"),
    Question("this_late", "O que você tava fazendo aqui a essa hora?", "ch01_ep6_q_lia_late"),
    Question("wrong_before", "O telão já errou antes?", "ch01_ep6_q_lia_screen"),
)

define ch01_ep6_printer_wheel = QuestionWheel(
    Question("other_way", "Contar por outro caminho prova o quê?", "ch01_ep6_q_other_way"),
    Question("append_or_sum", "Então append é o contrário de somar?", "ch01_ep6_q_append_or_sum"),
    Question("how_many_times", "Yara, quantas vezes você já conferiu esse telão?", "ch01_ep6_q_how_many_times"),
    Question("who_are_they", "Quem são as duzentas e trinta e duas?", "ch01_ep6_q_who_are_they", opens=("gave_up",)),
    Question("gave_up", "Não pode ser gente que desistiu?", "ch01_ep6_q_gave_up"),
)

define ch01_ep6_dance_wheel = QuestionWheel(
    Question("steps", "Qual é o passo?", "ch01_ep6_q_steps"),
    Question("snacks", "Você perdeu a conta dos salgadinhos?", "ch01_ep6_q_snacks"),
    Question("so_fast", "Por que você desceu tão rápido?", "ch01_ep6_q_so_fast"),
    Question("lights_off", "Se eu apagar a luz de novo, você dança comigo?", "ch01_ep6_q_lights_off"),
)

define ch01_ep6_stairwell_wheel = QuestionWheel(
    Question("check_twice", "Quantas vezes você confere uma coisa?", "ch01_ep6_q_check_twice"),
    Question("when_to_stop", "E como você sabe a hora de parar?", "ch01_ep6_q_when_to_stop"),
    Question("home_at_six", "Eu devia ter ido pra casa às seis?", "ch01_ep6_q_home_at_six"),
    Question("elevator", "O elevador ficou parado no seu andar desde as seis.", "ch01_ep6_q_elevator"),
)

define ch01_ep6_places = (
    FreeTimePlace(_("Lobby"), "lia", "ch01_ep6_lobby"),
    FreeTimePlace(_("Escada de emergência"), "yara", "ch01_ep6_stairwell"),
)

## Batidas do log de tempo do playtest
define CH01_EP6_BEAT_ALONE = "1.6 O braço, o alarme e desafio A"
define CH01_EP6_BEAT_WITNESS = "1.6 968, quem ele chama e desafio B"
define CH01_EP6_BEAT_PRINTER = "1.6 A mesma resposta, tempo livre e gancho"

label ch01_ep6:
    call dj_run_episode_opening("ch01_ep6") from after_ch01_ep6
    $ dj_playtest.start_chapter(CH01_EP6_BEAT_ALONE)
    $ dj_silence_bgm()

    ## CENA 1 — O braço
    scene bg pixelneko_lobby_night with dissolve
    "Dezoito e vinte. A luz do lobby tem sensor. Se ninguém se mexe por três minutos, ela conclui que o prédio morreu."
    show lights_out zorder 5
    "Escuro."
    hide lights_out
    "Levanto o braço. A luz volta."
    "Tô há uma hora no chão, com o notebook no colo. O piso range quando eu respiro. A gente já tem uma relação."
    mc "Mil e duzentos."
    "É quanta gente o telão conta hoje no servidor 7. O da guilda. Eu li esse número do alto da escada e não consegui mais desler."
    if ch00_lobby_focus == CH00_LOBBY_METRICS:
        mc "{i}(No domingo eu quis consertar essa linha com um palpite. Hoje eu trouxe a conta.){/i}"
    else:
        mc "{i}(No domingo eu achei que isso era moleza. Hoje a gente tá se encarando.){/i}"
    "Ninguém pediu isso. Não tem tarefa, não tem prazo, não tem Dora. Eu tô trabalhando por gosto. Minha mãe não pode saber."
    "A lista tem vinte e quatro linhas, uma por hora. Cada linha diz quanta gente nova no dia passou na regra de ontem: entrou {b}e{/b} jogou."
    mc "Soma tudo, dá mil e duzentos, eu janto. Um plano simples."
    on_screen "total = 45"
    mc "Quarenta e cinco."
    "Quarenta e cinco pessoas não enchem nem o ônibus do Zeca."
    "Olho a última hora da lista. Quarenta e cinco. O computador contou as vinte e quatro e só se lembrou da que acabou de sair."
    show lights_out zorder 5
    "Escuro.{w=0.4} Braço.{w=0.4} Luz."
    hide lights_out
    "O NekoSlack apita."

    $ dj_open_chat("data_alerts")
    chat_alert "Movimento no lobby após o expediente. Duração: 1h02. Padrão: repetitivo."

    menu:
        "Sou eu. É o meu braço.":
            chat_alert "Mensagem não reconhecida: 'braço'."
            chat_lia "kkkkk qual dos dois"
            mc "{i}(O esquerdo. O direito tá de folga.){/i}"
        "Alarme falso. Está tudo sob controle.":
            chat_alert "Movimento no lobby após o expediente. Duração: 1h03."
            "A Yara reage com um ponto. No alarme, não em mim."
        "Dá pra manter a luz acesa? Tô no meio de uma conta.":
            chat_lia "que conta??"
            chat_yara "Que conta."
            "A mesma pergunta duas vezes. Só uma me fez ajeitar a coluna."

    $ dj_close_chat()
    mc "Tá. A conta tem que lembrar das horas anteriores. Eu já vi esse filme no domingo, com mochila."

    call dj_run_manga_panel("loop_accumulator") from after_ch01_ep6_loop_accumulator
    call dj_run_challenge("ch01_hourly_total") from after_ch01_hourly_total

    ## CENA 2 — Novecentos e sessenta e oito
    $ dj_playtest.start_beat(CH01_EP6_BEAT_WITNESS)
    $ dj_silence_bgm()
    on_screen "total = 968"
    mc "Agora sim! Novecentos e..."
    "Olho o telão. Mil e duzentos. Olho o notebook. Novecentos e sessenta e oito."
    "Refaço. 968."
    "Desligo o notebook, conto até dez, ligo. Ele me dá boa-noite pelo nome. 968."
    mc "Eu esperava errar por uns três. Gente que entra, olha o menu e vai embora."
    mc "Duzentos e trinta e dois não é gente olhando o menu. É uma escola inteira."
    "Na recepção, o gato do logo sorri pra mim. Está sorrindo assim desde domingo. Pode ser que ele saiba."

    menu:
        "Se der mil e duzentos, eu nunca mais peço um SSR.":
            "Espero três segundos pelo milagre."
            on_screen "total = 968"
            mc "Tá. O combinado foi desfeito. Eu quero o SSR."
        "Fala a verdade. Foi você.":
            "O gato sustenta o olhar. Ele é de fibra de vidro. Tem vantagem."
            on_screen "total = 968"
            mc "Isso não te inocenta."
        "Não dizer nada. Só encostar a mão na pata dele.":
            "Fria. Um pouco de pó. Alguém escreveu 'me lava' atrás da orelha."
            on_screen "total = 968"

    mc "Fiz quatro vezes. Deu igual. Eu nunca fiz nada igual quatro vezes na vida."
    "Então o errado sou eu. Penso nisso e fico quase aliviado. É um lugar que eu conheço, já sei onde fica o banheiro."
    "Só que eu preciso de alguém que olhe e diga."

    ## A única escolha do episódio que paga ponto: 1, para quem ele chamar
    menu:
        "Chamar a Yara.":
            jump ch01_ep6_yara_first
        "Chamar a Lia.":
            jump ch01_ep6_lia_first
        "Chamar o gato.":
            mc "Você viu tudo. Vai testemunhar?"
            show lights_out zorder 5
            "Escuro."
            hide lights_out
            "Levanto o braço. O gato não levantou nada. Preciso de um ser humano."

    menu:
        "Chamar a Yara.":
            jump ch01_ep6_yara_first
        "Chamar a Lia.":
            jump ch01_ep6_lia_first

label ch01_ep6_yara_first:
    $ add_affinity(CH00_MENTOR_YARA, 1)
    mc "{i}(Digito: 'tá ocupada?'. Apago. Digito: 'travei'. Envio.){/i}"
    show yara neutral at left with dissolve
    "O elevador abre antes de eu guardar o celular. A Yara sai de casaco, com a bolsa no ombro."
    yara "Eu tava passando."
    "O visor do elevador ficou parado no andar dela desde as seis. Eu vi. Eu tava precisando de alguma coisa pra olhar."
    call dj_ask_questions("ch01_ep6_yara_wheel", "Vem ver a conta") from after_ch01_ep6_yara_wheel
    show yara neutral at right
    show lia excited at left
    with dissolve
    "A porta da escada bate. A Lia aparece com um pacote de salgadinho e a cara de quem não foi convidada pra festa."
    lia "Luz acesa à noite e NINGUÉM me chama? Eu trouxe comida!"
    jump ch01_ep6_witness

label ch01_ep6_lia_first:
    $ add_affinity(CH00_MENTOR_LIA, 1)
    mc "{i}(Digito: 'você sabe contar?'. Ela responde antes de eu mandar o ponto.){/i}"
    show lia excited at left with dissolve
    "A escada treme. A Lia desce de dois em dois degraus, com um pacote de salgadinho aberto na boca."
    lia "Fei! Até fuzentos! Fepois eu invento!"
    "Ela tira o pacote dos dentes e senta no chão do meu lado sem perguntar por que a gente mora no chão."
    call dj_ask_questions("ch01_ep6_lia_wheel", "Vem ver a conta") from after_ch01_ep6_lia_wheel
    show lia neutral at left
    show yara neutral at right
    with dissolve
    "O elevador apita. A Yara está dentro, de casaco, olhando pra frente, como se o elevador tivesse decidido sozinho."
    yara "Ouvi mastigação."
    jump ch01_ep6_witness

label ch01_ep6_witness:
    ## CENA 3 — Outra testemunha
    $ dj_play_bgm(DJ_BGM_OFFICE)
    show lia neutral at left
    show yara neutral at right
    "Viro a tela pras duas. O telão, em cima. O meu número, embaixo. Parece jogo dos sete erros, só que com um."
    yara "Ninguém te pediu essa conta."
    mc "Eu sei."
    yara "...Continua."
    lia "Duzentos e trinta e dois a menos? É pouco ou é muito? Pera, eu vou ver!"
    "Ela abre um guardanapo no chão e começa a enfileirar salgadinhos. Um por jogador."
    yara "Você contou como?"
    mc "Hora por hora. Só quem jogou de verdade. Quatro vezes."
    yara "Do mesmo jeito, as quatro?"
    mc "...Do mesmo jeito, as quatro."
    show lia panic
    lia "Quarenta e sete, quarenta e oito... alguém falou 'quatro'! Agora eu não sei mais!"
    yara "De quem é o erro?"

    menu:
        "Meu.":
            yara "Quatro contas dizem que não."
            mc "As quatro são minhas. Elas me protegem."
            show yara smug
            yara "Então arruma uma que não te conheça."
        "Do telão.":
            yara "Cuidado. É caro ter razão."
            mc "Dá pra parcelar?"
            "Ela não ri. Olha pro telão e faz a conta de quantas parcelas."
        "Do gato.":
            show lia grin
            lia "Ele tem histórico!"
            yara "Ele nunca recebeu uma advertência."
            show lia neutral
            lia "É assim que eles agem."

    show yara explaining
    yara "Errar quatro vezes igual acontece. Se a régua está torta, medir de novo não ajuda. Conta de outro jeito."
    mc "Que outro jeito? Eu só tenho um. Eu aprendi ele no domingo."
    show lia explaining
    lia "Não soma nada! Pega a lista de jogadores e abre a porta da festa, um por um!"
    show lia excited
    lia "Jogou? Entra! Não jogou? Vai conversar com o segurança! O `append` é a porta!"
    mc "E no fim eu olho quanta gente tem na festa."
    show lia grin
    lia "Isso! E ninguém precisou de conta de mais!"
    show yara neutral
    yara "Lista vazia primeiro. Uma lista cheia de ontem já começa mentindo."
    "A Lia aproveita a frase e come a primeira fileira de jogadores."

    call dj_run_manga_panel("append") from after_append
    call dj_run_challenge("ch01_party_list") from after_ch01_party_list

    ## CENA 4 — A mesma resposta
    $ dj_playtest.start_beat(CH01_EP6_BEAT_PRINTER)
    show lia neutral
    "A porta da festa fecha. Pergunto quantos entraram."
    $ dj_silence_bgm()
    on_screen "len(played) = 968"
    show lights_out zorder 5
    "Ninguém fala nada. A luz apaga. Ninguém levanta o braço."
    lia "...Deu igual."
    hide lights_out
    "Levanto o braço. A luz volta. O número também."

    menu:
        "Eu acertei?":
            yara "Duas vezes. Por dois caminhos."
            mc "Eu achei que ia ser mais gostoso."
            "A Lia me passa um salgadinho. Aceito. Era um jogador."
        "Eu preferia ter errado.":
            lia "Eu sei. Quando é erro meu, pelo menos eu sei onde ele dorme."
            "A Yara olha pra Lia por um segundo. Depois volta pro telão."
        "Olhar pro telão e não dizer nada.":
            "Mil e duzentos, em azul, com sombra. É um número muito bem vestido."
            "Do meu lado, a Yara também não diz nada. A gente não diz nada no mesmo ritmo."

    mc "Então o telão tá errado?"
    "Espero ela dizer 'arredondamento'. Seria tão fácil. Eu ia pra casa. Eu ia jantar."
    yara "...Imprime as duzentas e trinta e duas."
    mc "As que sobraram?"
    yara "As que o telão conta e você não. Uma lista só. Nome, nível, partidas."
    lia "E quem vai ler tudo isso?"
    yara "Ele. Amanhã."
    mc "Duzentas e trinta e duas pessoas, amanhã cedo. Vou levar café."
    show lia grin
    lia "Pra elas? Que educado!"
    "A Yara põe o fone nos ouvidos."
    "O cabo do fone não está ligado em nada. Balança como se tivesse vento. Não tem."
    show lia neutral
    "A Lia olha o cabo, olha pra mim e oferece salgadinho."
    mc "Posso avisar no `#geral`?"
    yara "Ainda não."

    menu:
        "Ainda não quer dizer que um dia sim.":
            yara "Quer dizer que hoje eu não sei explicar."
            "Ela fala isso baixo, pro notebook. Acho que ele também não esperava."
        "O Bento ia querer saber.":
            yara "O Bento ia querer um motivo. Você tem um?"
            mc "Tenho duzentos e trinta e dois e nenhum."
            lia "E ele ia mandar um bolo. De qualquer jeito, ele ia mandar um bolo."
        "Guardar o celular no bolso.":
            "Ela vê o gesto. Não agradece. Afasta o meu notebook dois dedos da borda do balcão."
            show lia grin
            lia "Nota sete, esse aí."

    $ dj_play_bgm(DJ_BGM_OFFICE)
    show lia excited
    lia "A impressora da recepção é geniosa, tá? Ela demora pra esquentar. Tem que falar com ela de lado."
    ## As duas respondem, uma de cada vez, à esquerda; a direita é da roda.
    hide yara
    show lia neutral at left
    with dissolve
    call dj_ask_questions("ch01_ep6_printer_wheel", "Ajudar a impressora") from after_ch01_ep6_printer_wheel

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Até a impressora acordar"), "ch01_ep6_places") from after_ch01_ep6_free_time

    ## GANCHO
    scene bg pixelneko_lobby_night
    show lia neutral at left
    show yara neutral at right
    with dissolve
    "A impressora acorda com um gemido. A primeira folha sai. A segunda. A terceira."
    "Eu recorto. A Lia empilha. A Yara confere. Nome, nível, partidas. Nome, nível, partidas."
    $ dj_silence_bgm()
    "Na vigésima, eu paro a tesoura. Volto uma. Volto duas."
    mc "Yara. A impressora travou na mesma folha?"
    yara "Não travou."
    show lights_out zorder 5
    "A luz apaga. No escuro, ela continua imprimindo."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep6_bond
    jump expression dj_next_episode_label("ch01_ep7")

label ch01_ep6_lobby:
    scene bg pixelneko_lobby_night
    show lights_out zorder 5
    with dissolve
    "Escuro. Desta vez quem levanta o braço é a Lia. Os dois braços. E um joelho."
    hide lights_out
    show lia excited at left
    with dissolve
    lia "Seu método é triste! Três minutos parado e um aceno? A luz merece coreografia!"
    call dj_ask_questions("ch01_ep6_dance_wheel", "Voltar") from after_ch01_ep6_dance_wheel
    return

label ch01_ep6_stairwell:
    scene bg pixelneko_stairwell with dissolve
    show yara neutral at left with dissolve
    "Ela sobe quatro degraus e para. O casaco continua fechado. A bolsa continua no ombro. Ela continua não indo embora."
    yara "Aqui não tem sensor. Pode ficar parado."
    call dj_ask_questions("ch01_ep6_stairwell_wheel", "Voltar") from after_ch01_ep6_stairwell_wheel
    return

label ch01_ep6_q_yara_zero:
    show yara explaining
    yara "Você zerava dentro da repetição. Cada hora começava do nada e apagava a anterior."
    mc "Eu contratei um caixa que esvazia a gaveta a cada cliente."
    show yara smug
    yara "E ele foi muito pontual."
    return

label ch01_ep6_q_yara_late:
    show yara neutral
    yara "Trabalhando."
    mc "De bolsa no ombro?"
    show yara blush
    yara "Trabalhando em ir embora."
    return

label ch01_ep6_q_yara_screen:
    show yara neutral
    yara "Ele mostra o que entregam pra ele."
    mc "Isso não foi um não."
    "Ela olha o telão por cima do meu ombro. Depois escolhe um pedaço do chão para olhar."
    return

label ch01_ep6_q_lia_zero:
    show lia explaining
    lia "O zero tava morando dentro do `for`! Toda volta ele acordava e dizia 'bom dia, vamos começar!'"
    mc "E a hora anterior?"
    show lia neutral
    lia "Virou lenda. Agora ele acorda uma vez só, do lado de fora."
    return

label ch01_ep6_q_lia_late:
    show lia grin
    lia "Esperando o ônibus esvaziar! O das seis é um boss de trinta pessoas!"
    "Ela mostra o aplicativo do ônibus. É a tela do alerta."
    show lia neutral
    lia "...Tá, eu vi o alerta. Ninguém devia fazer conta triste sozinho."
    return

label ch01_ep6_q_lia_screen:
    show lia grin
    lia "Uma vez ele ficou de cabeça pra baixo! O Bento comemorou a queda a tarde inteira!"
    mc "E alguém percebeu?"
    show lia neutral
    lia "A Yara. Ela virou o pescoço, anotou e desvirou."
    return

label ch01_ep6_q_other_way:
    hide lia
    show yara explaining at left
    yara "Prova que o erro não mora no caminho. Pode morar na lista. Pode morar na regra."
    mc "Então ainda pode ser eu."
    show yara smug
    yara "Pode. Mas agora você tem concorrência."
    return

label ch01_ep6_q_append_or_sum:
    hide yara
    show lia explaining at left
    lia "Somar guarda só o tamanho! O `append` guarda as pessoas! No fim você sabe quantos E sabe quem!"
    mc "Com o total eu nunca ia poder imprimir ninguém."
    show lia grin
    lia "Na lista tem apelido! Dá até pra brigar com a pessoa!"
    return

label ch01_ep6_q_how_many_times:
    hide lia
    show yara neutral at left
    "Ela não ouve. Está de fone."
    "O fone não está ligado em nada."
    yara "...Hoje?"
    return

label ch01_ep6_q_who_are_they:
    hide lia
    show yara neutral at left
    yara "Contas que entraram e não jogaram."
    mc "Isso é o que elas fizeram. Eu perguntei quem são."
    yara "Eu também."
    return

label ch01_ep6_q_gave_up:
    hide yara
    show lia grin at left
    lia "Pode! Eu já desisti de jogo na tela de aceitar os termos!"
    yara "Alguns, sim. Duzentos, no mesmo servidor?"
    show lia neutral
    "A Lia mastiga mais devagar."
    return

label ch01_ep6_q_steps:
    show lia explaining
    lia "Braço, braço, gira, desvia do gato! No refrão a gente finge que esqueceu alguma coisa e volta!"
    "Eu desvio do gato. O gato não coopera."
    show lia grin
    lia "Você dança igual a boneco de treino! Eu tô falando como elogio!"
    return

label ch01_ep6_q_snacks:
    show lia neutral
    lia "Cheguei em cento e doze. Aí eu comi a prova."
    mc "Então são quantos, afinal?"
    lia "Uma barriga e meia. É muita gente, [player_name]."
    return

label ch01_ep6_q_so_fast:
    "Ela para no meio do giro, com um pé no ar."
    show lia neutral
    lia "Eu já fiquei aqui embaixo com um número que não batia. Eu fiz ele bater. Não dormi bem."
    show lia grin
    lia "O seu você deixou torto! Achei chique!"
    return

label ch01_ep6_q_lights_off:
    show lights_out zorder 5
    "Escuro. Os dois parados. Ninguém levanta o braço. Um,{w=0.4} dois,{w=0.4} três segundos."
    lia "...Tem um salgadinho no meu cabelo, né?"
    hide lights_out
    show lia neutral
    "A luz volta. Tem dois."
    return

label ch01_ep6_q_check_twice:
    show yara neutral
    yara "Eu contava. Parei."
    mc "Por quê?"
    yara "O número começou a parecer de outra pessoa."
    "Ela testa o corrimão com a mão. Duas vezes. Percebe. Põe a mão no bolso."
    return

label ch01_ep6_q_when_to_stop:
    show yara explaining
    yara "Dois caminhos, o mesmo resultado. Aí você para."
    mc "Funciona?"
    yara "Com número."
    return

label ch01_ep6_q_home_at_six:
    show yara smug
    yara "Devia. Está na política da empresa."
    "Ela tira da bolsa uma barra de cereal, parte ao meio e fica com a metade menor."
    yara "Isso também. Página nove."
    return

label ch01_ep6_q_elevator:
    show yara blush
    yara "Elevador também descansa."
    mc "Tinha alguém dentro."
    yara "...Come a barra."
    return
