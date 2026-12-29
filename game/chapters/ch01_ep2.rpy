## Capítulo 1, episódio 1.2 — Bem-vindo, espaço espaço LUNA
## Texto: openspec/specs/story-script/dialogue/ch01-ep2.md. Spec: openspec/changes/add-ch01-ep2/proposal.md

define ch01_ep2_bench_wheel = QuestionWheel(
    Question("same_name", "O computador não vê que é o mesmo nome?", "ch01_ep2_q_same_name", opens=("capital",)),
    Question("capital", "E maiúscula, também muda?", "ch01_ep2_q_capital"),
    Question("in_game", "Se eu arrumar, o nome dela muda no jogo?", "ch01_ep2_q_in_game"),
    Question("your_worst", "Qual foi o seu nome mais torto?", "ch01_ep2_q_your_worst"),
    Question("not_voting", "Tem alguém aqui que não vota no Rei do Pão?", "ch01_ep2_q_not_voting"),
)

define ch01_ep2_report_wheel = QuestionWheel(
    Question("line_number", "O número da linha é sempre o culpado?", "ch01_ep2_q_line_number"),
    Question("folder", "Que pasta preta é essa que você carrega?", "ch01_ep2_q_folder"),
    Question("closed_lid", "Você já fechou o notebook na cara de um erro?", "ch01_ep2_q_closed_lid"),
    Question("tutorial", "Por que quase ninguém passou do tutorial?", "ch01_ep2_q_tutorial"),
)

define ch01_ep2_stickers_wheel = QuestionWheel(
    Question("cat", "E esse gato descolando?", "ch01_ep2_q_cat"),
    Question("extinguisher", "Esse extintor é de verdade?", "ch01_ep2_q_extinguisher"),
    Question("mix_up", "Eu troco strip por lower toda hora. Tem macete?", "ch01_ep2_q_mix_up"),
    Question("like_me", "Tem algum com a minha cara?", "ch01_ep2_q_like_me"),
)

define ch01_ep2_folder_wheel = QuestionWheel(
    Question("cost_order", "Por que em ordem de custo?", "ch01_ep2_q_cost_order"),
    Question("luna_cost", "Quanto custou a Luna?", "ch01_ep2_q_luna_cost"),
    Question("name_error", "O 'NameError' é sempre letra trocada?", "ch01_ep2_q_name_error"),
    Question("from_lia", "Tem algum da Lia aqui?", "ch01_ep2_q_from_lia"),
)

define ch01_ep2_places = (
    FreeTimePlace(_("Bancada"), "lia", "ch01_ep2_bench"),
    FreeTimePlace(_("Mesa da Yara"), "yara", "ch01_ep2_desk"),
)

## Batidas do log de tempo do playtest
define CH01_EP2_BEAT_BENCH = "1.2 Bancada, nomes tortos e desafio A"
define CH01_EP2_BEAT_RED = "1.2 Tela vermelha e desafio B"
define CH01_EP2_BEAT_REPORT = "1.2 Reenvio, tempo livre e gancho"

label ch01_ep2:
    call dj_run_episode_opening("ch01_ep2") from after_ch01_ep2
    $ dj_playtest.start_chapter(CH01_EP2_BEAT_BENCH)
    $ dj_play_bgm(DJ_BGM_OFFICE)

    ## CENA 1 — O celular que queria ir embora
    scene bg pixelneko_data_room with dissolve
    "Duas da tarde. Passei a manhã no RH, com um formulário. A primeira pergunta era o meu nome. Essa eu acertei."
    "A bancada da Lia tem onze cabos, quatro copos e um sanduíche em cima do roteador, para esquentar."
    "O celular dela vibra e anda um centímetro. Vibra de novo. Está fugindo da empresa aos poucos."
    mc "Ele vai cair."
    show lia grin at center with dissolve
    lia "Cai nada! Eu fiz uma barreira!"
    "A barreira é uma borracha.{w=0.4} O celular passa por cima dela e se joga."
    show lia excited
    lia "É o fórum! Três prints das suas boas-vindas! Você tá famoso desde o almoço!"
    on_screen "Welcome,\ \ \ \ LuNaStArR\ \ \ !"
    on_screen "Welcome, xX_ReI_dO_PaO_Xx!"
    on_screen "Welcome,\ \ \ \ \ \ \ bia\ \ \ \ \ \ \ !"
    show lia neutral
    lia "A Bia emoldurou. Tá na parede dela, do lado de um diploma."
    mc "Eu entortei o nome de três pessoas antes do lanche."
    show lia grin
    lia "E eu já abri a votação! Nome mais torto do dia! Vota, vota!"

    menu:
        "Luna. Ela sobe e desce sem cair.":
            show lia excited
            lia "É um nome com escada! Eu também votei nela!"
            mc "Quantas vezes você votou?"
            show lia neutral
            lia "Eu tenho muitos navegadores."
        "Rei do Pão. Ninguém vira rei à toa.":
            show lia excited
            lia "Uma monarquia de padaria! E ele nem ganhou espaço sobrando, é torto de nascença!"
            "Penso nele, de coroa e avental, lendo a minha mensagem. O voto fica mais pesado."
        "Isso não é votação. É a minha ficha.":
            show lia neutral
            lia "Ficha é uma palavra forte. Eu chamo de mural."
            "Ela já imprimiu as três.{w=0.4} Tem fita adesiva pronta no dedo dela."

    mc "A Yara viu a Luna hoje cedo. Mas as outras duas ela não viu. Dá tempo de arrumar."
    "A Yara está a quatro metros, de costas, digitando. Na nuca do monitor dela tem um post-it virado pra nós."
    on_screen "Luna. Pão. Bia. 14h03."
    show lia neutral
    lia "...Ela faz isso sem virar a cabeça. A gente já testou com espelho."

    ## CENA 2 — Plástico-bolha
    mc "O meu código deu certo nos três testes. Eu vi. Teve até uma Capivara."
    lia "E tá certo mesmo! A frase abriu o buraco e pôs o que tinha no pote. Olha o que tinha no pote."
    on_screen "\"\ \ \ LuNaStArR\ \ \ \""
    mc "Quem coloca três espaços antes do próprio nome?"
    show lia excited
    lia "Eu, de luva!"
    "Então não fui eu que entortei.{w=0.4} Eu só carreguei a caixa sem olhar se vazava."
    show lia neutral at left
    call dj_ask_questions("ch01_ep2_bench_wheel", "Vamos arrumar") from after_ch01_ep2_bench_wheel
    show lia explaining at center
    lia "É tipo desembrulhar coisa frágil! Corta o plástico-bolha das duas pontas e deixa o meio quieto. Depois põe as letras na mesma altura!"
    "Duas da tarde e onze. Da nuca do monitor, o post-it me observa."

    call dj_run_manga_panel("text_methods") from after_text_methods
    call dj_run_challenge("ch01_clean_name") from after_ch01_clean_name

    on_screen "Welcome, lunastarr!"
    show lia excited
    lia "Olha ela! Parece que penteou o cabelo!"
    mc "Cabe na linha. Eu nunca fiquei tão feliz com uma pessoa parada."

    ## CENA 3 — Bom dia
    $ dj_playtest.start_beat(CH01_EP2_BEAT_RED)
    hide lia with dissolve
    "Falta reenviar pra todo mundo. A Lia mergulha embaixo da bancada, atrás da capinha do celular. A Yara continua de costas."
    "Digito rápido. Eu tenho cinco horas de carreira, já posso digitar rápido."
    $ dj_silence_bgm()
    $ dj_play_sfx(DJ_SFX_FAIL)
    "A tela inteira fica vermelha."
    "Fecho o notebook com as duas mãos, como quem tampa uma panela."
    "O ventilador dele continua soprando.{w=0.5} Pelas frestas sai uma luzinha rosa."
    mc "Bom dia."
    "São duas e vinte da tarde. Não tem ninguém na minha frente."
    "O erro continua lá dentro, no escuro, me esperando. E ninguém viu. Tecnicamente, eu posso ir morar em outra cidade."

    ## A única escolha do episódio que paga pontos: 2 em qualquer opção
    menu:
        "Yara. Travei.":
            $ add_affinity(CH00_MENTOR_YARA, 2)
            "Ela já está do meu lado. A cadeira dela ainda está girando, sozinha, lá do outro lado."
            show yara neutral at center with dissolve
            yara "Dois minutos de travamento. Pediu cedo."
            mc "Eu também tampei o notebook."
            show yara blush
            yara "...Bom. O pedido, não a tampa. Lia, ele é seu até as três."
            hide yara with dissolve
        "Lia. Socorro, mas baixinho.":
            $ add_affinity(CH00_MENTOR_LIA, 2)
            "Ela levanta rápido demais. A bancada inteira faz barulho de gaveta de talher."
            show lia excited at center with dissolve
            lia "Meu primeiro resgate do dia! Do seu dia. Eu já me resgatei seis vezes!"
            mc "A sua testa."
            show lia grin
            lia "Sete!"
        "Abrir a tampa e ler o erro em voz alta para a sala.":
            $ add_shared_affinity(("yara", "lia"), 1)
            mc "Com licença. Aqui diz 'NameError'. Diz 'line 4'. O resto tá em inglês e tá bravo."
            show yara neutral at left
            show lia excited at right
            with dissolve
            yara "Linha quatro."
            lia "Linha quatro!"
            "Falaram juntas. As duas se olham, ofendidas com a coincidência. Eu fecho a tampa de novo, por educação."
            hide yara with dissolve

    $ dj_play_bgm(DJ_BGM_OFFICE)
    show lia neutral at center with dissolve
    "A Lia puxa um banquinho. Levanta a tampa dois dedos e espia lá dentro, como quem procura um gato debaixo do sofá."
    if ch00_lia_reply == CH00_LIA_REPLY_KIND:
        "Ela tinha dito que queria ver o meu primeiro erro. Eu espero a risada."
        lia "Ele tem quatro linhas e um susto. Dá pra cuidar."
    else:
        mc "Pode rir. Eu aguento."
        lia "Rir de quê? Esse aí eu tenho repetido. Dá até pra trocar."
    lia "Ele não tá bravo com você. Ele tá pedindo ajuda, só que gritando. Eu me identifico."
    mc "É muita linha. Por onde eu entro?"
    show lia explaining
    lia "Lê de baixo pra cima! Erro é igual a fofoca, o importante vem no final!"
    "Ela abre a tampa inteira. O vermelho ilumina nós dois. Parece que a gente está acampando."

    menu:
        "(Para o notebook) Desculpa.":
            "O ventilador diminui. Escolho acreditar que uma coisa tem a ver com a outra."
            show lia grin
            lia "Ele aceitou! Comigo ele demora mais. A gente tem histórico."
        "(Para o notebook) Fala mais baixo.":
            "Abaixo o brilho até o fim. O vermelho vira um rosa-velho de sala de espera."
            show lia neutral
            lia "Não conserta nada. Mas que ambiente."
        "Não dizer nada.":
            "Encaro a tela. Ela me encara. Passam dez segundos."
            show lia grin
            lia "Quem piscar primeiro, perde."
            "O cursor pisca."

    on_screen "NameError: name 'player_nome' is not defined"
    mc "Ele tá dizendo que não conhece `player_nome`."
    show lia panic
    lia "E eu também não! QUEM é essa pessoa?!"
    mc "E ali em cima tem um número."
    show lia explaining
    lia "É o endereço! Ele grita, mas grita com endereço!"

    call dj_run_manga_panel("read_error") from after_read_error
    call dj_run_challenge("ch01_read_error") from after_ch01_read_error

    on_screen "Message ready."
    mc "Voltou."
    "Olho pras minhas mãos. Continuam no teclado.{w=0.4} Nenhuma das duas foi pra tampa."
    show lia grin
    lia "Ó. Já não fecha a porta na cara da visita."

    ## CENA 4 — Milhares e três
    $ dj_playtest.start_beat(CH01_EP2_BEAT_REPORT)
    "Agora o reenvio. Cabe uma frase embaixo do nome, e a Lia acha que eu devo uma explicação ao povo."

    menu:
        "Prezado jogador: lamentamos o ocorrido com o seu nome.":
            forum "abri isso e achei que tinha perdido um processo"
            show lia panic
            lia "Você assinou 'cordialmente'! Pra um cara chamado Rei do Pão!"
        "Seu nome é lindo. O nosso código é que não era.":
            forum "eu me chamo xX_Rei_do_Pao_Xx. ninguem nunca tinha me falado isso"
            "A Lia lê com a mão no peito. O sanduíche do roteador começa a soltar fumaça."
        "Só o conserto, sem comentário.":
            forum "arrumaram e fingiram que nao aconteceu nada. confio"
            show lia neutral
            lia "É assim que eu devolvo panela emprestada."

    "Envio. O contador volta a subir. Escuto passos, e a minha coluna endireita sem me consultar."
    show lia neutral at right
    show yara neutral at left with dissolve
    "A Yara lê a mensagem por cima do meu ombro. Segue andando.{w=0.4} Um passo. Dois."
    show yara smug
    yara "Você não prometeu dez giros. Evoluiu."
    mc "Mas eu deixei a tela vermelha."
    show yara neutral
    yara "O vermelho mostra a linha. O verde às vezes esconde."
    show lia grin
    lia "Isso foi um elogio! Anota a hora!"
    hide yara with dissolve
    "O relatório de envio chega. Milhares de mensagens entregues. Na linha de baixo, as respostas."
    on_screen "Replies: 3"
    mc "Três? E os prints?"
    show lia neutral
    lia "Print é no fórum. Aí é quem respondeu por dentro do jogo. Três."
    "Milhares de boas-vindas. Três obrigados. Já fui a festa assim."
    mc "Tem outra coluna. Tutorial. Tá quase tudo igual."
    on_screen "not finished"
    show lia grin
    lia "Segunda-feira animada! O povo abre o jogo, olha o menu e vai trabalhar!"
    mc "Quase todo mundo?"
    show yara neutral at left with dissolve
    "A Yara volta para buscar o grampeador.{w=0.5} O grampeador está na mão dela."
    yara "Essa coluna fica. Ninguém apaga."
    show lia neutral
    call dj_ask_questions("ch01_ep2_report_wheel", "Fechar o relatório") from after_ch01_ep2_report_wheel

    hide yara
    show lia neutral at left
    $ dj_open_chat("random_memes")
    chat_lia "votação encerrada!! deu empate entre a luna e o rei do pão. a bia pediu recontagem"
    chat_lia "e olha, chegou um dos três obrigados!!"
    chat_gamer "obrigado! é a minha terceira conta, esqueci a senha das outras"

    menu:
        "Bem-vindo, bem-vindo e bem-vindo!":
            chat_gamer "kkkk vlw. ate a quarta"
            chat_lia "ele já tá planejando!! que organização"
        "Anota a senha num papel!":
            chat_yara "Num papel, não."
            chat_lia "num pote?"
            chat_yara "Lia."
        "Qual das três é você de verdade?":
            chat_gamer "a que tem o chapeu"
            mc "Eu respeito uma pessoa que abandona duas contas e leva o chapéu."

    $ dj_close_chat()

    ## TEMPO LIVRE
    call dj_spend_free_time(_("Antes de ir embora"), "ch01_ep2_places") from after_ch01_ep2_free_time

    ## GANCHO
    scene bg pixelneko_data_room with dissolve
    "Volto pra minha cadeira. Em cima do teclado tem um papel dobrado, paralelo à borda da mesa."
    on_screen "Reunião amanhã, 10h. Você lê UM número."
    mc "Um número."
    show lia neutral at center with dissolve
    lia "Um é tranquilo! Um é quase nenhum!"
    "Viro o papel. Atrás tem mais uma linha."
    on_screen "Em voz alta."
    mc "Só um. O que pode dar errado?"
    "A Lia procura uma resposta.{w=0.5} O sanduíche pega fogo antes."

    $ dj_playtest.finish_chapter()
    call dj_play_bond_event from after_ch01_ep2_bond
    jump expression dj_next_episode_label("ch01_ep3")

label ch01_ep2_bench:
    scene bg pixelneko_data_room with dissolve
    show lia grin at left with dissolve
    "A Lia vira o notebook de costas pra mim. Tem mais adesivo do que notebook."
    lia "Pode perguntar! Cada um tem uma história e metade é verdade!"
    call dj_ask_questions("ch01_ep2_stickers_wheel", "Voltar") from after_ch01_ep2_stickers_wheel
    return

label ch01_ep2_desk:
    scene bg pixelneko_data_room with dissolve
    "A mesa da Yara tem quatro monitores, uma planta e nenhuma migalha. A planta parece com medo de soltar folha."
    show yara neutral at left with dissolve
    yara "A pasta está aberta. Você quer ler. Lê."
    call dj_ask_questions("ch01_ep2_folder_wheel", "Voltar") from after_ch01_ep2_folder_wheel
    return

label ch01_ep2_q_same_name:
    show lia explaining
    lia "Não! Pra ele, espaço é letra! Uma letra quietinha, no fundo da sala, mas tá na chamada!"
    mc "Então 'Luna' e 'espaço Luna' são duas pessoas."
    lia "Duas! E nem se cumprimentam!"
    return

label ch01_ep2_q_capital:
    show lia explaining
    lia "Muda! O `L` de salto e o `l` de chinelo, ele jura que nunca viu juntos!"
    mc "É a mesma pessoa no fim da festa."
    return

label ch01_ep2_q_in_game:
    show lia neutral
    lia "Não. Quando você limpa um texto, o Python te entrega um texto novo. O velho fica lá, torto e feliz."
    mc "E onde eu ponho o novo?"
    show lia grin
    lia "No pote! Senão ele limpa, você fala 'que lindo' e joga fora!"
    return

label ch01_ep2_q_your_worst:
    show lia grin
    lia "`liaaaaaaa`! Num jogo antigo! Eu dormi em cima do teclado na tela de criar conta!"
    mc "E deixou assim?"
    show lia neutral
    lia "Deixei. Fiz amigos com aquele nome. Tem um que até hoje conta os 'a' pra saber se sou eu."
    return

label ch01_ep2_q_not_voting:
    show lia panic
    lia "O Bento! Ele achou que era um candidato a vaga! Marcou entrevista!"
    mc "E pra qual vaga?"
    show lia neutral
    lia "Pão."
    return

label ch01_ep2_q_line_number:
    show yara explaining
    yara "É onde o Python parou. O problema pode ter nascido antes e só caído ali."
    mc "Então eu começo na linha e vou subindo."
    yara "Isso. Sem chamar a polícia na primeira porta."
    return

label ch01_ep2_q_folder:
    show yara neutral
    yara "Erros. Impressos."
    "Na lombada tem uma etiqueta: `até R$ 500`."
    mc "E os mais caros?"
    show lia panic
    lia "Têm rodinha."
    return

label ch01_ep2_q_closed_lid:
    "A Lia para de mastigar."
    show yara neutral
    yara "Já."
    mc "E depois?"
    yara "Abri. Demorei mais do que você."
    return

label ch01_ep2_q_tutorial:
    show lia grin
    lia "Eu fugi do tutorial duas vezes! Na segunda eles puseram uma seta, e eu fugi da seta!"
    mc "Mas você voltou."
    show lia neutral
    lia "Voltei. ...Ué. É. A gente volta."
    "A Yara grampeia uma folha. Uma só. Não tem nada para prender nela."
    return

label ch01_ep2_q_cat:
    show lia neutral
    lia "Foi o primeiro. Colei no dia em que uma coisa minha rodou aqui."
    "Ela aperta a pontinha solta com o polegar. A pontinha levanta de novo."
    show lia grin
    lia "Ele quer ver o mundo!"
    return

label ch01_ep2_q_extinguisher:
    show lia panic
    lia "É do prédio! Eu achei que era brinde!"
    mc "Tá escrito 'não remover'."
    show lia neutral
    lia "Agora tá escrito no meu notebook."
    return

label ch01_ep2_q_mix_up:
    show lia explaining
    lia "`strip` tira a roupa de frio das pontas! `lower` manda todo mundo sentar!"
    mc "E se o espaço estiver no meio do nome?"
    show lia neutral
    lia "Aí o `strip` não mexe. No meio pode ser sobrenome."
    return

label ch01_ep2_q_like_me:
    "Ela segura a cartela ao lado do meu rosto. Fecha um olho. Compara por um tempo longo demais."
    show lia neutral
    lia "Não. O seu eu ia ter que mandar fazer."
    show lia panic
    lia "Por lote! Sai mais barato por lote! Mil de você!"
    return

label ch01_ep2_q_cost_order:
    show yara explaining
    yara "Por data, eu lembro quando. Por custo, eu lembro por quê."
    mc "O primeiro custou um real e dez."
    show yara smug
    yara "Um e-mail com o anexo errado. O anexo era uma receita de lasanha."
    return

label ch01_ep2_q_luna_cost:
    "Ela já imprimiu. Está na segunda folha, atrás da lasanha."
    yara "Um reenvio. Dois centavos por cabeça."
    mc "Eu entrei na pasta no primeiro dia."
    show yara smug
    yara "Na página dois. Não se anima."
    return

label ch01_ep2_q_name_error:
    show yara explaining
    yara "Quase sempre. Ou você usou o nome antes de criar."
    mc "Tipo chamar alguém que ainda não nasceu."
    yara "Tipo isso. Ele não atende."
    return

label ch01_ep2_q_from_lia:
    "Ela passa quatro folhas de uma vez, com dois dedos."
    show yara neutral
    yara "Essas são minhas."
    return
