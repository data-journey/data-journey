"""Chapter 2 Notebook notes and their Manga Guide slides, in the order the episodes teach them.

Pure data, as in `engines.data.glossary_ch01`. Each `alt` describes the sheet made from `art/prompts-cap2.md`.
"""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01
from engines.core.mentors import (
    EXPR_EXCITED,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_HAPPY,
    EXPR_PANIC,
    EXPR_SHOCK,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.glossary_model import (
    NOTE_CLASS,
    NOTE_COMPREHENSION,
    NOTE_COUNT_GROUP,
    NOTE_CSV,
    NOTE_DATES,
    NOTE_GET,
    NOTE_IMPORT,
    NOTE_INHERITANCE,
    NOTE_JSON,
    NOTE_LAMBDA,
    NOTE_MATCH_BY_ID,
    NOTE_METHOD,
    NOTE_RAISE,
    NOTE_SET,
    NOTE_SORTED,
    NOTE_SUPER,
    NOTE_TRY_EXCEPT,
    GlossaryEntry,
    MangaPanelSlide,
)
from engines.screenplay.lines import line

TRY_EXCEPT_ENTRY = GlossaryEntry(
    note_id=NOTE_TRY_EXCEPT,
    arc=ARC_INDEX_CH01,
    title=line(pt_br="try e except", en="try and except", ja="try と except"),
    summary=line(
        pt_br=(
            "O `try` tenta. Se der o erro escrito no `except`, o Python faz o que está lá e segue em frente. Um erro "
            "com outro nome continua parando o arquivo."
        ),
        en=(
            "`try` attempts. If the error written in the `except` happens, Python does what is there and goes on. An "
            "error with another name still stops the file."
        ),
        ja=(
            "`try` は試す。`except` に書いたエラーが出たら、そこに書いたことをして先へ進む。別の名前のエラーなら、"
            "ファイルは止まる。"
        ),
    ),
    key_syntax="try:\n    <try this>\nexcept <ErrorName>:\n    <do this instead>",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p1_try_except",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SHOCK,
            heading=line(pt_br="Uma ficha para tudo", en="One Card Stops It All", ja="1枚で全部が止まる"),
            caption=line(
                pt_br=(
                    "Uma ficha em branco trava a esteira, e as outras param atrás "
                    "dela. Uma só. Em produção, é sempre uma só."
                ),
                en=(
                    "One blank card jams the belt, and the rest stop behind it. "
                    "Just one. In production, it's always just one."
                ),
                ja="空っぽのカード1枚でベルトが止まり、後ろも全部止まる。たった1枚。本番では、いつも1枚。",
            ),
            alt=line(
                pt_br="Fichas passam numa esteira até uma ficha em branco travar tudo, com as luzes vermelhas acesas.",
                en="Cards ride a conveyor belt until a blank one jams it and every lamp turns red.",
                ja="ベルトの上をカードが進み、空っぽの1枚で止まって、ランプが全部赤くなる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p2_try_except",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br="A rede", en="The Net", ja="網を張る"),
            caption=line(
                pt_br=(
                    "O `try` é o trecho que pode cair. O `except` é a rede embaixo, com o nome do erro que ela segura."
                ),
                en=(
                    "`try` is the stretch that may fall. `except` is the net "
                    "below, with the name of the error it catches."
                ),
                ja="`try` は落ちるかもしれない場所。`except` は下の網。受け止めるエラーの名前がついている。",
            ),
            alt=line(
                pt_br="A gatinha pendura uma rede de segurança embaixo da esteira.",
                en="The kitten hangs a safety net under the conveyor belt.",
                ja="子ネコが、ベルトの下に安全の網を張っている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p3_try_except",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br="A esteira não para", en="The Belt Keeps Going", ja="ベルトは止まらない"),
            caption=line(
                pt_br=(
                    "A ficha cai na rede, e a próxima já está passando. Erro "
                    "com outro nome fura a rede. É de propósito."
                ),
                en=(
                    "The card falls into the net and the next one is already "
                    "passing. Another error tears through. On purpose."
                ),
                ja="カードは網に落ち、次はもう進んでいる。別の名前のエラーは網を抜ける。わざと、そうなっている。",
            ),
            alt=line(
                pt_br="A ficha em branco cai na rede, e a esteira continua andando com as outras.",
                en="The blank card drops into the net while the belt keeps moving with the others.",
                ja="空っぽのカードが網に落ち、ベルトは残りを乗せて動き続ける。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p4_try_except",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(pt_br="Rede se conta", en="Count the Net", ja="網の中を数える"),
            caption=line(
                pt_br="Alguém conta o que caiu. Rede sem contagem é tapete: a sujeira some, e a sala parece limpa.",
                en=(
                    "Somebody counts what fell. A net without a count is a rug: "
                    "the dirt vanishes and the room looks clean."
                ),
                ja="落ちたものを、だれかが数える。数えない網は、ただのじゅうたん。ごみが隠れて、きれいに見えるだけ。",
            ),
            alt=line(
                pt_br="A gatinha conta as fichas da rede com as bolinhas de um ábaco, sem esconder nenhuma.",
                en="The kitten counts the cards in the net with the beads of a counting frame, hiding none.",
                ja="子ネコが、網の中のカードを1枚も隠さず、そろばんの玉で数えている。",
            ),
        ),
    ),
)

GET_ENTRY = GlossaryEntry(
    note_id=NOTE_GET,
    arc=ARC_INDEX_CH01,
    title=line(pt_br=".get e None", en=".get and None", ja=".get と None"),
    summary=line(
        pt_br=(
            "O `.get` pede um campo que talvez não exista. Se existe, volta o que está nele. Se não existe, volta a "
            "reserva ou, sem reserva, `None`."
        ),
        en=(
            "`.get` asks for a field that may not exist. If it does, you get what's in it. If it doesn't, you get the "
            "reserve or, with no reserve, `None`."
        ),
        ja="`.get` は、ないかもしれない項目を頼む。あれば中身、なければ予備が返る。予備もなければ `None`。",
    ),
    key_syntax='<card>.get("<field>", <reserve>)',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p5_none_get",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(pt_br="O buraco", en="The Hole", ja="ぽっかり穴"),
            caption=line(
                pt_br=(
                    "Você pede a gaveta da lua com colchete, e ela não existe! O "
                    "Python cai no buraco gritando `KeyError`!"
                ),
                en=(
                    "You ask for the moon drawer with brackets and it isn't there! "
                    "Python falls in the hole yelling `KeyError`!"
                ),
                ja="角かっこで月の引き出しを頼んだら、ない！Pythonが `KeyError` とさけんで穴に落ちる！",
            ),
            alt=line(
                pt_br=(
                    "Num arquivo de gavetas há uma estrela e um buraco no lugar "
                    "da lua, e a gatinha cai pela metade nele."
                ),
                en="A cabinet has a star drawer and a hole where the moon should be, and the kitten falls halfway in.",
                ja="棚には星の引き出しと、月があるはずの場所の穴。子ネコが半分落ちている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p6_none_get",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br="Pedir com reserva", en="Ask with a Reserve", ja="予備つきで頼む"),
            caption=line(
                pt_br=(
                    "Com `.get`, você fala o que quer e já deixa uma caixinha de reserva! Assim ninguém volta sem nada!"
                ),
                en=(
                    "With `.get`, you say what you want and leave a spare box "
                    "right away! Nobody comes back with nothing!"
                ),
                ja="`.get` なら、ほしいものを言って、予備の箱も渡しておく！手ぶらで帰る人はいない！",
            ),
            alt=line(
                pt_br="No balcão, a gatinha entrega ao atendente um cartão de estrela e a sua caixa cinza de reserva.",
                en="At a counter, the kitten hands the clerk a star card together with its grey spare box.",
                ja="カウンターで、子ネコが星のカードと灰色の予備の箱を係のネコに渡している。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p7_none_get",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(pt_br="Tem gaveta", en="There Is a Drawer", ja="引き出しがある"),
            caption=line(
                pt_br=(
                    "A gaveta existe? Volta o que tá dentro, mesmo se for um "
                    "bilhete em branco! A reserva nem sai do balcão!"
                ),
                en=(
                    "The drawer exists? You get what's inside, even if it's a "
                    "blank note! The reserve stays on the counter!"
                ),
                ja="引き出しがある？じゃあ中身が返る。白紙のメモでもね！予備はカウンターに置いたまま！",
            ),
            alt=line(
                pt_br="O atendente entrega a estrela dourada da gaveta, e a caixa cinza fica no balcão, sem uso.",
                en=(
                    "The clerk hands over the golden star from the drawer, and "
                    "the grey box stays unused on the counter."
                ),
                ja="係のネコが引き出しの金の星を渡し、灰色の箱は使われずに残っている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p8_none_get",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br="Não tem gaveta", en="No Drawer", ja="引き出しがない"),
            caption=line(
                pt_br=(
                    "Não existe? Volta a reserva, e ninguém cai! Se você não deixou nenhuma, volta `None`: a mão vazia!"
                ),
                en=(
                    "It doesn't exist? You get the reserve and nobody falls! If "
                    "you left none, you get `None`: an empty hand!"
                ),
                ja="ない？予備が返って、だれも落ちない！予備を渡していなければ `None`、空っぽの手！",
            ),
            alt=line(
                pt_br="O atendente só encontra o buraco da lua e, com calma, entrega a caixa cinza. Ninguém cai.",
                en="The clerk finds only the moon's hole and calmly hands over the grey spare box. Nobody falls.",
                ja="係のネコは月の穴を見つけ、落ち着いて灰色の箱を渡す。だれも落ちない。",
            ),
        ),
    ),
)

SORTED_ENTRY = GlossaryEntry(
    note_id=NOTE_SORTED,
    arc=ARC_INDEX_CH01,
    title=line(pt_br="Ordenar com sorted", en="Sorting with sorted", ja="sortedで並べる"),
    summary=line(
        pt_br=(
            "O `sorted` devolve uma lista nova, do menor para o maior. Com `reverse=True`, do maior para o menor. A "
            "lista original fica como estava."
        ),
        en=(
            "`sorted` gives back a new list, from smallest to biggest. With `reverse=True`, biggest to smallest. The "
            "original list stays as it was."
        ),
        ja="`sorted` は小さい順の新しいリストを返す。`reverse=True` なら大きい順。もとのリストは変わらない。",
    ),
    key_syntax="sorted(<list>, reverse=True)",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p9_sort",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Tudo misturado",
                en="All Mixed Up",
                ja="ばらばら",
            ),
            caption=line(
                pt_br="Os pontos chegam na ordem em que as pessoas jogaram. Isso não é ranking. É uma fila.",
                en="Points arrive in the order people played. That isn't a ranking. It's a line.",
                ja="点は、遊んだ順に届く。それはランキングではない。ただの列。",
            ),
            alt=line(
                pt_br="Colunas coloridas de alturas diferentes estão fora de ordem diante da gatinha.",
                en="Coloured columns of different heights stand out of order in front of the kitten.",
                ja="高さのちがう色つきの柱が、ばらばらに並んでいる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p10_sort",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="O menor na frente",
                en="Smallest in Front",
                ja="小さい順",
            ),
            caption=line(
                pt_br="O `sorted` põe em ordem. Do menor para o maior. A coroa ia parar em quem fez menos pontos.",
                en="`sorted` puts them in order. Smallest to biggest. The crown would land on the lowest score.",
                ja="`sorted` は順番に並べる。小さい順に。このままだと、王冠は最下位に。",
            ),
            alt=line(
                pt_br=(
                    "As colunas formam uma escada do menor para o maior, e a gatinha segura uma coroa sobre a menor."
                ),
                en=(
                    "The columns form a staircase from shortest to tallest, and "
                    "the kitten holds a crown over the shortest."
                ),
                ja="柱が低い順に並び、子ネコがいちばん低い柱に王冠をのせようとしている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p11_sort",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="A alavanca",
                en="The Lever",
                ja="レバー",
            ),
            caption=line(
                pt_br="`reverse=True` é a alavanca. A mesma fila, virada. O maior vai para o começo.",
                en="`reverse=True` is the lever. The same line, turned around. The biggest goes first.",
                ja="`reverse=True` がレバー。同じ列が、逆になる。いちばん大きい数が先頭へ。",
            ),
            alt=line(
                pt_br="A gatinha puxa uma alavanca, e a escada vira: agora a coluna mais alta vem primeiro.",
                en="The kitten pulls a lever and the staircase turns around: the tallest column now comes first.",
                ja="子ネコがレバーを引くと、階段が逆になり、いちばん高い柱が先頭に来る。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p12_sort",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SHOCK,
            heading=line(
                pt_br="De quem é?",
                en="Whose Is It?",
                ja="だれの点？",
            ),
            caption=line(
                pt_br="A coroa está no lugar certo. Só que a lista tem números, e número não diz de quem é.",
                en=(
                    "The crown is in the right place. But the list has only "
                    "numbers, and a number doesn't say whose it is."
                ),
                ja="王冠の場所は正しい。でも、リストにあるのは数だけ。だれの点かは、わからない。",
            ),
            alt=line(
                pt_br="A coroa está na coluna mais alta, e um grupo de gatinhos olha sem saber de quem é cada coluna.",
                en="The crown sits on the tallest column while a group of kittens wonders whose column is whose.",
                ja="いちばん高い柱に王冠。でも子ネコたちは、どれがだれの柱かわからない。",
            ),
        ),
    ),
)

LAMBDA_ENTRY = GlossaryEntry(
    note_id=NOTE_LAMBDA,
    arc=ARC_INDEX_CH01,
    title=line(pt_br="A função lambda", en="The lambda Function", ja="lambda関数"),
    summary=line(
        pt_br=(
            "A `lambda` é uma função curta e sem nome. No `key` do `sorted`, ela recebe uma ficha e devolve o campo "
            "que vale na comparação. Em empate, a ordem de chegada fica."
        ),
        en=(
            "A `lambda` is a short function with no name. In the `key` of `sorted`, it takes a card and gives back "
            "the field that counts. In a tie, the order of arrival stays."
        ),
        ja=(
            "`lambda` は名前のない短い関数。`sorted` の `key` では、カードを受け取り、比べる項目を返す。"
            "同点なら、来た順のまま。"
        ),
    ),
    key_syntax='sorted(<list>, key=lambda <card>: <card>["<field>"])',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p13_lambda",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Fichas com pernas",
                en="Cards with Legs",
                ja="足のあるカード",
            ),
            caption=line(
                pt_br=(
                    "Agora é a ficha inteira que entra na fila! Com retrato, estrelas, tudo! Por onde o Python compara?"
                ),
                en="Now the whole card gets in line! Portrait, stars, everything! Which part should Python compare?",
                ja="今度はカードまるごと並ぶ！顔も星も全部！Pythonはどこを比べるの？",
            ),
            alt=line(
                pt_br="Quatro fichas com pernas esperam fora de ordem: uma tem 1 estrela, duas têm 3 e uma tem 5.",
                en="Four cards with legs wait out of order: one has 1 star, two have 3 and one has 5.",
                ja="足のあるカードが4枚。星は1つ、3つ、3つ、5つで、まだ順番になっていない。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p14_lambda",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="A janelinha",
                en="The Little Window",
                ja="小さな窓",
            ),
            caption=line(
                pt_br="A `lambda` é uma janelinha de papelão! Entra a ficha, aparece só um campo! Nem nome ela tem!",
                en=(
                    "A `lambda` is a little cardboard window! A card goes in, one "
                    "field shows! It doesn't even have a name!"
                ),
                ja="`lambda` は段ボールの小窓！カードを入れると、見えるのは1か所だけ！名前もないの！",
            ),
            alt=line(
                pt_br="A gatinha põe uma moldura de papelão na frente da ficha, e só as estrelas aparecem na janela.",
                en="The kitten holds a cardboard frame over a card, and only the stars show through its window.",
                ja="子ネコが段ボールの枠をカードに当てると、窓から星だけが見える。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p15_lambda",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="A ficha vai junto",
                en="The Whole Card Moves",
                ja="カードごと動く",
            ),
            caption=line(
                pt_br="Ele compara as estrelas, mas quem anda é a ficha inteira! Cada um leva o próprio retrato!",
                en="It compares the stars, but the whole card does the walking! Everyone keeps their own portrait!",
                ja="比べるのは星、でも歩くのはカードまるごと！顔もちゃんとついてくる！",
            ),
            alt=line(
                pt_br=(
                    "As fichas agora estão em ordem de estrelas, da que tem 5 "
                    "até a que tem 1, cada uma com o seu retrato."
                ),
                en="The cards now stand in order of stars, from 5 down to 1, each with its own portrait.",
                ja="カードが星の多い順、5つから1つへ並んだ。顔はそれぞれのまま。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p16_lambda",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="E no empate?",
                en="What About a Tie?",
                ja="同点のときは？",
            ),
            caption=line(
                pt_br="Empatou? O Python não inventa! Quem já estava na frente continua na frente!",
                en="A tie? Python doesn't make things up! Whoever was ahead stays ahead!",
                ja="同点？Pythonは勝手に決めない！前にいた人が、前のまま！",
            ),
            alt=line(
                pt_br="A ficha vermelha e a azul têm 3 estrelas, e a vermelha continua na frente, como antes.",
                en="The red and blue cards both have 3 stars, and the red one stays ahead, as before.",
                ja="赤と青のカードは同じ3つ星。前と同じで、赤が先のまま。",
            ),
        ),
    ),
)

COMPREHENSION_ENTRY = GlossaryEntry(
    note_id=NOTE_COMPREHENSION,
    arc=ARC_INDEX_CH01,
    title=line(pt_br="Lista em uma linha", en="One-line List", ja="1行で作るリスト"),
    summary=line(
        pt_br=(
            "A comprehension monta uma lista nova com um `for` dentro de colchetes: o que eu quero, e de onde "
            "vem. A ordem fica, e a lista original não muda."
        ),
        en=(
            "A comprehension builds a new list with a `for` inside brackets: what I want, and where it comes "
            "from. The order stays, and the original list doesn't change."
        ),
        ja=(
            "「内包表記」は、角かっこの中の `for` で新しいリストを作る。ほしいものと、その出どころを書く。"
            "順番はそのまま、もとのリストも変わらない。"
        ),
    ),
    key_syntax='[<item>["<field>"] for <item> in <list>]',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p17_comprehension",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="O saco inteiro",
                en="The Whole Sack",
                ja="袋まるごと",
            ),
            caption=line(
                pt_br="A Íris pediu os ids, e a gente ia subir a escada com todas as fichas! Inteiras! Nas costas!",
                en=(
                    "Íris asked for the ids, and we were about to climb the stairs with every card! Whole! "
                    "On our backs!"
                ),
                ja="イリスが頼んだのは `id` だけ！なのに、カードを全部かついで階段をのぼるところだった！",
            ),
            alt=line(
                pt_br="A gatinha arrasta escada acima um saco enorme, cheio de fichas com etiquetas coloridas.",
                en="The kitten drags a huge sack full of cards with coloured tags up a staircase.",
                ja="子ネコが、色つきの名札がついたカードでいっぱいの大きな袋を、階段の上へ引っぱっている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p18_comprehension",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Só a etiqueta",
                en="Just the Tag",
                ja="名札だけ",
            ),
            caption=line(
                pt_br=(
                    '`player["id"]` é o que eu quero de cada uma! A etiqueta sai copiada, e a ficha continua inteira!'
                ),
                en='`player["id"]` is what I want from each one! The tag comes out copied, and the card stays whole!',
                ja='`player["id"]` が、1枚ごとにほしいもの！名札はコピー、カードはもとのまま！',
            ),
            alt=line(
                pt_br=(
                    "A gatinha põe uma ficha numa máquina: uma cópia da etiqueta rosa cai na bandeja, e a ficha sai "
                    "inteira."
                ),
                en=(
                    "The kitten feeds a card into a machine: a copy of the pink tag drops on a tray and the card rolls "
                    "out whole."
                ),
                ja="子ネコがカードを機械に入れると、ピンクの名札のコピーが皿に落ち、カードはそのまま出てくる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p19_comprehension",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Uma por uma, sozinha",
                en="One by One, by Itself",
                ja="1枚ずつ、自動で",
            ),
            caption=line(
                pt_br="`for player in players` é a esteira! Passa todo mundo, e a bandeja enche na mesma ordem!",
                en="`for player in players` is the belt! Everyone goes through, and the tray fills in the same order!",
                ja="`for player in players` がベルトコンベア！全員が通って、皿には同じ順番でたまる！",
            ),
            alt=line(
                pt_br=(
                    "Três fichas passam pela máquina numa esteira, e a bandeja tem três etiquetas: azul, "
                    "rosa e amarela, "
                    "na mesma ordem."
                ),
                en=(
                    "Three cards go through the machine on a belt, and the tray holds three tags: blue, pink "
                    "and yellow, "
                    "in the same order."
                ),
                ja="3枚のカードがベルトで機械を通り、皿には青、ピンク、黄色の名札が同じ順番で並ぶ。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p20_comprehension",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="Entrega leve",
                en="A Light Delivery",
                ja="身軽なお届け",
            ),
            caption=line(
                pt_br="Os colchetes são a bandeja! Uma linha, uma lista pronta! O saco fica em paz!",
                en="The brackets are the tray! One line, one finished list! The sack rests in peace!",
                ja="角かっこがお皿！1行で、リストのできあがり！袋はゆっくりお休み！",
            ),
            alt=line(
                pt_br=(
                    "A gatinha entrega a bandeja de etiquetas a uma gata de óculos e cardigã mostarda, que aprova. O "
                    "saco ficou atrás."
                ),
                en=(
                    "The kitten hands the tray of tags to a cat in glasses and a mustard cardigan, who approves. The "
                    "sack stays behind."
                ),
                ja=(
                    "子ネコが名札の皿を、めがねとからし色のカーディガンのネコに渡し、うなずいてもらう。"
                    "袋は後ろに残っている。"
                ),
            ),
        ),
    ),
)

SET_ENTRY = GlossaryEntry(
    note_id=NOTE_SET,
    arc=ARC_INDEX_CH01,
    title=line(pt_br="Sem repetidos com set", en="No Repeats with set", ja="setで重複なし"),
    summary=line(
        pt_br=(
            "O `set` guarda cada valor uma vez só. Ele não lembra a ordem nem quantas vezes o valor apareceu. "
            "Para mostrar em ordem, use `sorted`."
        ),
        en=(
            "A `set` keeps each value only once. It doesn't remember the order, or how many times a value "
            "appeared. To show them in order, use `sorted`."
        ),
        ja="`set` は、同じ値を1回だけ持つ。順番も、何回あったかも覚えていない。順番に見せたいときは `sorted` を使う。",
    ),
    key_syntax="set(<list>)",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p21_set",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Dois de cada",
                en="Two of Each",
                ja="2つずつ",
            ),
            caption=line(
                pt_br="Quem jogou duas vezes veio duas vezes. A lista aceita. A Íris, não.",
                en="Whoever played twice came twice. The list accepts that. Íris doesn't.",
                ja="2回遊んだ人は、2回来る。リストは受け取る。イリスは受け取らない。",
            ),
            alt=line(
                pt_br="Uma bandeja tem duas estrelas, duas bolas e dois triângulos diante da gatinha.",
                en="A tray holds two stars, two circles and two triangles in front of the kitten.",
                ja="子ネコの前の皿に、星が2つ、丸が2つ、三角が2つある。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p22_set",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Um furo por formato",
                en="One Hole per Shape",
                ja="形ごとに穴は1つ",
            ),
            caption=line(
                pt_br="O `set` é esta caixa. Cada formato tem um furo só.",
                en="`set` is this box. Each shape has only one hole.",
                ja="`set` はこの箱。1つの形に、穴は1つだけ。",
            ),
            alt=line(
                pt_br="A gatinha olha uma caixa amarela com três furos: um de estrela, um redondo e um de triângulo.",
                en="The kitten looks at a yellow box with three holes: a star, a circle and a triangle.",
                ja="子ネコが、星、丸、三角の穴が1つずつある黄色い箱を見ている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p23_set",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="O segundo volta",
                en="The Second Bounces",
                ja="2つ目は戻る",
            ),
            caption=line(
                pt_br="O repetido bate e volta. Dentro fica um de cada, sem ordem. Ele não sabe quem chegou antes.",
                en="The repeat bounces off. Inside there is one of each, in no order. It doesn't know who came first.",
                ja="同じものは、はね返る。中には1つずつ、順番なし。だれが先に来たかは、知らない。",
            ),
            alt=line(
                pt_br="Dentro da caixa há um triângulo, uma estrela e uma bola. As peças repetidas quicam para fora.",
                en="Inside the box there are a triangle, a star and a circle. The repeated pieces bounce away.",
                ja="箱の中には三角、星、丸が1つずつ。同じ形の2つ目は外へはね返っている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p24_set",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="Pode passar",
                en="You May Pass",
                ja="お通りください",
            ),
            caption=line(
                pt_br="Uma vez cada. A porta abre. Se alguém pedir ordem, aí você chama o `sorted`.",
                en="Once each. The gate opens. If someone asks for order, then you call `sorted`.",
                ja="一人一回。扉が開く。順番がほしいと言われたら、そこで `sorted` を呼ぶ。",
            ),
            alt=line(
                pt_br="A gata de cardigã mostarda abre o portão, e a gatinha passa carregando a caixa.",
                en="The cat in the mustard cardigan opens the gate and the kitten walks through with the box.",
                ja="からし色のカーディガンのネコが扉を開け、子ネコが箱を持って通る。",
            ),
        ),
    ),
)

COUNT_GROUP_ENTRY = GlossaryEntry(
    note_id=NOTE_COUNT_GROUP,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Contar por grupo",
        en="Count by Group",
        ja="グループごとに数える",
    ),
    summary=line(
        pt_br=(
            "Um dicionário guarda um contador por nome. Nome novo ganha um contador em zero. "
            "Depois, soma 1 toda vez que o nome aparece."
        ),
        en=(
            "A dictionary keeps one counter per name. A new name gets a counter at zero. "
            "Then add 1 every time the name appears."
        ),
        ja="辞書に、名前ごとのカウンターを入れる。新しい名前は0から。名前が出るたびに1を足す。",
    ),
    key_syntax="if <key> not in <dict>:",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p25_count_group",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Um mapa e um saco de grãos",
                en="A Map and a Bag of Beans",
                ja="地図と、豆の袋",
            ),
            caption=line(
                pt_br="Cada grão é um jogador! E cada um mora num lugar! Quantos tem em cada ilha?",
                en="Each bean is a player! And each one lives somewhere! How many are on each island?",
                ja="豆1つが、プレイヤー1人！みんな、どこかに住んでる！島ごとに何人いる？",
            ),
            alt=line(
                pt_br="A gatinha olha um mapa de ilhas aberto no corredor, ao lado de um saco de grãos de café.",
                en="The kitten looks at a map of islands on the corridor floor, next to a bag of coffee beans.",
                ja="子ネコが、廊下に広げた島の地図を見ている。となりにコーヒー豆の袋。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p26_count_group",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Ilha nova, contador novo",
                en="New Island, New Counter",
                ja="新しい島には、新しいカウンター",
            ),
            caption=line(
                pt_br="Primeiro grão dessa ilha! Ainda não tem contador! Corre, cria um! Aí entra o primeiro!",
                en="First bean on this island! No counter yet! Run, make one! Then the first one goes in!",
                ja="この島の最初の豆！カウンターがまだない！急いで作る！そこに1つ目を入れる！",
            ),
            alt=line(
                pt_br="Um grão cai numa ilha, e a gatinha corre trazendo um contador novo com uma conta rosa.",
                en="A bean lands on an island, and the kitten runs in with a new counter holding one pink bead.",
                ja="豆が島に落ち、子ネコが玉1つの新しいカウンターを持って走ってくる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p27_count_group",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="Já tem? Só soma",
                en="Already There? Just Add",
                ja="もうある？足すだけ",
            ),
            caption=line(
                pt_br="Mais um na mesma ilha! Contador já tem! É só empurrar mais uma conta!",
                en="One more on the same island! The counter is there! Just slide one more bead!",
                ja="同じ島にもう1つ！カウンターはもうある！玉を1つ動かすだけ！",
            ),
            alt=line(
                pt_br="Outro grão cai na mesma ilha, e a gatinha empurra a segunda conta no mesmo contador.",
                en="Another bean lands on the same island, and the kitten slides a second bead on the same counter.",
                ja="同じ島に2つ目の豆。子ネコが、同じカウンターの2つ目の玉を動かす。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p28_count_group",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Um total por ilha",
                en="One Total per Island",
                ja="島ごとの合計",
            ),
            caption=line(
                pt_br="Um dicionário! A ilha é a chave, e o total é o valor! Agora dá pra comparar!",
                en="A dictionary! The island is the key, and the total is the value! Now we can compare!",
                ja="これが辞書！島がキーで、合計が値！これで比べられる！",
            ),
            alt=line(
                pt_br="Três contadores lado a lado, um para cada ilha, com uma, duas e uma conta.",
                en="Three counters side by side, one for each island, with one, two and one bead.",
                ja="3つの島に、カウンターが1つずつ。玉は1つ、2つ、1つ。",
            ),
        ),
    ),
)

MATCH_BY_ID_ENTRY = GlossaryEntry(
    note_id=NOTE_MATCH_BY_ID,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Cruzar por id",
        en="Match by id",
        ja="idで照合する",
    ),
    summary=line(
        pt_br=(
            "Para cruzar duas listas, pegue cada id de uma e pergunte com `in` se ele está na outra. "
            "Quem não tem par também conta uma história."
        ),
        en=(
            "To cross two lists, take each id from one and ask with `in` whether it is in the other. "
            "Those with no match tell a story too."
        ),
        ja="2つのリストを照合するには、片方の `id` を1つずつ `in` でもう片方に聞く。相手がいないことも手がかり。",
    ),
    key_syntax="<id> in <list>",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p29_match_by_id",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Dois quadros",
                en="Two Boards",
                ja="2つのボード",
            ),
            caption=line(
                pt_br="De um lado, quem mora. Do outro, quem jogou. A etiqueta é a mesma nos dois.",
                en="On one side, who lives there. On the other, who played. The tag is the same on both.",
                ja="片方は、住んでいる人。もう片方は、遊んだ人。名札は、どちらも同じ。",
            ),
            alt=line(
                pt_br="Um quadro tem quatro cartões de ilha com símbolos. O outro tem três ingressos com símbolos.",
                en="One board has four island cards with symbols. The other has three tickets with symbols.",
                ja="一方のボードに記号つきの島のカードが4枚、もう一方に記号つきのチケットが3枚。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p30_match_by_id",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="Um fio por par",
                en="One Thread per Pair",
                ja="ペアごとに糸を1本",
            ),
            caption=line(
                pt_br="Pega uma etiqueta. Procura a mesma do outro lado. Achou, liga. É o `in`.",
                en="Take one tag. Look for the same one on the other side. Found it, tie it. That's `in`.",
                ja="名札を1つ取る。反対側で同じものを探す。あれば結ぶ。これが `in`。",
            ),
            alt=line(
                pt_br="A gatinha liga com fio rosa os cartões e os ingressos que têm o mesmo símbolo.",
                en="The kitten ties pink thread between cards and tickets with the same symbol.",
                ja="子ネコが、同じ記号のカードとチケットをピンクの糸で結んでいる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p31_match_by_id",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SHOCK,
            heading=line(
                pt_br="O fio solto",
                en="The Loose Thread",
                ja="ほどけた糸",
            ),
            caption=line(
                pt_br="O quadrado verde não está do outro lado. O fio fica solto. Não corta.",
                en="The green square isn't on the other side. Its thread hangs loose. Don't cut it.",
                ja="緑の四角は、反対側にいない。糸が余る。切らないで。",
            ),
            alt=line(
                pt_br="O cartão do quadrado verde não tem par, e o fio dele fica solto no ar. Há uma interrogação.",
                en="The green square card has no match and its thread hangs in the air. There is a question mark.",
                ja="緑の四角のカードには相手がなく、糸が宙に浮いている。疑問符がある。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p32_match_by_id",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Duas pilhas",
                en="Two Piles",
                ja="2つの山",
            ),
            caption=line(
                pt_br="Quem tem par, numa pilha. Quem não tem, na outra. As duas ficam na mesa.",
                en="Those with a match in one pile. Those without, in the other. Both stay on the table.",
                ja="相手がいる人の山。いない人の山。どちらも、机に残す。",
            ),
            alt=line(
                pt_br="Os pares ligados formam uma pilha com um visto. O cartão sem par fica em outra, com um xis.",
                en="The tied pairs make one pile with a check mark. The card with no match is in another, with an X.",
                ja="結ばれたペアの山には丸の印。相手のないカードは別の山で、バツ印。",
            ),
        ),
    ),
)

IMPORT_ENTRY = GlossaryEntry(
    note_id=NOTE_IMPORT,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Trazer de outro arquivo",
        en="Bring It from Another File",
        ja="別のファイルから持ってくる",
    ),
    summary=line(
        pt_br=(
            "`from arquivo import funcao` usa uma função que mora em outro arquivo. "
            "Ela existe num lugar só: consertou lá, consertou para todos."
        ),
        en=(
            "`from file import function` uses a function that lives in another file. "
            "It exists in one place: fix it there and it's fixed for all."
        ),
        ja="`from file import function` で、別のファイルの関数を使う。置き場所は1つだけ。そこを直せば、全員分が直る。",
    ),
    key_syntax="from <file> import <function>",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p33_import",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SHOCK,
            heading=line(
                pt_br="A cópia",
                en="The Copy",
                ja="コピー",
            ),
            caption=line(
                pt_br="Copiou a máquina. A rachadura foi junto. Agora são cinco rachaduras.",
                en="You copied the machine. The crack came along. Now there are five cracks.",
                ja="機械をコピーした。ひびも一緒に。これで、ひびは5つ。",
            ),
            alt=line(
                pt_br="A gatinha usa uma copiadora rachada, e quatro máquinas iguais aparecem com a mesma rachadura.",
                en="The kitten uses a cracked copier, and four identical machines appear with the same crack.",
                ja="子ネコがひびの入ったコピー機を使うと、同じひびのある機械が4台出てくる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p34_import",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O conserto",
                en="The Repair",
                ja="修理",
            ),
            caption=line(
                pt_br="Consertou uma. As outras continuam quebradas, e ninguém lembra que elas existem.",
                en="You fixed one. The others are still broken, and nobody remembers they exist.",
                ja="1台は直した。ほかは壊れたまま。あることさえ、だれも覚えていない。",
            ),
            alt=line(
                pt_br=("A gatinha conserta uma máquina com ferramentas. As cópias rachadas juntam poeira."),
                en="The kitten repairs one machine with tools while the cracked copies gather dust on shelves.",
                ja="子ネコが1台を工具で直す。棚の上では、ひびの入ったコピーがほこりをかぶっている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p35_import",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Uma só, dois cabos",
                en="Just One, Two Cables",
                ja="1台と、2本のケーブル",
            ),
            caption=line(
                pt_br="Uma máquina. Cada mesa puxa um cabo até ela. O `import` é o cabo.",
                en="One machine. Each desk runs a cable to it. `import` is the cable.",
                ja="機械は1台。どの机からも、ケーブルでつなぐ。`import` は、このケーブル。",
            ),
            alt=line(
                pt_br="Duas mesas com computador estão ligadas por cabos à mesma máquina, que tem uma rachadura.",
                en="Two desks with computers are wired to the same machine, which has a crack.",
                ja="2つの机のパソコンが、ひびのある1台の機械にケーブルでつながっている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p36_import",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="Um conserto, todo mundo",
                en="One Repair, Everyone",
                ja="直すのは1回、全員分",
            ),
            caption=line(
                pt_br="Consertou ali, acendeu nas duas mesas. E a caneca fica em cima do botão de copiar.",
                en="Fixed it there, and both desks lit up. And the mug stays on the copy button.",
                ja="そこを直せば、両方の机が光る。マグカップは、コピーのボタンの上。",
            ),
            alt=line(
                pt_br="A máquina está inteira, com uma caneca em cima, e as duas telas ligadas a ela ficam verdes.",
                en="The machine is whole, with a mug on top, and both screens wired to it turn green.",
                ja="直った機械の上にマグカップ。つながった2つの画面が緑に光っている。",
            ),
        ),
    ),
)

DATES_ENTRY = GlossaryEntry(
    note_id=NOTE_DATES,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Perguntar a hora à data",
        en="Ask a Date for the Hour",
        ja="日付に時間を聞く",
    ),
    summary=line(
        pt_br=(
            "Data em arquivo é texto. `datetime.fromisoformat` a transforma em data. "
            "Depois, `.hour` lê a hora, sem parênteses."
        ),
        en=(
            "A date in a file is text. `datetime.fromisoformat` turns it into a date. "
            "Then `.hour` reads the hour, no parentheses."
        ),
        ja=(
            "ファイルの日付は文字。`datetime.fromisoformat` で日付に変える。"
            "あとは `.hour` で時間を読む。丸かっこはなし。"
        ),
    ),
    key_syntax="<date>.hour",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p37_dates",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Data congelada",
                en="Frozen Date",
                ja="こおった日付",
            ),
            caption=line(
                pt_br="Parece data. É um bloco de letras. Você bate, e ela não responde.",
                en="It looks like a date. It's a block of letters. You knock, and it doesn't answer.",
                ja="日付に見える。でも、文字のかたまり。たたいても、答えない。",
            ),
            alt=line(
                pt_br="A gatinha bate num bloco de gelo com um calendário e um relógio presos dentro.",
                en="The kitten knocks on a block of ice with a calendar and a clock stuck inside.",
                ja="カレンダーと時計が閉じこめられた氷を、子ネコがたたいている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p38_dates",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O gelo abre",
                en="The Ice Opens",
                ja="氷がわれる",
            ),
            caption=line(
                pt_br="`datetime.fromisoformat` derrete o gelo. Sobram as partes: o dia, a hora, os minutos.",
                en="`datetime.fromisoformat` melts the ice. The parts are left: the day, the hour, the minutes.",
                ja="`datetime.fromisoformat` で氷がとける。残るのは部品。日、時、分。",
            ),
            alt=line(
                pt_br=("O gelo se abre em três partes: calendário, relógio do ponteiro curto e relógio do longo."),
                en=("The ice opens into three parts: a calendar, a short-hand dial and a long-hand dial."),
                ja="氷がわれて3つの部品に。カレンダー、短い針だけの時計、長い針だけの時計。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p39_dates",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="Só a hora",
                en="Only the Hour",
                ja="「時」だけ",
            ),
            caption=line(
                pt_br="Um ponto, e o nome da parte. `.hour` tira só o ponteiro curto. O resto fica onde estava.",
                en="A dot, and the name of the part. `.hour` takes only the short hand. The rest stays.",
                ja="点と、部品の名前。`.hour` は短い針だけを取る。残りは、そのまま。",
            ),
            alt=line(
                pt_br="A gatinha levanta o relógio do ponteiro curto. O calendário e o outro relógio ficam na mesa.",
                en="The kitten lifts the short-hand dial. The calendar and the other dial stay on the table.",
                ja="子ネコが短い針の時計を持ち上げる。カレンダーともう一つの時計は机に残る。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p40_dates",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Cada ficha, a sua hora",
                en="Each Card, Its Hour",
                ja="カードごとの時間",
            ),
            caption=line(
                pt_br="Agora cada ficha responde. Pergunta pra todas. Às vezes a resposta se repete demais.",
                en="Now each card answers. Ask all of them. Sometimes the same answer comes up too often.",
                ja="これで、どのカードも答える。全員に聞いて。同じ答えが、多すぎることもある。",
            ),
            alt=line(
                pt_br="Quatro fichas em fila mostram relógios só com o ponteiro curto, cada um numa direção.",
                en="Four cards in a row show dials with only the short hand, each pointing a different way.",
                ja="4枚のカードに、短い針だけの時計。針の向きは、どれも違う。",
            ),
        ),
    ),
)

CSV_ENTRY = GlossaryEntry(
    note_id=NOTE_CSV,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Ler um arquivo CSV",
        en="Read a CSV File",
        ja="CSVファイルを読む",
    ),
    summary=line(
        pt_br=(
            "`csv.reader` separa as colunas de um arquivo e respeita as aspas: a vírgula dentro do nome não corta nada."
        ),
        en="`csv.reader` splits a file into columns and respects the quotes: a comma inside a name cuts nothing.",
        ja="`csv.reader` は、ファイルを列に分ける。引用符の中のコンマでは切らない。",
    ),
    key_syntax="csv.reader(<file>)",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p41_csv",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O Rei na fita",
                en="The King on the Ribbon",
                ja="リボンの上の王さま",
            ),
            caption=line(
                pt_br="A fita tem um gancho em cada vírgula. O Rei tem um no nome. Por isso veio embrulhado.",
                en="The ribbon has a hook at each comma. The King has one in his name. So he came wrapped.",
                ja="リボンには、コンマごとにかぎ。王さまの名前にも1つ。だから、包まれて届いた。",
            ),
            alt=line(
                pt_br="Um gato rei sentado numa fita de papel com ganchos, dentro de uma bolha transparente.",
                en="A king cat sits on a paper ribbon with hooks, inside a clear bubble.",
                ja="かぎのついた紙のリボンの上、透明な泡の中に王さまネコが座っている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p42_csv",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SHOCK,
            heading=line(
                pt_br="A tesoura",
                en="The Scissors",
                ja="はさみ",
            ),
            caption=line(
                pt_br="`split` corta em todo gancho. Não olha a bolha. Não olha o Rei.",
                en="`split` cuts at every hook. It doesn't look at the bubble. Or at the King.",
                ja="`split` は、かぎを全部切る。泡も、王さまも、見ていない。",
            ),
            alt=line(
                pt_br="A gatinha corta a fita em todos os ganchos, e o corte atravessa a bolha e o rei.",
                en="The kitten cuts the ribbon at every hook, and the cut goes through the bubble and the king.",
                ja="子ネコがかぎを全部切り、泡と王さままで切れてしまう。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p43_csv",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SHOCK,
            heading=line(
                pt_br="Duas metades",
                en="Two Halves",
                ja="半分と半分",
            ),
            caption=line(
                pt_br="Metade virou nome. A outra metade virou país. Ninguém mora em `o Breve`.",
                en="One half became a name. The other became a country. Nobody lives in `o Breve`.",
                ja="半分は名前に。もう半分は国になった。`o Breve` に住む人はいない。",
            ),
            alt=line(
                pt_br="As duas metades do rei estão em ilhas separadas, e a gatinha leva as patas à boca.",
                en="The king's two halves are on separate islands, and the kitten covers her mouth.",
                ja="王さまの半分ずつが別々の島にいて、子ネコが口をおさえている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p44_csv",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="O cortador com olho",
                en="The Cutter with an Eye",
                ja="目のあるカッター",
            ),
            caption=line(
                pt_br="`csv.reader` enxerga as aspas e pula por cima. O Rei passa inteiro. Uma coluna só.",
                en="`csv.reader` sees the quotes and hops over. The King goes through whole. One single column.",
                ja="`csv.reader` は引用符を見て、とび越える。王さまは切れない。列は1つ。",
            ),
            alt=line(
                pt_br="Um cortador redondo com um olho salta por cima da bolha, e o rei fica inteiro.",
                en="A round cutter with an eye hops over the bubble, and the king stays whole.",
                ja="目のついた丸いカッターが泡をとび越え、王さまは切れていない。",
            ),
        ),
    ),
)

JSON_ENTRY = GlossaryEntry(
    note_id=NOTE_JSON,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Abrir um texto JSON",
        en="Open a JSON Text",
        ja="JSONの文字を開く",
    ),
    summary=line(
        pt_br="`json.loads` lê um texto e monta listas e dicionários. Depois, cada gaveta abre pela etiqueta.",
        en="`json.loads` reads a text and builds lists and dictionaries. Then each drawer opens by its label.",
        ja="`json.loads` は文字を読んで、リストと辞書を作る。あとは、ラベルで引き出しを開ける。",
    ),
    key_syntax="json.loads(<text>)",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p45_json",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="A carta do servidor",
                en="The Server's Letter",
                ja="サーバーからの手紙",
            ),
            caption=line(
                pt_br="O registro chega dobrado. É texto. Passa em qualquer porta.",
                en="The log arrives folded. It's text. It fits through any door.",
                ja="記録は、たたまれて届く。文字だから、どのドアも通れる。",
            ),
            alt=line(
                pt_br=("Um gato cinza entrega à gatinha um envelope selado com uma engrenagem, em frente ao elevador."),
                en="A gray cat hands the kitten an envelope sealed with a gear, in front of the elevator.",
                ja="エレベーターの前で、灰色のネコが歯車の印のついた封筒を子ネコに渡す。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p46_json",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Abriu, virou armário",
                en="Open It: a Cabinet",
                ja="開けば、棚になる",
            ),
            caption=line(
                pt_br="`json.loads` desdobra. Lá dentro: listas e gavetas com etiqueta. Você já conhece as duas.",
                en="`json.loads` unfolds it. Inside: lists and labelled drawers. You already know both.",
                ja="`json.loads` で開く。中身は、リストと、ラベルつきの引き出し。どちらも、もう知っている。",
            ),
            alt=line(
                pt_br="O papel se desdobra num armário de gavetas com desenhos, com listas presas dos lados.",
                en="The paper unfolds into a cabinet of drawers with pictures, with lists on both sides.",
                ja="紙が開いて、絵のついた引き出しの棚になる。両側にはリスト。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p47_json",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="Uma gaveta",
                en="One Drawer",
                ja="引き出しを1つ",
            ),
            caption=line(
                pt_br='Pelo nome da etiqueta: `card["days"]`. Sai só aquela. As outras nem percebem.',
                en='By the name on the label: `card["days"]`. Only that one comes out. The others don\'t notice.',
                ja='ラベルの名前で：`card["days"]`。出るのは、それだけ。ほかは、そのまま。',
            ),
            alt=line(
                pt_br="A gatinha puxa uma única gaveta do armário, a que tem o desenho de uma pasta.",
                en="The kitten pulls a single drawer out of the cabinet, the one with a folder on it.",
                ja="子ネコが、フォルダーの絵のついた引き出しを1つだけ引き出す。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p48_json",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Um por um",
                en="One by One",
                ja="1つずつ",
            ),
            caption=line(
                pt_br="Se dentro tem uma lista, o `for` lê item por item. Igual a sempre.",
                en="If there's a list inside, the `for` reads it item by item. Same as always.",
                ja="中がリストなら、`for` で1つずつ読む。いつもと同じ。",
            ),
            alt=line(
                pt_br="A gatinha lê, item por item, a lista que estava na gaveta aberta.",
                en="The kitten reads, item by item, the list that was in the open drawer.",
                ja="子ネコが、引き出しに入っていたリストを1つずつ読んでいる。",
            ),
        ),
    ),
)

CLASS_ENTRY = GlossaryEntry(
    note_id=NOTE_CLASS,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Criar uma classe",
        en="Make a Class",
        ja="クラスを作る",
    ),
    summary=line(
        pt_br=(
            "`class` é o molde de uma ficha. "
            "O `__init__` roda quando a ficha nasce e guarda nela os dados, com `self.`."
        ),
        en=(
            "`class` is the mould of a card. "
            "`__init__` runs when the card is born and keeps its data in it, with `self.`."
        ),
        ja="`class` はカードの型。`__init__` はカードが生まれるときに動き、`self.` でデータをしまう。",
    ),
    key_syntax="class <Name>:",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p49_class",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Quatro fitas",
                en="Four Ribbons",
                ja="4本のリボン",
            ),
            caption=line(
                pt_br="Nomes, níveis, países, datas! Uma fita escorrega, e todo mundo ganha a ilha do vizinho!",
                en="Names, levels, countries, dates! One ribbon slips, and everyone gets their neighbor's island!",
                ja="名前、レベル、国、日付！リボンが1本ずれたら、みんな、となりの島になっちゃう！",
            ),
            alt=line(
                pt_br="Dois gatos olham quatro fitas coloridas lado a lado, e uma delas está fora do lugar.",
                en="Two cats look at four colored ribbons side by side, and one of them is out of place.",
                ja="2匹のネコが4本の色つきリボンを見ている。1本だけ、ずれている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p50_class",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O molde",
                en="The Mould",
                ja="カードの型",
            ),
            caption=line(
                pt_br="`class Player` desenha a ficha! Ainda não tem ninguém nela, só o lugar de cada coisa!",
                en="`class Player` draws the card! Nobody's in it yet, only the place for each thing!",
                ja="`class Player` でカードを描く！まだだれもいない。あるのは、入れる場所だけ！",
            ),
            alt=line(
                pt_br="A gatinha desenrola uma planta azul com lugares vazios para rosto, estrela e data.",
                en="The kitten unrolls a blueprint with empty places for face, star and date.",
                ja="子ネコが青い設計図を広げる。顔、星、日付の場所は、まだ空。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p51_class",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Nasceu!",
                en="It's Born!",
                ja="生まれた！",
            ),
            caption=line(
                pt_br="O `__init__` roda sozinho! `self.level = level` guarda o nível dentro desta ficha!",
                en="`__init__` runs by itself! `self.level = level` keeps the level inside this card!",
                ja="`__init__` は自動で動く！`self.level = level` で、このカードにレベルをしまう！",
            ),
            alt=line(
                pt_br="A gatinha aperta um carimbo, e saem quatro fichas preenchidas, cada uma diferente.",
                en="The kitten presses a stamp, and out come four filled cards, each one different.",
                ja="子ネコがスタンプを押すと、中身の違うカードが4枚出てくる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p52_class",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="Cada um com a sua",
                en="Everyone Has Their Own",
                ja="自分の荷物",
            ),
            caption=line(
                pt_br="Agora cada jogador anda com a própria mochila! Mudou o nível de um? Os outros nem percebem!",
                en=("Now each player walks with their own backpack! One level changed? The others don't even notice!"),
                ja="みんな自分のリュックを背負って歩く！1人のレベルが変わっても、ほかの人はそのまま！",
            ),
            alt=line(
                pt_br="Quatro fichas de mochila caminham em fila, cada uma com os próprios dados.",
                en="Four cards with backpacks walk in a line, each with its own data.",
                ja="リュックを背負ったカードが4枚、並んで歩く。データはそれぞれ違う。",
            ),
        ),
    ),
)

METHOD_ENTRY = GlossaryEntry(
    note_id=NOTE_METHOD,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Criar um método",
        en="Make a Method",
        ja="メソッドを作る",
    ),
    summary=line(
        pt_br=(
            "Método é uma função que mora na ficha. Você chama com um ponto, e ela lê os próprios dados com `self.`."
        ),
        en=(
            "A method is a function that lives in the card. "
            "You call it with a dot, and it reads its own data with `self.`."
        ),
        ja="メソッドは、カードに住んでいる関数。点で呼ぶと、`self.` で自分のデータを読む。",
    ),
    key_syntax="def <method>(self):",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p53_method",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Três réguas",
                en="Three Rulers",
                ja="3つのものさし",
            ),
            caption=line(
                pt_br="Três relatórios medem a mesma ficha. Cada um com a sua régua. Três respostas.",
                en="Three reports measure the same card. Each with its own ruler. Three answers.",
                ja="3つのレポートが、同じカードを測る。ものさしは別々。答えも3つ。",
            ),
            alt=line(
                pt_br="Três gatos com réguas diferentes discutem diante da mesma ficha, que tem duas patinhas.",
                en="Three cats with different rulers argue over the same card, which has two paw prints.",
                ja="違うものさしを持った3匹のネコが、足あと2つの同じカードを前に言い合う。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p54_method",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="A regra no molde",
                en="The Rule in the Mould",
                ja="型に決まりを入れる",
            ),
            caption=line(
                pt_br="`def came_back(self):` dentro da classe. A regra passa a morar na ficha.",
                en="`def came_back(self):` inside the class. Now the rule lives in the card.",
                ja="クラスの中に `def came_back(self):`。決まりは、カードに住む。",
            ),
            alt=line(
                pt_br="A gatinha esculpe no molde um botão redondo e uma lampadinha.",
                en="The kitten carves a round button and a little lamp into the mould.",
                ja="子ネコが型に、丸いボタンと小さなランプを彫っている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p55_method",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="Ela se olha",
                en="It Looks at Itself",
                ja="自分を見る",
            ),
            caption=line(
                pt_br="`self` é a ficha em que você apertou. Ela lê os próprios dados e responde.",
                en="`self` is the card you pressed. It reads its own data and answers.",
                ja="`self` は、押されたカード。自分のデータを読んで、答える。",
            ),
            alt=line(
                pt_br="A gatinha aperta o botão de duas fichas: a que tem patinhas acende, a outra não.",
                en=(
                    "The kitten presses the button on two cards: the one with paw prints lights up, the other doesn't."
                ),
                ja="子ネコが2枚のカードのボタンを押す。足あとのあるほうだけ、ランプがつく。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p56_method",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Uma resposta",
                en="One Answer",
                ja="答えは1つ",
            ),
            caption=line(
                pt_br="`ana.came_back()`. Ponto, nome, parênteses. As réguas podem descansar.",
                en="`ana.came_back()`. Dot, name, parentheses. The rulers can rest.",
                ja="`ana.came_back()`。点、名前、丸かっこ。ものさしは、もう休んでいい。",
            ),
            alt=line(
                pt_br="Os três gatos sorriem e guardam as réguas em caixas: as fichas respondem sozinhas.",
                en="The three cats smile and put their rulers away in boxes: the cards answer by themselves.",
                ja="3匹のネコが笑って、ものさしを箱にしまう。カードが自分で答えている。",
            ),
        ),
    ),
)

INHERITANCE_ENTRY = GlossaryEntry(
    note_id=NOTE_INHERITANCE,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Herdar de outra classe",
        en="Inherit from Another Class",
        ja="別のクラスを受けつぐ",
    ),
    summary=line(
        pt_br=(
            "`class Filha(Mae):` cria um molde que já nasce com os dados e os métodos do outro. "
            "Você só escreve o que é novo."
        ),
        en=(
            "`class Child(Parent):` makes a mould born with the other one's data and "
            "methods. You only write what's new."
        ),
        ja="`class Child(Parent):` は、親のデータとメソッドを持って生まれる型。書くのは、新しいものだけ。",
    ),
    key_syntax="class <Child>(<Parent>):",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p57_inheritance",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Quase iguais",
                en="Almost the Same",
                ja="ほとんど同じ",
            ),
            caption=line(
                pt_br="Duas fichas! Iguais em tudo! Só que uma tem uma lupa em cima!",
                en="Two cards! Same in everything! Except one has a magnifying glass on it!",
                ja="カードが2枚！全部同じ！でも、片方には虫めがね！",
            ),
            alt=line(
                pt_br="Dois gatos comparam duas fichas brancas à noite; uma delas tem uma lupa.",
                en="Two cats compare two white cards at night; one of them has a magnifying glass.",
                ja="夜、2匹のネコが白いカードを2枚くらべる。1枚には虫めがね。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p58_inheritance",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Do zero, não!",
                en="Not from Scratch!",
                ja="一から作らない！",
            ),
            caption=line(
                pt_br="Esculpir tudo de novo?! Não! Usa o molde que já existe!",
                en="Carve it all again?! No! Use the mould that already exists!",
                ja="また全部彫るの？！だめ！もうある型を使おう！",
            ),
            alt=line(
                pt_br="A gatinha escolhe o molde pronto em vez de esculpir outro do zero.",
                en="The kitten picks the ready mould instead of carving another one from scratch.",
                ja="子ネコは新しく彫らずに、できている型を選ぶ。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p59_inheritance",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Encaixa em cima",
                en="Snap It on Top",
                ja="上にはめる",
            ),
            caption=line(
                pt_br="`class SuspectAccount(Player)`! A filha vem com tudo da mãe, mais um bolso novo!",
                en="`class SuspectAccount(Player)`! The child comes with all the mother has, plus a new pocket!",
                ja="`class SuspectAccount(Player)`！お母さんの全部と、新しいポケット！",
            ),
            alt=line(
                pt_br="Um molde com um bolso extra desce e se encaixa sobre o molde original.",
                en="A mould with an extra pocket comes down and snaps onto the original mould.",
                ja="ポケットのついた型が下りてきて、元の型にはまる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p60_inheritance",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="As duas passam",
                en="Both Get Through",
                ja="どちらも通れる",
            ),
            caption=line(
                pt_br="A suspeita também é um `Player`! Passa na mesma porta e responde às mesmas perguntas!",
                en="The suspect is a `Player` too! It fits the same door and answers the same questions!",
                ja="あやしい子も `Player`！同じドアを通って、同じ質問に答えられる！",
            ),
            alt=line(
                pt_br=("Duas fichas felizes atravessam o mesmo portão; uma leva um bolso e um laço com interrogação."),
                en=("Two happy cards walk through the same gate; one has a pocket and a ribbon with a question mark."),
                ja="2枚のカードが同じゲートを通る。片方には、ポケットと「？」のリボン。",
            ),
        ),
    ),
)

SUPER_ENTRY = GlossaryEntry(
    note_id=NOTE_SUPER,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Chamar a classe mãe",
        en="Call the Parent Class",
        ja="親クラスを呼ぶ",
    ),
    summary=line(
        pt_br="`super().__init__(dados)` pede que a classe mãe preencha a parte dela antes da parte nova.",
        en="`super().__init__(data)` asks the parent class to fill in its part before the new part.",
        ja="`super().__init__(data)` で、新しい部分の前に、親クラスの分を書いてもらう。",
    ),
    key_syntax="super().__init__(<data>)",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p61_super",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Cadê o nome?",
                en="Where's the Name?",
                ja="名前がない！",
            ),
            caption=line(
                pt_br="Ela tem um monte de motivo e não tem rosto! O `__init__` novo tomou o lugar do antigo!",
                en="It has plenty of reasons and no face! The new `__init__` took the old one's place!",
                ja="理由はいっぱい、でも顔がない！新しい `__init__` が、前のと入れかわった！",
            ),
            alt=line(
                pt_br="A gatinha olha uma ficha com o bolso cheio de papéis e o lugar do rosto vazio.",
                en="The kitten looks at a card with a pocket full of papers and an empty spot for the face.",
                ja="子ネコが見ているカードは、ポケットに紙がいっぱい。でも、顔の場所は空。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p62_super",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Puxa o sino",
                en="Ring the Bell",
                ja="ベルを鳴らす",
            ),
            caption=line(
                pt_br="`super()` chama a mãe! O molde de baixo acorda!",
                en="`super()` calls the mother! The mould below wakes up!",
                ja="`super()` でお母さんを呼ぶ！下の型が目を覚ます！",
            ),
            alt=line(
                pt_br="A gatinha puxa a corda de um sino dourado ao lado de uma prensa.",
                en="The kitten pulls the rope of a golden bell next to a press.",
                ja="子ネコが、プレス機の横で金色のベルのひもを引く。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p63_super",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="A mãe primeiro",
                en="Mother First",
                ja="お母さんが先",
            ),
            caption=line(
                pt_br="Com `.__init__(name, days)`, a mãe preenche a parte dela! Depois vem o bolso novo!",
                en="With `.__init__(name, days)`, the mother fills in her part! Then comes the new pocket!",
                ja="`.__init__(name, days)` で、先にお母さんの分！そのあと、新しいポケット！",
            ),
            alt=line(
                pt_br="A prensa trabalha em três etapas: vazia, com rosto e data, e por fim com o bolso cheio.",
                en="The press works in three steps: empty, with face and date, and finally with the pocket full.",
                ja="プレス機が3段階で動く。空、顔と日付、最後にポケットの中身。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p64_super",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="Ficha completa",
                en="A Complete Card",
                ja="カードの完成",
            ),
            caption=line(
                pt_br="Nome, data e motivo! Ninguém é acusado pela metade! E sobrou pizza!",
                en="Name, date and reason! Nobody gets half accused! And there's pizza left!",
                ja="名前、日付、理由！半分だけで犯人にはしない！ピザも残ってる！",
            ),
            alt=line(
                pt_br="A ficha completa, com rosto, data e papéis, sob um abajur, ao lado de uma fatia de pizza.",
                en="The complete card, with face, date and papers, under a lamp, next to a slice of pizza.",
                ja="ランプの下に、顔も日付も紙もそろったカード。横にピザが1切れ。",
            ),
        ),
    ),
)

RAISE_ENTRY = GlossaryEntry(
    note_id=NOTE_RAISE,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Parar de propósito",
        en="Stop on Purpose",
        ja="わざと止める",
    ),
    summary=line(
        pt_br='`raise ValueError("recado")` para o programa e mostra o motivo. O que vem depois não roda.',
        en=('`raise ValueError("message")` stops the program and shows the reason. Whatever comes after doesn\'t run.'),
        ja='`raise ValueError("message")` は、プログラムを止めて理由を見せる。その先は動かない。',
    ),
    key_syntax='raise ValueError("<message>")',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch02_p65_raise",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Bonito e errado",
                en="Pretty and Wrong",
                ja="きれいで、間違い",
            ),
            caption=line(
                pt_br="O gráfico sai dourado. Atrás, o cano vaza. Ninguém olha atrás.",
                en="The chart comes out golden. Behind it, the pipe leaks. Nobody looks behind.",
                ja="金色のグラフが出てくる。後ろでは、水がもれている。だれも後ろを見ない。",
            ),
            alt=line(
                pt_br="A gatinha admira um gráfico dourado saindo da impressora, e um cano pinga ao fundo.",
                en="The kitten admires a golden chart coming out of the printer while a pipe drips behind.",
                ja="子ネコがプリンターから出る金色のグラフに見とれる。奥で水がもれている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p66_raise",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="A balança",
                en="The Scale",
                ja="てんびん",
            ),
            caption=line(
                pt_br="Os dois totais deviam pesar igual. `if total != expected:` percebe a diferença.",
                en="The two totals should weigh the same. `if total != expected:` notices the difference.",
                ja="2つの合計は、同じ重さのはず。`if total != expected:` が違いに気づく。",
            ),
            alt=line(
                pt_br="A gatinha estranha uma balança torta, com mais maçãs de um lado.",
                en="The kitten puzzles over a tilted scale with more apples on one side.",
                ja="片方のリンゴが多くて傾いたてんびんに、子ネコが首をかしげる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p67_raise",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_HAPPY,
            heading=line(
                pt_br="A alavanca",
                en="The Lever",
                ja="レバーを引く",
            ),
            caption=line(
                pt_br="`raise` para tudo. De propósito. Nada errado sai da impressora.",
                en="`raise` stops everything. On purpose. Nothing wrong leaves the printer.",
                ja="`raise` で全部止める。わざと。間違ったものは、もう出ない。",
            ),
            alt=line(
                pt_br="A gatinha puxa uma alavanca vermelha, e a impressora para, sem papel nenhum.",
                en="The kitten pulls a red lever, and the printer stops with no paper in it.",
                ja="子ネコが赤いレバーを引くと、プリンターが止まる。紙は出ない。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch02_p68_raise",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Diga por quê",
                en="Say Why",
                ja="理由を言う",
            ),
            caption=line(
                pt_br="O recado entre aspas é a sua bandeira. Parar sem explicar só assusta.",
                en="The message in quotes is your flag. Stopping without explaining only scares people.",
                ja="引用符の中のメッセージが、君の旗。理由なしで止めても、こわいだけ。",
            ),
            alt=line(
                pt_br="A gatinha ergue uma bandeira com o desenho da balança torta, e três gatos entendem.",
                en="The kitten raises a flag with the tilted scale drawn on it, and three cats understand.",
                ja="子ネコが傾いたてんびんの旗を上げ、3匹のネコが納得する。",
            ),
        ),
    ),
)

CH02_ENTRIES: tuple[GlossaryEntry, ...] = (
    TRY_EXCEPT_ENTRY,
    GET_ENTRY,
    SORTED_ENTRY,
    LAMBDA_ENTRY,
    COMPREHENSION_ENTRY,
    SET_ENTRY,
    COUNT_GROUP_ENTRY,
    MATCH_BY_ID_ENTRY,
    IMPORT_ENTRY,
    DATES_ENTRY,
    CSV_ENTRY,
    JSON_ENTRY,
    CLASS_ENTRY,
    METHOD_ENTRY,
    INHERITANCE_ENTRY,
    SUPER_ENTRY,
    RAISE_ENTRY,
)
