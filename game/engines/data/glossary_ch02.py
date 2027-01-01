"""Chapter 2 Notebook notes and their Manga Guide slides, in the order the episodes teach them.

Pure data, as in `engines.data.glossary_ch01`. Each `alt` describes the sheet made from `art/prompts-cap2.md`.
"""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01
from engines.core.mentors import (
    EXPR_EXCITED,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_PANIC,
    EXPR_SHOCK,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.glossary_model import (
    NOTE_GET,
    NOTE_LAMBDA,
    NOTE_SORTED,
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

CH02_ENTRIES: tuple[GlossaryEntry, ...] = (TRY_EXCEPT_ENTRY, GET_ENTRY, SORTED_ENTRY, LAMBDA_ENTRY)
