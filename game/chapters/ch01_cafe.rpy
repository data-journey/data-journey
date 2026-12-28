## Cap. 1: as manhãs do café, com a Dalva. Opcionais, sem pontos e sem pista da investigação.
## Texto: openspec/specs/story-script/dialogue/ch01-cafe.md

label ch01_cafe_first_visit:
    show dalva neutral at center
    "Cheiro de manteiga na chapa. Atrás do balcão, uma senhora de batom vermelho e lápis na orelha me olha como quem confere troco."
    dalva "Com fome? Com fome. Senta. Eu sou a Dalva. O forno é do padeiro, o resto é meu."
    show dalva grin
    dalva "Esse gato no crachá é do joguinho! Eu jogo. Pelas gemas. É bingo, só que sem ninguém pra cantar a pedra."
    mc "Não é bingo. Tem banner, tem taxa, tem garantia no—{w=0.2}{nw}"
    show dalva stern
    dalva "Sai prêmio? Sai. Nunca é o meu? Nunca. É bingo."
    return

## Segunda • Um atrás do outro
define ch01_cafe_monday_wheel = QuestionWheel(
    Question("tab", "Quem pode pendurar naquela caderneta?", "ch01_cafe_monday_q_tab"),
    Question("game", "A senhora joga a que horas?", "ch01_cafe_monday_q_game"),
)

label ch01_cafe_monday:
    scene bg corner_bakery
    "Oito e cinco. Saí cedo pra não chegar atrasado e agora estou adiantado demais pra parecer tranquilo. Entro na padaria da esquina pra tremer sentado."
    call ch01_cafe_first_visit from after_ch01_cafe_monday_first_visit
    "Ela põe um cesto de pão nos meus braços e vai atender outra pessoa. Quando volta, minhas mãos pararam. Ela pega o cesto e não comenta."
    show dalva neutral
    dalva "Primeiro dia. Dá pra ver daqui. E o que você faz lá?"
    menu:
        "Ensino a máquina a decidir. Se o item é raro, guarda. Senão, vende.":
            dalva "Faço isso com pão de ontem. Se tá bom, vira torrada. Senão, farinha."
            mc "Então a senhora programa."
            show dalva stern
            dalva "Eu trabalho."
        "Faço a máquina repetir uma conta até o fim da lista.":
            dalva "Eu conto duzentos pães toda manhã. No cento e dez alguém me dá bom-dia, e eu volto pro um."
            mc "O erro que eu vi no domingo era esse! A conta voltava pro zero no meio!"
            show dalva grin
            dalva "Deram bom-dia pra ela."
        "Ainda não sei. Eu cheguei ontem, de visita.":
            show dalva stern
            dalva "De visita? Com crachá, às oito da manhã?"
            mc "É provisório."
            show dalva neutral
            dalva "Pão também. Come."
    show dalva neutral at left
    call dj_ask_questions("ch01_cafe_monday_wheel", "Pedir a conta") from after_ch01_cafe_monday_wheel
    show dalva grin at center
    dalva "Onze! Um atrás do outro!"
    "É o preço.{w=0.4} Um senhor no fim do balcão aplaude."
    show dalva neutral
    dalva "Vinte anos cantando bingo no salão da igreja. Número sem rima eu não entrego."
    "O celular dela está encostado no açucareiro. Na tela, um pãozinho com asas e um nome: Murilo."
    show dalva quiet
    dalva "Meu neto. Mudou de cidade. A gente se fala por aí, no joguinho. ...Tá cedo. Deve estar dormindo."
    show dalva stern
    dalva "E você? Ensaiou o bom-dia? Não ensaiou. Vai."
    "Ensaio no caminho. Quando aperto o botão do elevador, já tenho três versões."
    $ dalva_visits += 1
    return

label ch01_cafe_monday_q_tab:
    show dalva neutral
    dalva "Se é meu cunhado, paga adiantado. Senão, se é freguês, pendura. Senão, paga agora."
    mc "O caso mais caro vem primeiro. Tem uma moça lá em cima que ia gostar da senhora."
    show dalva stern
    dalva "Ela conhece o meu cunhado?"
    return

label ch01_cafe_monday_q_game:
    show dalva neutral
    dalva "Às seis. Entro, pego as gemas, mando um presente e saio."
    mc "E a partida?"
    show dalva grin
    dalva "Às seis e cinco eu tô passando batom."
    return

## Terça • Dois palitos no paliteiro
define ch01_cafe_tuesday_wheel = QuestionWheel(
    Question("screen", "Por que o seu nome tá torto na tela?", "ch01_cafe_tuesday_q_screen"),
    Question("tab", "Como funciona a caderneta?", "ch01_cafe_tuesday_q_tab"),
)

label ch01_cafe_tuesday:
    scene bg corner_bakery
    "Hoje, às dez, eu leio um número em voz alta numa reunião. Um só. Já sonhei com ele."
    if not dalva_visits:
        call ch01_cafe_first_visit from after_ch01_cafe_tuesday_first_visit
    else:
        show dalva neutral at center
        dalva "Voltou? Voltou. O banco ainda tá do seu tamanho."
        "O pingado chega antes do pedido. Ela só confere se eu concordo."
    "Ela vira o celular pra mim, com força, como quem devolve peixe."
    show dalva stern
    dalva "Tá com defeito. Mandei o pãozinho pro Murilo, meu neto, que mudou de cidade. Ele sempre responde. Olha aí."
    on_screen "Gift sent to Murilo."
    on_screen "No reply yet."
    mc "{i}(Ontem eu aprendi a ler grito de máquina: o importante vem na última linha. Só que isso aqui não é um grito.){/i}"
    menu:
        "Traduzir tudo: O presente foi enviado. Ninguém respondeu ainda.":
            "Ela passa o pano do balcão na tela. A frase continua lá."
            show dalva quiet
            dalva "'Ainda.' Tá escrito 'ainda'?"
            mc "Tá. É a última palavra."
        "Traduzir metade: Diz que o presente foi enviado.":
            show dalva neutral
            dalva "E a linha de baixo?"
            mc "A de baixo é... detalhe."
            show dalva stern
            dalva "Detalhe eu cobro."
        "Isso não é defeito. Defeito vem com endereço.":
            show dalva neutral
            dalva "Que endereço?"
            mc "O número da linha. Quando o programa para, ele diz onde parou."
            show dalva stern
            dalva "Então quebrou e nem avisou. Pior ainda."
    show dalva neutral at left
    call dj_ask_questions("ch01_cafe_tuesday_wheel", "Pedir a conta") from after_ch01_cafe_tuesday_wheel
    show dalva grin at center
    dalva "Onze! Dois palitos no paliteiro!"
    if not dalva_visits:
        "É o preço. Ela segura o meu troco até eu achar graça."
    else:
        mc "Ontem era 'um atrás do outro'."
        show dalva grin
        dalva "Ontem era ontem. Rima repetida é pão dormido."
    "Eu não contei da reunião pra ela.{w=0.4} Eu estava lendo o papel em voz alta desde que sentei."
    show dalva neutral
    dalva "Vai falar na frente dos outros? Vai. Então come a casca. Miolo dá soluço."
    $ dalva_visits += 1
    return

label ch01_cafe_tuesday_q_screen:
    show dalva grin
    dalva "Torto? Tá no meio! Dei três espaços de cada lado. Nome meu não encosta em parede."
    mc "Eu aprendi um comando que corta os espaços das pontas. E outro que põe tudo em minúscula."
    show dalva stern
    dalva "Experimenta."
    return

label ch01_cafe_tuesday_q_tab:
    show dalva neutral
    dalva "Nome em cima, conta embaixo. O nome fica. A conta muda todo dia."
    mc "Isso é uma variável! Eu levei a segunda inteira pra entender!"
    dalva "Isso é fiado."
    return

## Quarta • As pernas da cegonha
define ch01_cafe_wednesday_wheel = QuestionWheel(
    Question("limit", "Quanto uma pessoa pode dever aqui?", "ch01_cafe_wednesday_q_limit"),
    Question("prize", "Já saiu coisa boa pra senhora no joguinho?", "ch01_cafe_wednesday_q_prize"),
)

label ch01_cafe_wednesday:
    scene bg corner_bakery
    if not dalva_visits:
        call ch01_cafe_first_visit from after_ch01_cafe_wednesday_first_visit
    else:
        show dalva neutral at center
        dalva "Sentou torto. Dormiu? Dormiu. Então é orgulho."
        "Endireito as costas. Ela já está passando manteiga no meu pão."
    show dalva neutral
    dalva "E ontem, aprendeu o quê? Fala em português."
    mc "Que pra máquina existe número e existe texto. Com texto, um mais um dá onze."
    show dalva grin
    dalva "No bingo também."
    show dalva neutral at left
    call dj_ask_questions("ch01_cafe_wednesday_wheel", "Contar da regra") from after_ch01_cafe_wednesday_wheel
    show dalva neutral at center
    mc "E eu escrevi uma regra pra saber quem tá jogando. Tem que ter entrado há pouco tempo e ter jogado pelo menos uma partida. As duas coisas."
    show dalva grin
    dalva "Então eu tô na lista! Entro todo dia, às seis. Mando o pãozinho pro meu neto, o Murilo. Cinco meses, nenhuma falta!"
    mc "E as partidas?"
    show dalva neutral
    dalva "Aquilo de bater no bichinho? Deus me livre. Nunca."
    "Entrou: verdadeiro. Jogou: falso. Eu sei quanto isso dá com um `and` no meio.{w=0.5} Fui eu que pus o `and`."
    "A regra está certa.{w=0.4} E ela está na minha frente, com o pano no ombro, esperando os parabéns."
    menu:
        "Tá. Claro que tá.":
            $ ch01_dalva_rule = "said_yes"
            show dalva grin
            dalva "Cinco meses! Põe o meu nome em cima!"
            "O segundo pão na chapa vem por conta da casa."
            "Mordo. Está ótimo. É a pior parte."
        "Por essa regra, não. Ela conta quem joga.":
            $ ch01_dalva_rule = "said_no"
            show dalva stern
            dalva "E ela tá errada?"
            mc "Não. A pergunta era quem joga."
            show dalva quiet
            dalva "Então tá certa. Eu não jogo, moço. Eu entrego."
        "Morder o pão pra não responder.":
            $ ch01_dalva_rule = "dodged"
            "Mastigo. O pão já acabou, e eu continuo mastigando."
            mc "...Eu vou conferir."
            show dalva stern
            dalva "Confere de boca vazia."
    ## Quem ouviu "não" ganha a rima sem sorriso.
    if ch01_dalva_rule == "said_no":
        show dalva neutral
    else:
        show dalva grin
    dalva "Onze! As pernas da cegonha!"
    $ dalva_visits += 1
    return

label ch01_cafe_wednesday_q_limit:
    show dalva neutral
    dalva "Até vinte, eu anoto. Até cinquenta, eu olho feio. Passou disso, ligo pra mãe."
    mc "Três respostas, de cima pra baixo, e para na primeira que servir. Eu levei a tarde de ontem nisso."
    show dalva grin
    dalva "Ligar pra mãe resolve quase sempre."
    return

label ch01_cafe_wednesday_q_prize:
    show dalva grin
    dalva "Sábado eu gasto as gemas. Um giro só. Outro dia saiu um jacaré dourado."
    mc "É o Dragão Estelar. Cinco estrelas. Tem gente que chora por ele."
    show dalva neutral
    dalva "Botei o nome de Valdir."
    return

## Quinta • Onze
define ch01_cafe_thursday_wheel = QuestionWheel(
    Question("month", "Como a senhora fecha a caderneta no fim do mês?", "ch01_cafe_thursday_q_month"),
    Question("cushion", "Por que só este banco tem almofada?", "ch01_cafe_thursday_q_cushion"),
)

label ch01_cafe_thursday:
    scene bg corner_bakery
    "Trouxe uma caixa de sapato embaixo do braço e uma ordem: não comentar com ninguém. Ponho a caixa no banco do lado. Ela ocupa mais lugar do que devia."
    if not dalva_visits:
        call ch01_cafe_first_visit from after_ch01_cafe_thursday_first_visit
    else:
        show dalva neutral at center
        dalva "Sapato novo? Não é sapato. Não vou perguntar."
        "Ela pergunta com a sobrancelha até o café chegar."
    if ch01_dalva_rule == "said_yes":
        show dalva grin
        dalva "E a minha lista? Já subi de posição?"
    if ch01_dalva_rule == "said_no":
        show dalva stern
        dalva "Hoje eu entreguei de novo. Só pra você saber."
    if ch01_dalva_rule == "dodged":
        show dalva neutral
        dalva "E a lista, conferiu? Não conferiu."
    "A fila do balcão tem cinco pessoas. Ela atende três de uma vez, sem olhar pra nenhuma."
    mc "Isso é uma fatia. Eu começo a contar no zero e paro antes do três. Dá três pessoas."
    show dalva stern
    dalva "Zero é quem não veio."
    show dalva neutral at left
    call dj_ask_questions("ch01_cafe_thursday_wheel", "Terminar o café") from after_ch01_cafe_thursday_wheel
    show dalva quiet at center
    dalva "Moço. Você trabalha lá. Tem o meu neto, o Murilo. Ele mudou de cidade e responde cada vez menos."
    dalva "Vê pra mim se ele entra no joguinho. Só se entra."
    "Dá pra ver. São três cliques. Ontem eu fiz isso com um amigo, e uma mão fechou a tampa até encostar nos meus dedos."
    menu:
        "Não, Dalva.":
            show dalva stern
            dalva "Não pode ou não quer?"
            mc "Dá pra fazer. É por isso que não."
            "Ela procura um defeito na frase. Não acha e fica mais brava."
        "Ele ia gostar que eu olhasse?":
            "O pano para no meio do balcão."
            show dalva quiet
            dalva "...Ia ficar um mês sem falar comigo."
            "Ela ouve o que disse. Vai ligar a chapa. A chapa já está ligada."
        "Pergunta pra ele.":
            show dalva stern
            dalva "Se eu pergunto, ele responde por obrigação."
            mc "E se ele responder porque quer?"
            dalva "Aí eu não precisava ter perguntado."
    "Ela troca o meu copo grande por um pequeno. Com o café dentro."
    show dalva stern
    dalva "Onze."
    "No fim do balcão, um senhor já está com as mãos abertas, esperando a rima.{w=0.6} Ele guarda as mãos."
    $ dalva_visits += 1
    return

label ch01_cafe_thursday_q_month:
    show dalva neutral
    dalva "Vou de nome em nome, somando. Quem já pagou eu pulo."
    mc "É um `for` com filtro e soma. Eu levei a noite de ontem inteira."
    show dalva grin
    dalva "Eu levo uma novela."
    return

label ch01_cafe_thursday_q_cushion:
    show dalva neutral
    dalva "Era do meu neto. Fazia lição aí e comia o recheio do sonho pelo furo."
    mc "E ninguém percebia?"
    show dalva grin
    dalva "O padeiro passou anos achando que o creme encolhia."
    return

## Sexta • Dois postes sem fio
define ch01_cafe_friday_wheel = QuestionWheel(
    Question("pages", "Cada freguês tem uma página?", "ch01_cafe_friday_q_pages"),
    Question("contract", "E se o meu contrato não sair hoje?", "ch01_cafe_friday_q_contract"),
)

label ch01_cafe_friday:
    scene bg corner_bakery
    if not dalva_visits:
        call ch01_cafe_first_visit from after_ch01_cafe_friday_first_visit
    else:
        show dalva neutral at center
        dalva "Camisa passada? Passada. Só na frente."
    show dalva neutral
    mc "Eu escrevi uma função ontem. A senhora entrega uma coisa, ela trabalha e põe o resultado na sua mão."
    dalva "Padeiro."
    mc "Mas tem umas que só avisam. Gritam 'tá pronto!' lá de dentro, e na sua mão não vem nada."
    show dalva stern
    dalva "Padeiro novo."
    show dalva neutral at left
    call dj_ask_questions("ch01_cafe_friday_wheel", "Terminar o pão") from after_ch01_cafe_friday_wheel
    show dalva stern at center
    dalva "Defeito, esse joguinho. Todo dia eu mando um pãozinho pro meu neto, o Murilo. Mudou de cidade, e nada. Acho que nem chega."
    mc "Toca em cima do pãozinho. Aí mesmo, no seu celular. Acho que ele mostra se abriram."
    on_screen "Yesterday: opened, 23:50"
    "Ela rola a lista com o dedo. Todos abertos. Todos perto da meia-noite. Nenhuma palavra."
    show dalva quiet
    dalva "...Então chega. Ele só grita lá de dentro."
    menu:
        "Ele abriu todos.":
            show dalva quiet
            dalva "Abriu."
            "Ela limpa o balcão em volta do celular."
            "Limpa de novo, com muito cuidado pra não encostar nele."
        "Eu tenho um amigo assim. Três anos, e eu não sabia que ele jogava no ônibus.":
            show dalva neutral
            dalva "E perguntou o resto?"
            mc "Ainda não."
            show dalva stern
            dalva "Então não me dá conselho. Me dá o pano."
        "Não dizer nada. Empurrar metade do pão pro lado dela.":
            show dalva stern
            dalva "Eu vendo isso."
            "Ela come."
            "Come até a casca."
    if dalva_visits:
        $ dalva_tab_open = True
        mc "Onze! Dois... postes sem fio!"
        show dalva stern
        dalva "Guarda a carteira. E nunca mais faz isso."
        "Ela tira a caderneta do prego, lambe o lápis e abre uma página limpa. Copia o nome do meu crachá, letra por letra."
        on_screen "[player_name] · 11"
        show dalva neutral
        dalva "Quem deve, volta."
    else:
        show dalva grin
        dalva "Onze! Dois postes na calçada! Primeira vez paga. A caderneta é de quem volta."
    show dalva quiet
    dalva "Dez pra meia-noite. O que é que esse menino faz acordado?"
    $ dalva_visits += 1
    return

label ch01_cafe_friday_q_pages:
    show dalva neutral
    dalva "Tem. Nome, conta, telefone. Toda página igual, só muda o recheio."
    mc "Cada página é uma ficha com campos. Todas juntas são uma lista de fichas."
    dalva "Todas juntas são uma caderneta, moço."
    return

label ch01_cafe_friday_q_contract:
    show dalva neutral
    dalva "Amanhã o pão sai às seis do mesmo jeito."
    mc "Isso era pra me acalmar?"
    dalva "Era pra te dar o horário."
    return
