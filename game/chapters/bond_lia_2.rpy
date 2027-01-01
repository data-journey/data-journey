## Bond Event Lia 2 — Pasta feia
## Texto: openspec/specs/story-script/dialogue/bond-lia-2.md. O convite pode vir em qualquer tempo livre noturno a partir
## do 2.9, e a cena toca às 6h10 da manhã seguinte: por isso ela não cita o dia da semana.

label lia_bond_2_invite:
    show lia neutral
    "Ela puxa a manga da minha camisa. Fala com a manga, não comigo."
    lia "A padaria da esquina abre às seis. Hoje eu não vou dormir direito mesmo."
    show lia grin
    lia "Tem pão na chapa! Eu pago! E eu te mostro uma coisa feia!"

    menu:
        "Seis e dez. Com manteiga.":
            show lia excited
            lia "Dos DOIS lados!"
            return True
        "Hoje não dá.":
            show lia neutral
            lia "Tranquilo! Ela é feia todo dia. Não tem pressa."
            return False

label lia_bond_2:
    scene bg corner_bakery_rain with dissolve
    $ dj_play_bgm(DJ_BGM_NIGHT)
    $ dj_play_ambience(DJ_AMBIENCE_RAIN)
    "Seis e dez da manhã. Chuva fina. A padaria é a única luz acesa da rua."
    show lia neutral at left with dissolve
    "A Lia pede dois pães na chapa. Chegam dois pães na chapa. Ela empurra um pra mim e esquece que o outro existe."
    "Abre o notebook entre as xícaras. Vira a tela. No meio da área de trabalho, uma pasta."
    on_screen "ugly"
    mc "Feia?"
    show lia grin
    lia "É a minha coleção! Todo código meu que a Yara já reescreveu! Com data!"
    "São quarenta e um arquivos. Um embaixo do outro. Nenhum fora de ordem."
    show lia explaining
    lia "Este aqui ela mudou inteiro! Sobrou uma vírgula! Este ela devolveu com um 'não'! Só 'não'! Minúsculo!"
    mc "Até os 'não' têm data. Eu não sei nem o aniversário da minha mãe tão bem assim."

    menu:
        "Qual é o seu favorito?":
            show lia excited
            lia "O dezenove! Ela escreveu 'por quê?' na margem! Eu também não sabia!"
        "Quarenta e um é bastante.":
            show lia grin
            lia "É a maior coleção de Yara do mundo! Um dia vai valer dinheiro!"
        "Morder o pão e continuar lendo." (is_action=True):
            "O pão estala. Ela espera, quase sem respirar."

    "Desço até o fim. Subo de novo."
    mc "E os que funcionaram?"
    show lia neutral
    lia "Hã?"
    mc "Cadê a pasta dos que funcionaram?"
    "Era a hora da piada. A piada não vem.{w=0.5} Só a chuva."
    show lia grin
    lia "Quando funciona, eu acho que o computador ficou com pena!"
    "Eu não rio. Ela para de rir um segundo depois."
    show lia sad
    lia "...Não tem. Nunca fiz."
    "Um ônibus passa vazio. A água da poça sobe na calçada e desce."
    lia "A Yara lê código como quem lê contrato. Eu fico esperando ela chegar na letra miúda. A letra miúda sou eu."
    mc "Você acha que ela vai fazer o quê quando chegar lá?"
    lia "Ver que contratou a pessoa errada."
    "Ela diz pro pão. O pão já esfriou."

    menu:
        "Ela já leu até o fim. Ela sempre lê.":
            lia "...É."
            show lia neutral
            "Ela gira a xícara até a asa apontar pra mim. Depois desgira."
            lia "Então ela já sabe? E me deixou ficar?"
            "Não respondo. Não era pra mim."
        "Você guardou quarenta e um. Em ordem.":
            mc "Isso não é bagunça, Lia. É medo com data."
            show lia neutral
            "Ela conta os arquivos com o dedo, sem encostar na tela. Chega no fim e não faz piada."
        "Empurrar o pão dela pra mais perto." (is_action=True):
            "Ela olha o pão como se ele tivesse acabado de chegar. Morde um cantinho."
            show lia neutral
            lia "Tá frio."
            mc "Você gosta."
            lia "De pizza. Pão é outra conversa."

    mc "Me empresta o notebook?"
    show lia neutral
    "Ela empurra com dois dedos. Crio uma pasta nova, do lado da outra."
    on_screen "works"
    "Arrasto um arquivo pra dentro. Um só. O script que a gente virou a noite montando."
    "Ela lê o nome da pasta. Não diz nada por tanto tempo que a Dalva vem do balcão ver se está tudo bem."
    lia "Uma pasta com um arquivo só é a coisa mais triste que eu já vi."
    mc "Então põe mais."
    show lia blush
    lia "Não é assim! Tem que merecer! Tem critério! Tem..."
    "Ela puxa o notebook de volta. Dobra a tela pra eu não ver. Ouço um clique. Um arrastar. Um soltar."
    mc "Qual foi?"
    show lia grin
    lia "Segredo! Nem é bom! É só... ele funcionou."
    "Ela fecha a tampa e põe as duas mãos em cima."
    "Aí morde o pão. Inteiro. Frio."
    show lia neutral
    lia "...Dois arquivos. Agora eles podem conversar."
    "Lá fora, a chuva continua fina. Nenhum de nós dois trouxe guarda-chuva. Ninguém levanta."
    $ dj_stop_ambience()
    return
