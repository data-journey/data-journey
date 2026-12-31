"""Chapter 1 Notebook notes and their Manga Guide slides, in the order the episodes teach them.

Pure data, as in `engines.data.glossary_ch00`. Each `alt` describes the art asked for in
`openspec/specs/story-script/ch01.md`; until the art exists, the panel shows a placeholder.
"""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01
from engines.core.mentors import (
    EXPR_EXCITED,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_PANIC,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.glossary_model import (
    NOTE_AND_OR_NOT,
    NOTE_APPEND,
    NOTE_COMPARISON,
    NOTE_DICT,
    NOTE_F_STRING,
    NOTE_FUNCTION,
    NOTE_LIST_INDEX,
    NOTE_LIST_OF_DICTS,
    NOTE_READ_ERROR,
    NOTE_SCOPE,
    NOTE_SLICE,
    NOTE_TEXT_METHODS,
    NOTE_TYPES_INT,
    NOTE_VARIABLE_TEXT,
    GlossaryEntry,
    MangaPanelSlide,
)
from engines.screenplay.lines import line

VARIABLE_TEXT_ENTRY = GlossaryEntry(
    note_id=NOTE_VARIABLE_TEXT,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Variável e texto",
        en="Variables and Text",
        ja="変数と文字列",
    ),
    summary=line(
        pt_br=(
            "Uma variável é uma etiqueta para um valor. O `=` guarda o valor da direita na etiqueta da esquerda. "
            "Texto vai entre aspas; a etiqueta, sem aspas. O `print` mostra na tela o que receber."
        ),
        en=(
            "A variable is a label for a value. `=` stores the value on the right under the label on the left. "
            "Text goes in quotes; the label has none. `print` shows on the screen whatever it receives."
        ),
        ja=(
            "変数は、値につけるラベル。`=` は、右の値を左のラベルにしまう。"
            "文字列には引用符をつけ、ラベルにはつけない。`print` は受け取ったものを画面に出す。"
        ),
    ),
    key_syntax='<label> = "<text>"\nprint(<label>)',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p1_jars",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br="Um monte de pote igual", en="So Many Identical Jars", ja="同じビンがいっぱい"),
            caption=line(
                pt_br=(
                    "O computador guarda qualquer coisa! O problema é achar depois. "
                    "Sem etiqueta, é tudo pote, e ninguém sabe qual é o iogurte."
                ),
                en=(
                    "The computer will store anything! The hard part is finding it later. "
                    "With no labels, they're all just jars, and nobody knows which one is the yogurt."
                ),
                ja=(
                    "コンピュータは何でもしまってくれるよ！大変なのは、あとで見つけること。"
                    "ラベルがないと全部ただのビンで、どれがヨーグルトか誰にもわからないの。"
                ),
            ),
            alt=line(
                pt_br="Uma gatinha coça a cabeça diante de uma prateleira cheia de potes iguais, sem etiqueta.",
                en="A kitten scratches its head in front of a shelf full of identical jars with no labels.",
                ja="ラベルのない同じビンが並ぶ棚の前で、子ネコが頭をかいている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p2_label",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(pt_br="Cola a etiqueta e guarda", en="Label It, Fill It", ja="ラベルを貼って、しまう"),
            caption=line(
                pt_br=(
                    '`snack = "pudding"`. À esquerda do `=`, a etiqueta. À direita, o que vai dentro. '
                    "Pudim é texto, então vai entre aspas!"
                ),
                en=(
                    '`snack = "pudding"`. Left of the `=`, the label. Right of it, what goes inside. '
                    "Pudding is text, so it goes in quotes!"
                ),
                ja=('`snack = "pudding"`。`=` の左がラベル、右が中身。プリンは文字列だから、引用符で囲んでね！'),
            ),
            alt=line(
                pt_br="A gatinha amarra uma etiqueta azul em um dos potes e coloca uma estrela dourada dentro dele.",
                en="The kitten ties a blue tag to one of the jars and drops a golden star inside it.",
                ja="子ネコがビンの1つに青い札を結び、中に金の星を入れている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p3_print",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br="Pede pela etiqueta", en="Ask by the Label", ja="ラベルで呼ぶ"),
            caption=line(
                pt_br=(
                    '`print(snack)` abre o pote e mostra `pudding`. Com aspas, `print("snack")` nem procura pote: '
                    "ele mostra a palavra snack e vai embora feliz."
                ),
                en=(
                    '`print(snack)` opens the jar and shows `pudding`. With quotes, `print("snack")` never looks for '
                    "a jar: it shows the word snack and walks away happy."
                ),
                ja=(
                    "`print(snack)` はビンを開けて `pudding` と出す。"
                    '引用符つきの `print("snack")` はビンを探しもしない。'
                    "snack って単語を出して、満足して帰っちゃうの。"
                ),
            ),
            alt=line(
                pt_br="Um braço de robô mostra o formato da etiqueta, e só o pote etiquetado desliza para a frente.",
                en="A robot arm holds up the shape of the tag, and only the tagged jar slides forward.",
                ja="ロボットアームが札の形を見せると、札のついたビンだけが前に出てくる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p4_swap",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Troca o recheio, fica a etiqueta",
                en="New Filling, Same Label",
                ja="中身は替わる、ラベルはそのまま",
            ),
            caption=line(
                pt_br=(
                    "Guardou outra coisa na mesma etiqueta? A antiga sai, a nova entra. E o `print(snack)` continua "
                    "igualzinho! Por isso a gente pede pela etiqueta, não pelo recheio."
                ),
                en=(
                    "Stored something else under the same label? The old one leaves, the new one moves in. And "
                    "`print(snack)` stays exactly the same! That's why we ask by the label, not by the filling."
                ),
                ja=(
                    "同じラベルに別のものをしまったら、古い中身は出ていって、新しいのが入るよ。"
                    "`print(snack)` は書き直さなくていいの！だから中身じゃなくて、ラベルで呼ぶんだよ。"
                ),
            ),
            alt=line(
                pt_br="A estrela dentro do pote dá lugar a uma joia cor-de-rosa. A etiqueta continua a mesma.",
                en="The star inside the jar is replaced by a pink gem. The tag stays the same.",
                ja="ビンの中の星がピンクの宝石に替わる。札は同じまま。",
            ),
        ),
    ),
)

F_STRING_ENTRY = GlossaryEntry(
    note_id=NOTE_F_STRING,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="f-string: um valor dentro da frase",
        en="f-strings: a Value Inside a Sentence",
        ja="f-string：文の中に値を入れる",
    ),
    summary=line(
        pt_br=(
            "Uma f-string é um texto com `f` antes das aspas. O que estiver entre chaves é trocado pelo valor na hora "
            "de mostrar. A frase é escrita uma vez só e serve para qualquer valor."
        ),
        en=(
            "An f-string is text with an `f` before the quotes. Whatever is in braces is replaced by its value when "
            "shown. You write the sentence once and it works for any value."
        ),
        ja=(
            "f-string は、引用符の前に `f` をつけた文字列。波かっこの中は、表示するときに値へ置きかわる。"
            "文は一度書くだけで、どんな値にも使える。"
        ),
    ),
    key_syntax='print(f"<text> {<label>} <text>")',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p5_same_card",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(pt_br="Mil convites iguais", en="A Thousand Identical Invitations", ja="同じ招待状が千枚"),
            caption=line(
                pt_br=(
                    "Um texto fixo sai igual para todo mundo. É rápido. Também é o jeito mais rápido de mostrar que "
                    "ninguém olhou quem era."
                ),
                en=(
                    "A fixed text comes out the same for everyone. It's fast. It's also the fastest way to show that "
                    "nobody checked who they were."
                ),
                ja=("固定の文は、誰に送っても同じ。早いわ。「相手が誰か見ていません」と伝える、一番早い方法でもある。"),
            ),
            alt=line(
                pt_br="Uma prensa solta uma fila de convites iguais, todos com a mesma silhueta cinza.",
                en="A printing press spits out a row of identical invitations, all with the same grey silhouette.",
                ja="印刷機から同じ招待状が次々に出てくる。どれも同じ灰色の人影つき。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p6_window",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(pt_br="Recorta uma janela", en="Cut a Window", ja="窓をあける"),
            caption=line(
                pt_br=(
                    "Então corta um buraco no convite! O `f` antes das aspas avisa que a frase tem janela. "
                    "As chaves `{ }` são o recorte!"
                ),
                en=(
                    "So cut a hole in the card! The `f` before the quotes says the sentence has a window. "
                    "The braces `{ }` are the cut!"
                ),
                ja=(
                    "だったらカードに穴をあけちゃおう！引用符の前の `f` は「この文には窓があるよ」の合図。"
                    "波かっこ `{ }` が切り抜きの線！"
                ),
            ),
            alt=line(
                pt_br="A gatinha recorta uma janela azul brilhante no meio de um dos convites.",
                en="The kitten cuts a glowing blue window in the middle of one invitation.",
                ja="子ネコが招待状の真ん中に、青く光る窓を切り抜いている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p7_behind",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br="O valor aparece na janela", en="The Value Shows Through", ja="窓から値が見える"),
            caption=line(
                pt_br=(
                    'Com `level = 7`, `f"You reached level {level}!"` mostra `You reached level 7!`. '
                    "Sem o `f`, sai `{level}` escrito, com chaves e tudo."
                ),
                en=(
                    'With `level = 7`, `f"You reached level {level}!"` shows `You reached level 7!`. '
                    "Without the `f`, it prints `{level}`, braces and all."
                ),
                ja=(
                    '`level = 7` なら、`f"You reached level {level}!"` は `You reached level 7!` と出る。'
                    "`f` を忘れると、`{level}` が波かっこごと出るわ。"
                ),
            ),
            alt=line(
                pt_br="Potes etiquetados deslizam por trás da janela do convite, e o conteúdo deles aparece por ela.",
                en="Tagged jars slide behind the window in the invitation, and their contents show through it.",
                ja="札のついたビンが招待状の窓の後ろを通り、中身が窓から見える。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p8_own_name",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(pt_br="Uma frase, todo mundo", en="One Sentence, Everyone", ja="文は1つ、相手は全員"),
            caption=line(
                pt_br=(
                    "Você escreve UMA vez! Troca o pote atrás da janela e cada pessoa ganha o convite dela. "
                    "Até o slime se sentiu especial!"
                ),
                en=(
                    "You write it ONCE! Swap the jar behind the window and each person gets their own invitation. "
                    "Even the slime felt special!"
                ),
                ja=(
                    "書くのは1回だけ！窓の後ろのビンを替えれば、みんなに自分だけの招待状が届くよ。"
                    "スライムまで特別な気分になってた！"
                ),
            ),
            alt=line(
                pt_br="Três jogadores, de espada, lua e slime, seguram felizes um convite com o próprio símbolo.",
                en="Three players, with sword, moon and slime icons, happily hold an invitation with their own icon.",
                ja="剣、月、スライムのプレイヤー3人が、窓に自分のマークが入った招待状をうれしそうに持っている。",
            ),
        ),
    ),
)

TEXT_METHODS_ENTRY = GlossaryEntry(
    note_id=NOTE_TEXT_METHODS,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Métodos de texto",
        en="Text Methods",
        ja="文字列のメソッド",
    ),
    summary=line(
        pt_br=(
            "Método é uma ação que o texto já sabe fazer. Escreve-se com ponto e parênteses. `strip()` tira os "
            "espaços das pontas, e `lower()` deixa tudo minúsculo. O resultado é um texto novo: guarde-o para "
            "usar."
        ),
        en=(
            "A method is something a text already knows how to do, written with a dot and parentheses. `strip()` "
            "removes the spaces at both ends and `lower()` makes it lowercase. The result is a new text: store "
            "it to use it."
        ),
        ja=(
            "メソッドは、文字列がもともとできる動作。点とかっこで書く。`strip()` は前後のスペースを取り、"
            "`lower()` は全部小文字にする。結果は新しい文字列なので、しまってから使う。"
        ),
    ),
    key_syntax='<label> = <label>.strip()\n<label> = <label>.lower()',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p9_text_methods",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Chegou embrulhado demais",
                en="Way Too Much Wrapping",
                ja="包みすぎの荷物",
            ),
            caption=line(
                pt_br=(
                    'Olha o que as pessoas digitam: `"  PudDing "`! Tem espaço antes, espaço depois e letra '
                    "pulando. Pro computador, tudo isso faz parte do texto!"
                ),
                en=(
                    'Look at what people type: `"  PudDing "`! Spaces before, spaces after, letters jumping '
                    "around. To the computer, all of that is part of the text!"
                ),
                ja=(
                    'みんなの入力を見て：`"  PudDing "`！前にも後ろにもスペース、文字の高さはばらばら。コンピュー'
                    "タには、それも全部が文字列なの！"
                ),
            ),
            alt=line(
                pt_br=(
                    "Um broche em forma de lua chega enrolado em plástico-bolha demais, com a borda feita de "
                    "blocos altos e baixos."
                ),
                en="A moon-shaped pin arrives in far too much bubble wrap, its edge made of tall and short blocks.",
                ja="月の形のバッジが、多すぎるプチプチに包まれて届く。ふちのブロックは高さがばらばら。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p10_text_methods",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="strip() corta as pontas",
                en="strip() Trims the Ends",
                ja="strip() ははしを切る",
            ),
            caption=line(
                pt_br=(
                    "Texto, ponto, `strip()`: os espaços das duas pontas vão embora. O que tá no meio fica! No "
                    "meio pode ser sobrenome."
                ),
                en=(
                    "Text, dot, `strip()`: the spaces at both ends are gone. Whatever is in the middle stays! It "
                    "could be a last name."
                ),
                ja="文字列、点、`strip()`。これで前後のスペースが消えるよ。真ん中はそのまま！名字かもしれないからね。",
            ),
            alt=line(
                pt_br="A gatinha corta com tesoura as sobras de plástico dos dois lados, sem encostar no broche.",
                en="The kitten trims the extra wrap from both ends with scissors, never touching the pin.",
                ja="子ネコがハサミで両はしの余ったプチプチを切る。バッジには触らない。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p11_text_methods",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="lower() nivela as letras",
                en="lower() Levels the Letters",
                ja="lower() は高さをそろえる",
            ),
            caption=line(
                pt_br=(
                    "`lower()` passa a ferro! `PudDing` vira `pudding`. E não esquece os parênteses: é com eles "
                    "que o ferro liga!"
                ),
                en=(
                    "`lower()` is the iron! `PudDing` becomes `pudding`. And don't forget the parentheses: they "
                    "switch the iron on!"
                ),
                ja=(
                    "`lower()` はアイロン！`PudDing` が `pudding` になるよ。かっこを忘れないで。かっこがアイロン"
                    "のスイッチなの！"
                ),
            ),
            alt=line(
                pt_br="Um ferrinho de passar deixa todos os blocos da borda do broche na mesma altura.",
                en="A small iron presses all the blocks on the pin's edge down to the same height.",
                ja="小さなアイロンが、バッジのふちのブロックを同じ高さにそろえている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p12_text_methods",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O original não muda",
                en="The Original Stays",
                ja="元の文字列は変わらない",
            ),
            caption=line(
                pt_br=(
                    "O método entrega um texto novo. O antigo continua torto. `snack = snack.strip()` guarda o "
                    "novo no lugar dele. Sem o `=`, o trabalho se perde."
                ),
                en=(
                    "The method hands you a new text. The old one stays crooked. `snack = snack.strip()` stores "
                    "the new one in its place. Without the `=`, the work is lost."
                ),
                ja=(
                    "メソッドが渡すのは新しい文字列。古いほうは崩れたまま。`snack = snack.strip()` で、新しいほう"
                    "を同じ場所にしまう。`=` がなければ、せっかくの作業が消えるわ。"
                ),
            ),
            alt=line(
                pt_br=(
                    "O broche limpo está num cartão de boas-vindas. O pacote bagunçado original continua na "
                    "mesa, igual."
                ),
                en=(
                    "The clean pin sits in a welcome card. The original messy package still waits on the table, "
                    "unchanged."
                ),
                ja="きれいなバッジはカードの中。元のぐちゃぐちゃの荷物は、机の上でそのまま。",
            ),
        ),
    ),
)

READ_ERROR_ENTRY = GlossaryEntry(
    note_id=NOTE_READ_ERROR,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Ler o erro",
        en="Reading an Error",
        ja="エラーを読む",
    ),
    summary=line(
        pt_br=(
            "Quando o Python para, ele diz por quê. Leia de baixo para cima: a última linha conta o que houve, e "
            "`line` mostra onde. `NameError` é um nome que não existe: letra trocada, maiúscula ou algo usado "
            "antes de ser criado."
        ),
        en=(
            "When Python stops, it tells you why. Read from the bottom up: the last line says what happened and "
            "`line` shows where. `NameError` is a name that does not exist: a typo, a capital letter or "
            "something used before it was created."
        ),
        ja=(
            "Python は止まるとき、理由を教えてくれる。下から読もう。最後の行が何が起きたか、`line` がその場所。"
            "`NameError` は存在しない名前。打ち間違い、大文字、作る前に使った、のどれか。"
        ),
    ),
    key_syntax='File "<file>", line <number>\nNameError: name \'<name>\' is not defined',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p13_read_error",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Tudo vermelho!",
                en="Everything's Red!",
                ja="真っ赤！",
            ),
            caption=line(
                pt_br=(
                    "Todo mundo tampa a panela na primeira vez. Eu tampei com fita! Só que o erro não vai "
                    "embora. Ele fica lá dentro, esperando."
                ),
                en=(
                    "Everyone slams the lid the first time. I used tape! But the error doesn't leave. It just "
                    "waits in there."
                ),
                ja=(
                    "最初はみんな、ふたを閉めちゃうの。私なんてテープで留めたよ！でもエラーは消えない。中でじっと"
                    "待ってる。"
                ),
            ),
            alt=line(
                pt_br=(
                    "Um notebook brilha em vermelho, e a gatinha fecha a tampa com força, como a de uma panela "
                    "fervendo."
                ),
                en="A laptop glows red and the kitten slams the lid shut, like a pot about to boil over.",
                ja="ノートパソコンが赤く光り、子ネコがふきこぼれそうななべのように、ふたをバタンと閉める。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p14_read_error",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="Dois dedos de tampa",
                en="Two Fingers of Lid",
                ja="ふたを指2本ぶん",
            ),
            caption=line(
                pt_br=(
                    "Abre só um pouquinho! O texto é comprido, mas não é bronca. É o computador contando onde "
                    "ele parou!"
                ),
                en=(
                    "Open it just a little! The text is long, but it isn't a scolding. It's the computer telling "
                    "you where it stopped!"
                ),
                ja="ちょっとだけ開けてみて！長い文だけど、怒ってるんじゃないよ。どこで止まったか、教えてくれてるの！",
            ),
            alt=line(
                pt_br=(
                    "A gatinha levanta a tampa com dois dedos e espia um rolo de papel comprido, cheio de barras "
                    "cinza."
                ),
                en="The kitten lifts the lid by two fingers and peeks at a long paper scroll full of grey bars.",
                ja="子ネコがふたを指2本ぶん持ち上げてのぞくと、灰色の線でいっぱいの長い巻き紙が見える。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p15_read_error",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="De baixo pra cima",
                en="From the Bottom Up",
                ja="下から上へ",
            ),
            caption=line(
                pt_br=(
                    "Fofoca boa conta tudo no final! `NameError: name 'snak' is not defined`: o Python não "
                    "conhece nenhum `snak`. Nem eu!"
                ),
                en=(
                    "Good gossip saves it all for the end! `NameError: name 'snak' is not defined`: Python "
                    "doesn't know any `snak`. Me neither!"
                ),
                ja=(
                    "いいうわさ話は、最後に全部わかるの！`NameError: name 'snak' is not defined`。Python は "
                    "`snak` なんて知らないって。私も知らない！"
                ),
            ),
            alt=line(
                pt_br="A gatinha lê o rolo de baixo para cima. A última barra brilha em dourado.",
                en="The kitten reads the scroll from the bottom up. The last bar glows gold.",
                ja="子ネコが巻き紙を下から上へ読む。いちばん下の線が金色に光っている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p16_read_error",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O número é o endereço",
                en="The Number Is the Address",
                ja="番号は住所",
            ),
            caption=line(
                pt_br=(
                    "`line 2` é onde ele parou. Vá até lá e compare com o nome que você criou: `snack`. Conserte "
                    "e teste de novo. O Python mostra um erro por vez."
                ),
                en=(
                    "`line 2` is where it stopped. Go there and compare it with the name you created: `snack`. "
                    "Fix it and test again. Python shows one error at a time."
                ),
                ja=(
                    "`line 2` は止まった場所。そこへ行って、自分で作った名前 `snack` と比べる。直したら、もう一度"
                    "テスト。Python が見せるエラーは一度に1つよ。"
                ),
            ),
            alt=line(
                pt_br=(
                    "Uma seta pontilhada sai da barra dourada até uma prateleira, onde a etiqueta errada é "
                    "trocada pela certa."
                ),
                en=(
                    "A dotted arrow runs from the golden bar to a shelf, where the wrong tag is swapped for the "
                    "right one."
                ),
                ja="金色の線から点線の矢印が棚へのび、まちがった札が正しい札に取り替えられる。",
            ),
        ),
    ),
)

TYPES_INT_ENTRY = GlossaryEntry(
    note_id=NOTE_TYPES_INT,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Tipos e int()",
        en="Types and int()",
        ja="型と int()",
    ),
    summary=line(
        pt_br=(
            "Todo valor tem um tipo. `str` é texto, `int` é número inteiro. O `+` gruda textos e soma números. "
            "`int()` transforma um texto com cara de número em número. `type()` diz o que o valor é."
        ),
        en=(
            "Every value has a type. `str` is text, `int` is a whole number. `+` glues texts and adds numbers. "
            "`int()` turns a text that looks like a number into a number. `type()` tells you what a value is."
        ),
        ja=(
            "値には必ず型がある。`str` は文字列、`int` は整数。`+` は文字列をつなげ、数字を足す。`int()` は数字の"
            "形の文字列を数字にする。`type()` で型がわかる。"
        ),
    ),
    key_syntax="int(<text>) + int(<text>)\ntype(<value>)",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p17_int",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Dois papéis, uma cola",
                en="Two Slips, One Glue Stick",
                ja="紙2枚とのり",
            ),
            caption=line(
                pt_br="`\"3\" + \"1\"` dá `31`! Com aspas é papel escrito. E papel mais papel dá papel comprido!",
                en=(
                    "`\"3\" + \"1\"` gives `31`! With quotes, it's writing on paper. And paper plus paper makes "
                    "longer paper!"
                ),
                ja="`\"3\" + \"1\"` は `31`！引用符つきは、紙に書いた文字。紙に紙を足すと、長い紙になるの！",
            ),
            alt=line(
                pt_br="Dois papéis, um com três moedas desenhadas e outro com uma, são colados em fila, como vagões.",
                en=(
                    "Two paper slips, one with three coins drawn on it and one with a single coin, are glued end "
                    "to end like train cars."
                ),
                ja="コイン3枚の絵の紙と1枚の絵の紙が、電車みたいに1列につながっている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p18_int",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Ele não avisa",
                en="It Won't Warn You",
                ja="警告は出ない",
            ),
            caption=line(
                pt_br=(
                    "Grudar textos não é erro para o Python. Ele entrega o número errado com a maior calma. Na "
                    "tela, os dois tipos parecem iguais."
                ),
                en=(
                    "Gluing texts is not an error to Python. It hands you the wrong number, perfectly calm. On "
                    "the screen, both types look the same."
                ),
                ja=(
                    "文字列をつなげても、Python にとってはエラーじゃない。平然と、間違った数字を渡してくる。画面"
                    "では、どちらの型も同じに見えるわ。"
                ),
            ),
            alt=line(
                pt_br="O trem de papel cresce sem parar. Gatinhos jogam confete, e a gatinha principal sua frio.",
                en=(
                    "The paper train grows longer and longer. Tiny kittens throw confetti while the main kitten "
                    "sweats."
                ),
                ja="紙の電車がどんどん長くなる。子ネコたちが紙ふぶきを投げ、主役の子ネコは冷や汗をかいている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p19_int",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="int() faz moeda",
                en="int() Makes Coins",
                ja="int() はコイン製造機",
            ),
            caption=line(
                pt_br=(
                    '`int("3")` engole o papel e devolve o número `3`! Um papel por vez, antes do `+`. Se vier '
                    '`"three"`, ele cospe!'
                ),
                en=(
                    '`int("3")` swallows the slip and gives back the number `3`! One slip at a time, before the '
                    '`+`. Feed it `"three"` and it spits it out!'
                ),
                ja=(
                    '`int("3")` は紙を食べて、数字の `3` を返すよ！1枚ずつ、`+` の前にね。`"three"` を入れると、'
                    "ぺっと吐き出す！"
                ),
            ),
            alt=line(
                pt_br="A gatinha põe os papéis numa máquina de manivela, que devolve moedas de metal de verdade.",
                en="The kitten feeds the slips into a hand-cranked mint that turns paper into real metal coins.",
                ja="子ネコが手回しの機械に紙を入れると、本物の金属のコインが出てくる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p20_int",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="Agora soma",
                en="Now It Adds",
                ja="これで足し算",
            ),
            caption=line(
                pt_br=(
                    '`int("3") + int("1")` dá `4`. Na dúvida, pergunta: `type("3")` responde `str`, e `type(3)` '
                    "responde `int`!"
                ),
                en=(
                    '`int("3") + int("1")` gives `4`. Not sure? Ask: `type("3")` answers `str`, and `type(3)` '
                    "answers `int`!"
                ),
                ja=(
                    '`int("3") + int("1")` は `4`。迷ったら聞いてみよう。`type("3")` は `str`、`type(3)` は `int`'
                    " って答えるよ！"
                ),
            ),
            alt=line(
                pt_br="As moedas de verdade formam uma pilha pequena e honesta em cima de uma balança.",
                en="The real coins make one small, honest pile on a scale.",
                ja="本物のコインが、はかりの上に小さくて正直な山を作っている。",
            ),
        ),
    ),
)

COMPARISON_ENTRY = GlossaryEntry(
    note_id=NOTE_COMPARISON,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Comparação: True ou False",
        en="Comparisons: True or False",
        ja="比較：True か False",
    ),
    summary=line(
        pt_br=(
            "Comparar é fazer uma pergunta de sim ou não. O Python responde `True` ou `False`. `==` pergunta se "
            "é igual; `=` guarda. `>=` e `<=` também aceitam o valor exato. A resposta pode ficar numa variável."
        ),
        en=(
            "To compare is to ask a yes-or-no question. Python answers `True` or `False`. `==` asks if two "
            "values are equal; `=` stores. `>=` and `<=` also accept the exact value. You can store the answer "
            "in a variable."
        ),
        ja=(
            "比較は「はい」か「いいえ」の質問。Python は `True` か `False` で答える。`==` は等しいか聞き、`=` は"
            "しまう。`>=` と `<=` は同じ値も含む。答えは変数にしまえる。"
        ),
    ),
    key_syntax="<label> = <value> >= <value>\n==  >  <  >=  <=",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p21_boolean",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Uma pergunta por vez",
                en="One Question at a Time",
                ja="質問は1つずつ",
            ),
            caption=line(
                pt_br=(
                    "`coins > price` não é uma conta. É uma pergunta: tenho mais moedas do que custa? O Python "
                    "só tem duas respostas para isso."
                ),
                en=(
                    "`coins > price` is not a calculation. It's a question: do I have more coins than it costs? "
                    "Python only has two answers to that."
                ),
                ja=(
                    "`coins > price` は計算じゃない。質問よ。値段よりたくさんコインを持っている？ Python の答えは"
                    "2つだけ。"
                ),
            ),
            alt=line(
                pt_br=(
                    "Uma caixinha de som redonda faz uma grande interrogação. Ao lado, moedas empilhadas e uma "
                    "bandeira de meta."
                ),
                en="A round loudspeaker asks one big question mark. Beside it, piled coins and a goal flag.",
                ja="丸いスピーカーが大きな「？」を出している。横にはコインの山と、目標の旗。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p22_boolean",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Empate também conta",
                en="A Tie Counts Too",
                ja="引き分けも入る",
            ),
            caption=line(
                pt_br=(
                    "Com 10 moedas e preço 10, `coins > price` é `False`. `coins >= price` é `True`. Um sinal a "
                    "mais, e você sai da loja com o pudim."
                ),
                en=(
                    "With 10 coins and a price of 10, `coins > price` is `False`. `coins >= price` is `True`. "
                    "One more symbol, and you leave the shop with the pudding."
                ),
                ja=(
                    "コイン10枚で値段も10なら、`coins > price` は `False`、`coins >= price` は `True`。記号1つの"
                    "差で、プリンを買って帰れる。"
                ),
            ),
            alt=line(
                pt_br="A gatinha mede a pilha de moedas contra uma linha de altura marcada pela bandeira.",
                en="The kitten measures the coin pile against a height line marked by the flag.",
                ja="子ネコが、旗のついた高さの線にコインの山を合わせて測っている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p23_boolean",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="Interruptor só tem dois lados",
                en="A Switch Has Two Sides",
                ja="スイッチは2つだけ",
            ),
            caption=line(
                pt_br=(
                    "`True` ou `False`, com maiúscula e sem aspas! E `==` é diferente de `=`: um igual guarda no "
                    "pote, dois perguntam se é igual!"
                ),
                en=(
                    "`True` or `False`, capitalized and without quotes! And `==` is not `=`: one stores in the "
                    "jar, two ask if they're equal!"
                ),
                ja=(
                    "`True` か `False`。最初は大文字、引用符なし！それと `==` と `=` は別もの。1つはビンにしまう"
                    "、2つは「同じ？」って聞くの！"
                ),
            ),
            alt=line(
                pt_br="Um interruptor de parede com só duas posições, ligado a uma lâmpada verde e a uma vermelha.",
                en="A wall switch with only two positions, joined to one green lamp and one red lamp.",
                ja="2つの位置しかない壁のスイッチが、緑と赤のランプにつながっている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p24_boolean",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="A resposta se guarda",
                en="Store the Answer",
                ja="答えはしまえる",
            ),
            caption=line(
                pt_br=(
                    "`can_buy = coins >= price` guarda a resposta. Se for `False`, é `False`. Não tem versão "
                    "mais animada."
                ),
                en=(
                    "`can_buy = coins >= price` stores the answer. If it's `False`, it's `False`. There is no "
                    "cheerful version."
                ),
                ja="`can_buy = coins >= price` で、答えをしまう。`False` なら `False`。もっと明るい言い方はないわ。",
            ),
            alt=line(
                pt_br="A lâmpada vermelha acende, e a gatinha a mostra, com sinceridade, para a caixinha de som.",
                en="The red lamp lights up and the kitten shows it honestly to the loudspeaker.",
                ja="赤いランプがつき、子ネコがそれを正直にスピーカーに見せている。",
            ),
        ),
    ),
)

AND_OR_NOT_ENTRY = GlossaryEntry(
    note_id=NOTE_AND_OR_NOT,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="and, or e not",
        en="and, or and not",
        ja="and・or・not",
    ),
    summary=line(
        pt_br=(
            "Juntam perguntas de sim ou não. `and` só é `True` com os dois lados `True`. `or` é `True` com pelo "
            "menos um. `not` inverte a resposta."
        ),
        en=(
            "They combine yes-or-no questions. `and` is `True` only when both sides are `True`. `or` is `True` "
            "with at least one. `not` flips the answer."
        ),
        ja=(
            "「はい・いいえ」の質問を組み合わせる。`and` は両側が `True` のときだけ `True`。`or` は1つでも `True`"
            " なら `True`。`not` は答えを反対にする。"
        ),
    ),
    key_syntax="<label> = <condition> and <condition>\n<condition> or <condition>\nnot <condition>",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p25_and_or_not",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Entrou, tirou foto, saiu",
                en="In, Photo, Out",
                ja="入って、撮って、出る",
            ),
            caption=line(
                pt_br=(
                    "Uma pergunta só não pega esse cara! Ele entrou? Entrou! Treinou? Aí já é outra pergunta, e "
                    "a gente precisa juntar as duas!"
                ),
                en=(
                    "One question won't catch this guy! Did he come in? Yes! Did he work out? That's another "
                    "question, and we need to combine them!"
                ),
                ja=(
                    "質問1つじゃ、この人は見抜けない！来た？来た！運動した？それは別の質問。だから2つを組み合わせ"
                    "るの！"
                ),
            ),
            alt=line(
                pt_br="Uma gatinha entra numa academia, tira foto de si mesma e sai na mesma hora.",
                en="A kitten walks into a gym, takes a photo of itself and walks straight out.",
                ja="子ネコがジムに入り、自分の写真を撮って、そのまま出ていく。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p26_and_or_not",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="and exige as duas",
                en="and Demands Both",
                ja="and は両方",
            ),
            caption=line(
                pt_br=(
                    "`has_card and has_key` só é `True` com o cartão e com a chave. Faltou uma, `False`. Não há "
                    "meio portão aberto."
                ),
                en=(
                    "`has_card and has_key` is `True` only with the card and the key. Miss one and it's `False`. "
                    "No gate opens halfway."
                ),
                ja=(
                    "`has_card and has_key` は、カードと鍵の両方があるときだけ `True`。1つ欠けたら `False`。半分"
                    "だけ開く門はない。"
                ),
            ),
            alt=line(
                pt_br="Um portão com duas fechaduras em fila só abre para quem traz as duas chaves.",
                en="A gate with two locks in a row opens only for the visitor carrying both keys.",
                ja="鍵穴が2つ並んだ門が、両方の鍵を持つ人にだけ開く。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p27_and_or_not",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="or aceita uma",
                en="or Takes One",
                ja="or は片方でいい",
            ),
            caption=line(
                pt_br=(
                    "`has_card or has_key` já é `True` com uma das duas! Com as duas também! Só dá `False` se "
                    "não tiver nenhuma!"
                ),
                en=(
                    "`has_card or has_key` is already `True` with one of them! With both too! It's only `False` "
                    "with none!"
                ),
                ja=(
                    "`has_card or has_key` は、どっちか1つで `True`！両方でも `True`！`False` になるのは、どっち"
                    "もないときだけ！"
                ),
            ),
            alt=line(
                pt_br="Uma parede com duas portas lado a lado deixa passar quem tem qualquer uma das chaves.",
                en="A wall with two side-by-side doors lets a visitor through with either key.",
                ja="横に並んだ2つのドア。どちらの鍵でも通れる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p28_and_or_not",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="not é do contra",
                en="not Says the Opposite",
                ja="not はあまのじゃく",
            ),
            caption=line(
                pt_br=(
                    "`not banned` vira do avesso: `False` vira `True`! E dá pra juntar tudo: `has_card and not "
                    "banned`!"
                ),
                en=(
                    "`not banned` flips it: `False` becomes `True`! And you can combine it all: `has_card and "
                    "not banned`!"
                ),
                ja=(
                    "`not banned` はひっくり返す。`False` が `True` に！全部まとめて `has_card and not banned` も"
                    "できるよ！"
                ),
            ),
            alt=line(
                pt_br="Uma catraca vira um crachá vermelho e só deixa passar quem não tem um.",
                en="A turnstile flips a red badge over and lets in only the visitor who does not have one.",
                ja="改札が赤いバッジを裏返し、バッジのない人だけを通す。",
            ),
        ),
    ),
)

LIST_INDEX_ENTRY = GlossaryEntry(
    note_id=NOTE_LIST_INDEX,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Lista e índice",
        en="List and Index",
        ja="リストとインデックス",
    ),
    summary=line(
        pt_br="Uma lista guarda várias coisas em ordem. O índice é o número da posição, e a contagem começa no zero.",
        en="A list keeps many things in order. The index is the position number, and counting starts at zero.",
        ja="リストは、いろいろな物を順番にしまう。インデックスは場所の番号で、0から数える。",
    ),
    key_syntax="<list> = [<item>, <item>]\n<list>[<position>]",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p29_list_index",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Todo mundo na fila",
                en="Everybody in Line",
                ja="みんな並んで",
            ),
            caption=line(
                pt_br=(
                    'Uma lista é uma fila com nome! `queue = ["Mia", "Leo", "Zoe"]` põe três gatinhos numa '
                    "variável só, e ninguém fura!"
                ),
                en=(
                    'A list is a line with a name! `queue = ["Mia", "Leo", "Zoe"]` puts three kittens in one '
                    "variable, and nobody cuts!"
                ),
                ja=(
                    'リストは、名前のついた列！`queue = ["Mia", "Leo", "Zoe"]` で、子ネコ3匹が1つの変数に。割り込'
                    "み禁止！"
                ),
            ),
            alt=line(
                pt_br="Três gatinhos fazem fila num caminho que começa na porta de uma casa.",
                en="Three kittens queue on a path that starts at a front door.",
                ja="玄関から始まる道に、子ネコが3匹並んでいる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p30_list_index",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O primeiro é o zero",
                en="The First One Is Zero",
                ja="最初は0番",
            ),
            caption=line(
                pt_br="O índice conta passos a partir da porta. O primeiro não deu nenhum: `queue[0]` é `\"Mia\"`.",
                en="The index counts steps from the door. The first one took none: `queue[0]` is `\"Mia\"`.",
                ja="インデックスは玄関からの歩数。最初の子は1歩も歩いていない。`queue[0]` は `\"Mia\"`。",
            ),
            alt=line(
                pt_br="O primeiro gatinho ainda está na porta, de pijama, sem nenhuma pegada atrás dele.",
                en="The first kitten is still at the door in pajamas, with zero footprints behind it.",
                ja="先頭の子ネコはパジャマのまま玄関にいて、足あとは1つもない。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p31_list_index",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="A coroa errada",
                en="The Wrong Crown",
                ja="まちがえた王冠",
            ),
            caption=line(
                pt_br=(
                    "Pediu `queue[1]`? Vem o segundo! E `queue[3]`? São três gatinhos: zero, um e dois! O três "
                    "não existe, dá `IndexError`!"
                ),
                en=(
                    "Asked for `queue[1]`? You get the second! And `queue[3]`? Three kittens: zero, one and two! "
                    "There's no three: `IndexError`!"
                ),
                ja="`queue[1]` だと2番目が来る！`queue[3]` は？子ネコは0、1、2の3匹。3番はいないから `IndexError`！",
            ),
            alt=line(
                pt_br="Uma ajudante conta uma pegada e põe a coroa de ouro no segundo gatinho, com confete caindo.",
                en=(
                    "A helper counts one footprint and puts the gold crown on the second kitten by mistake, "
                    "confetti falling."
                ),
                ja="係の子が足あとを1つ数えて、2番目の子ネコに金の王冠をかぶせてしまう。紙ふぶきが舞う。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p32_list_index",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="De trás pra frente",
                en="From the Back",
                ja="うしろから",
            ),
            caption=line(
                pt_br=(
                    "Não sabe o tamanho da fila? `queue[-1]` é o último! A lista tem porta dos fundos! E a da "
                    "frente continua sendo o zero!"
                ),
                en=(
                    "Don't know how long the line is? `queue[-1]` is the last one! The list has a back door! And "
                    "the front one is still zero!"
                ),
                ja="列の長さがわからない？`queue[-1]` で最後の子！リストには裏口があるの！正面はずっと0番！",
            ),
            alt=line(
                pt_br="A ajudante não conta pegada nenhuma, e a coroa vai para o gatinho de pijama.",
                en="The helper counts no footprints at all and the crown lands on the kitten in pajamas.",
                ja="係の子が足あと0を確かめて、王冠はパジャマの子ネコの頭に。",
            ),
        ),
    ),
)

SLICE_ENTRY = GlossaryEntry(
    note_id=NOTE_SLICE,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Fatia de lista",
        en="List Slice",
        ja="リストのスライス",
    ),
    summary=line(
        pt_br="Uma fatia copia um pedaço da lista. Ela começa no primeiro número e para antes do segundo.",
        en="A slice copies a piece of the list. It starts at the first number and stops before the second.",
        ja="スライスはリストの一部をコピーする。最初の番号から始まり、2つ目の番号の手前で止まる。",
    ),
    key_syntax="<list>[<start>:<stop>]",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p33_slice",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Um pedaço da fila",
                en="A Piece of the Line",
                ja="列のひと切れ",
            ),
            caption=line(
                pt_br="Um índice pega um só! Quer vários de uma vez? Passa a faca: `queue[0:2]` é um pedaço da lista!",
                en=(
                    "One index takes just one! Want several at once? Use the knife: `queue[0:2]` is a piece of "
                    "the list!"
                ),
                ja="インデックス1つで取れるのは1つだけ！まとめてほしい？包丁の出番。`queue[0:2]` でリストのひと切れ！",
            ),
            alt=line(
                pt_br="Um pão cortado em fatias, cada uma com o desenho de um jogador diferente.",
                en="A loaf of bread is cut into slices, each slice with a different player icon baked in.",
                ja="スライスされた食パン。1枚ずつ、違うプレイヤーのマークが焼きついている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p34_slice",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Para antes",
                en="It Stops Before",
                ja="手前で止まる",
            ),
            caption=line(
                pt_br=(
                    "O primeiro número entra. O segundo, não. `queue[0:2]` traz as posições 0 e 1, e a conta é "
                    "fácil: 2 menos 0, dois itens."
                ),
                en=(
                    "The first number is in. The second is not. `queue[0:2]` brings positions 0 and 1. The math "
                    "is easy: 2 minus 0, two items."
                ),
                ja="最初の番号は入る。2つ目は入らない。`queue[0:2]` は0番と1番。計算は簡単、2引く0で2つ。",
            ),
            alt=line(
                pt_br="Uma porteira marca o começo e outra marca o fim; a segunda fecha antes da terceira fatia.",
                en="One gate marks where to start and a second marks where to stop, closing before the third slice.",
                ja="始まりの門と終わりの門。2つ目の門は、3枚目の手前で閉まる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p35_slice",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Quem ficou de fora",
                en="Who Got Left Out",
                ja="外に残った子",
            ),
            caption=line(
                pt_br=(
                    "Queria três e vieram dois? A faca parou cedo! O pudim é a posição 2, e o 2 era o lugar de "
                    "parar!"
                ),
                en=(
                    "Wanted three and got two? The knife stopped early! Pudding is position 2, and 2 was the "
                    "place to stop!"
                ),
                ja="3枚ほしかったのに2枚？包丁が早く止まったの！プリンは2番。その2番が、止まる場所だった！",
            ),
            alt=line(
                pt_br="Uma fatia com um pudim ficou do lado de fora, ao lado de uma moldura de bronze vazia.",
                en="A slice with a pudding icon is left outside beside an empty bronze picture frame.",
                ja="プリンのマークの1枚が、からっぽの銅の額の横に取り残されている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p36_slice",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="A lista continua inteira",
                en="The List Stays Whole",
                ja="リストはそのまま",
            ),
            caption=line(
                pt_br=(
                    "Fatiar copia, não arranca. Depois de `queue[1:3]`, a `queue` ainda tem todo mundo. O começo "
                    "também não precisa ser zero."
                ),
                en=(
                    "Slicing copies, it doesn't tear off. After `queue[1:3]`, `queue` still has everyone. The "
                    "start doesn't have to be zero either."
                ),
                ja=(
                    "スライスはコピー。切り取るわけじゃない。`queue[1:3]` のあとも `queue` には全員いる。始まりも"
                    "0でなくていい。"
                ),
            ),
            alt=line(
                pt_br=(
                    "A segunda porteira anda um lugar, três fatias ocupam três molduras, e o pão inteiro "
                    "continua atrás delas."
                ),
                en=(
                    "The second gate moves one place, three slices sit in three frames, and the whole loaf is "
                    "still there behind them."
                ),
                ja="2つ目の門が1つ動き、3枚が3つの額に収まる。うしろには、まるごとのパンがそのままある。",
            ),
        ),
    ),
)

APPEND_ENTRY = GlossaryEntry(
    note_id=NOTE_APPEND,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="append com filtro",
        en="append with a Filter",
        ja="append とフィルター",
    ),
    summary=line(
        pt_br="`append` põe um item no fim de uma lista. Dentro de um `if`, só entra quem passa na pergunta.",
        en="`append` puts an item at the end of a list. Inside an `if`, only those who pass the question get in.",
        ja="`append` はリストの最後に1つ追加する。`if` の中に置けば、条件に合ったものだけが入る。",
    ),
    key_syntax="<list> = []\nfor <item> in <items>:\n    if <condition>:\n        <list>.append(<item>)",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p37_append",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Uma fila enorme",
                en="A Very Long Line",
                ja="ながい列",
            ),
            caption=line(
                pt_br=(
                    "Aqui tem a fila de todo mundo e, do lado, uma fila de cadeiras vazias! `guests = []` é "
                    "isso: uma lista esperando gente!"
                ),
                en=(
                    "Here's the line with everybody and, next to it, a row of empty chairs! That's `guests = "
                    "[]`: a list waiting for people!"
                ),
                ja="みんなの列の横に、空っぽのいすの列！それが `guests = []`。人を待ってるリストだよ！",
            ),
            alt=line(
                pt_br="Uma fila comprida de gatinhos espera do lado de fora de uma festa, ao lado de cadeiras vazias.",
                en="A long line of kittens waits outside a party, next to an empty row of chairs.",
                ja="パーティーの外に子ネコの長い列。その横には、空っぽのいすが並ぶ。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p38_append",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O segurança é o if",
                en="The Bouncer Is the if",
                ja="警備員は if",
            ),
            caption=line(
                pt_br=(
                    "O `for` chama um por vez. O `if` faz a pergunta: `if tickets > 0:`. Quem não passa segue a "
                    "vida, e a lista nem fica sabendo."
                ),
                en=(
                    "The `for` calls one at a time. The `if` asks the question: `if tickets > 0:`. Those who "
                    "fail move on; the list never knows."
                ),
                ja=(
                    "`for` が1人ずつ呼び、`if` が質問する。`if tickets > 0:`。通らなかった人のことは、リストは知"
                    "らないまま。"
                ),
            ),
            alt=line(
                pt_br=(
                    "Um gatinho segurança, de óculos escuros, confere se cada convidado traz um controle de "
                    "videogame."
                ),
                en="A doorman kitten in sunglasses checks if each guest is holding a game controller.",
                ja="サングラスの警備員の子ネコが、お客さんがゲームのコントローラーを持っているか確かめる。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p39_append",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="append abre a porta",
                en="append Opens the Door",
                ja="append が入口",
            ),
            caption=line(
                pt_br=(
                    "`guests.append(tickets)` senta a pessoa na próxima cadeira livre! Sempre no fim, um por "
                    "vez! E sem `=`, que a lista já é ela mesma!"
                ),
                en=(
                    "`guests.append(tickets)` seats the guest in the next free chair! Always at the end, one at "
                    "a time! And no `=`: the list changes itself!"
                ),
                ja=(
                    "`guests.append(tickets)` で、次の空いてるいすへ！いつも最後に、1人ずつ！`=` はいらない。リス"
                    "ト自身が変わるから！"
                ),
            ),
            alt=line(
                pt_br=(
                    "Quem tem controle entra um por vez e ocupa a próxima cadeira livre; os outros conversam com "
                    "um guarda."
                ),
                en=(
                    "Guests with a controller enter one at a time and take the next free chair, while the others "
                    "chat with a guard."
                ),
                ja="コントローラーを持つ子が1匹ずつ入り、次のいすに座る。ほかの子は警備員とおしゃべり。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p40_append",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Quantos e quem",
                en="How Many and Who",
                ja="何人と、だれ",
            ),
            caption=line(
                pt_br=(
                    "`len(guests)` diz quantos entraram. A soma também diria. Mas só a lista ainda sabe quem "
                    "são. E a fila lá fora continua igual."
                ),
                en=(
                    "`len(guests)` says how many got in. A sum would too. But only the list still knows who they "
                    "are. And the line outside is unchanged."
                ),
                ja=(
                    "`len(guests)` は入った人数。それは足し算でもわかる。でも、だれなのかを知っているのはリストだ"
                    "け。外の列はそのまま。"
                ),
            ),
            alt=line(
                pt_br="O segurança conta as cadeiras ocupadas, e a fila do lado de fora não mudou.",
                en="The doorman counts the filled chairs, and the line outside has not changed.",
                ja="警備員が埋まったいすを数える。外の列は変わっていない。",
            ),
        ),
    ),
)

DICT_ENTRY = GlossaryEntry(
    note_id=NOTE_DICT,
    arc=ARC_INDEX_CH01,
    title=line(pt_br='Dicionário', en='Dictionary', ja='辞書'),
    summary=line(
        pt_br=(
            'Um dicionário guarda pares de etiqueta e valor entre `{` e `}`. Você pega o valor pelo nome da '
            'etiqueta, entre aspas, nunca pela posição.'
        ),
        en=(
            'A dictionary keeps pairs of label and value between `{` and `}`. You get a value by the name of its '
            'label, in quotes, never by position.'
        ),
        ja=(
            '辞書は `{` と `}` の間に、ラベルと値のペアをしまう。値は場所ではなく、'
            '引用符で囲んだラベルの名前で取り出す。'
        ),
    ),
    key_syntax='<dict> = {"<key>": <value>, "<key>": <value>}\n<dict>["<key>"]',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p41_dict",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(pt_br='Gaveta com etiqueta', en='A Labeled Drawer', ja='ラベルつきの引き出し'),
            caption=line(
                pt_br=(
                    'Lista é fila! Dicionário é gaveta com etiqueta! Em `{"name": "Mia"}`, a etiqueta é `"name"`, e '
                    'o que tem dentro é `"Mia"`!'
                ),
                en=(
                    'A list is a queue! A dictionary is a drawer with a label! In `{"name": "Mia"}`, the label is '
                    '`"name"` and what\'s inside is `"Mia"`!'
                ),
                ja=(
                    'リストは行列！辞書はラベルつきの引き出し！`{"name": "Mia"}` なら、ラベルは `"name"`、中身は '
                    '`"Mia"`！'
                ),
            ),
            alt=line(
                pt_br='A gatinha cola etiquetas coloridas nas três gavetas de uma cômoda.',
                en='The kitten sticks colorful labels on the three drawers of a dresser.',
                ja='子ネコが、たんすの3つの引き出しにカラフルなラベルを貼っている。',
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p42_dict",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br='Os dois-pontos separam', en='The Colon Splits Them', ja='コロンで分ける'),
            caption=line(
                pt_br=(
                    'Em `"age": 3`, à esquerda dos dois-pontos fica a etiqueta, e à direita, o valor. A vírgula '
                    'separa uma gaveta da outra.'
                ),
                en=(
                    'In `"age": 3`, the label sits left of the colon and the value sits right of it. The comma '
                    'separates one drawer from the next.'
                ),
                ja='`"age": 3` では、コロンの左がラベル、右が値。コンマは引き出しと引き出しの区切り。',
            ),
            alt=line(
                pt_br='A gatinha aponta para os dois-pontos entre uma etiqueta e uma gaveta aberta com o número 3.',
                en='The kitten points at the colon between a label and an open drawer holding the number 3.',
                ja='子ネコが、ラベルと3の入った開いた引き出しの間のコロンを指さしている。',
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p43_dict",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(pt_br='Chama pelo nome', en='Call It by Name', ja='名前で呼ぶ'),
            caption=line(
                pt_br=(
                    '`cat["toys"]` abre a gaveta dos brinquedos. Não importa se ela é a primeira ou a terceira: o '
                    'nome acha!'
                ),
                en=(
                    '`cat["toys"]` opens the toys drawer. It doesn\'t matter if it\'s first or third: the name '
                    'finds it!'
                ),
                ja='`cat["toys"]` でおもちゃの引き出しが開く。1番目でも3番目でも関係ない。名前で見つかる！',
            ),
            alt=line(
                pt_br='A gatinha chama um nome para a cômoda, e uma única gaveta pula aberta.',
                en='The kitten calls a name at the dresser, and a single drawer pops open.',
                ja='子ネコがたんすに名前を呼ぶと、引き出しが1つだけ飛び出す。',
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p44_dict",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(pt_br='Número não abre gaveta', en="Numbers Don't Open Drawers", ja='番号では開かない'),
            caption=line(
                pt_br='`cat[2]` dá `KeyError: 2`: não existe gaveta chamada 2. Número de posição é coisa de lista!',
                en='`cat[2]` gives `KeyError: 2`: there is no drawer called 2. Position numbers are a list thing!',
                ja='`cat[2]` は `KeyError: 2`。「2」という引き出しはない。場所の番号はリストのやり方！',
            ),
            alt=line(
                pt_br='A gatinha puxa uma gaveta com o número 2, e de dentro voa um papel escrito KeyError.',
                en='The kitten pulls a drawer marked 2, and a slip of paper reading KeyError flies out.',
                ja='子ネコが2と書かれた引き出しを引くと、KeyErrorと書かれた紙が飛び出す。',
            ),
        ),
    ),
)


LIST_OF_DICTS_ENTRY = GlossaryEntry(
    note_id=NOTE_LIST_OF_DICTS,
    arc=ARC_INDEX_CH01,
    title=line(pt_br='Lista de dicionários', en='List of Dictionaries', ja='辞書のリスト'),
    summary=line(
        pt_br=(
            'Uma lista pode guardar dicionários, um atrás do outro. O `for` pega um por vez e abre sempre a mesma '
            'chave. A linha de dentro vai recuada.'
        ),
        en=(
            'A list can hold dictionaries, one after another. The `for` takes one at a time and always opens the '
            'same key. The line inside is indented.'
        ),
        ja='リストには辞書も並べて入れられる。`for` は1つずつ取り出して、いつも同じキーを開ける。中の行は字下げする。',
    ),
    key_syntax='<list> = [{"<key>": <value>}, {"<key>": <value>}]\nfor <item> in <list>:\n    <item>["<key>"]',
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p45_list_of_dicts",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(pt_br='Uma pilha de fichas', en='A Stack of Cards', ja='カードの山'),
            caption=line(
                pt_br=(
                    'Uma lista em que cada item é uma ficha, todas com as mesmas gavetas! Uma ficha por pessoa, uma '
                    'em cima da outra!'
                ),
                en=(
                    'A list where every item is a card, all with the same drawers! One card per person, one on top '
                    'of the other!'
                ),
                ja='どの項目もカードのリスト。どれも同じ引き出しつき！1人1枚、上に重ねて！',
            ),
            alt=line(
                pt_br='A gatinha equilibra uma pilha alta de fichas iguais, cada uma com as mesmas três etiquetas.',
                en='The kitten balances a tall stack of identical cards, each with the same three labels.',
                ja='子ネコが、同じ3つのラベルがついたカードの高い山を支えている。',
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p46_list_of_dicts",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(pt_br='O for vira a ficha', en='The for Turns the Card', ja='for がめくる'),
            caption=line(
                pt_br='`for cat in cats:` pega uma ficha por vez e chama ela de `cat`. Na volta seguinte, é a próxima.',
                en=(
                    "`for cat in cats:` takes one card at a time and calls it `cat`. On the next turn, it's the "
                    'next one.'
                ),
                ja='`for cat in cats:` はカードを1枚ずつ取り出して `cat` と呼ぶ。次の回は、次のカード。',
            ),
            alt=line(
                pt_br='A gatinha tira a ficha de cima da pilha e a segura na frente do rosto.',
                en='The kitten takes the top card off the stack and holds it up in front of its face.',
                ja='子ネコが山の一番上のカードを取って、顔の前にかかげている。',
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p47_list_of_dicts",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(pt_br='Sempre a mesma gaveta', en='Always the Same Drawer', ja='いつも同じ引き出し'),
            caption=line(
                pt_br=(
                    'Dentro do `for`, `cat["toys"]` abre a gaveta da ficha da vez. A linha vai recuada, 4 espaços: '
                    'assim ela é do `for`!'
                ),
                en=(
                    'Inside the `for`, `cat["toys"]` opens the drawer of the current card. The line is indented 4 '
                    "spaces: that's how it belongs to the `for`!"
                ),
                ja=(
                    '`for` の中で、`cat["toys"]` が今のカードの引き出しを開ける。行は4スペース字下げ。それで `for` '
                    'のものになる！'
                ),
            ),
            alt=line(
                pt_br='A gatinha abre a mesma gaveta em cada ficha que passa e joga uma moeda num cofrinho.',
                en='The kitten opens the same drawer on every card that goes by and drops a coin into a piggy bank.',
                ja='子ネコが、通るカードごとに同じ引き出しを開けて、貯金箱にコインを入れている。',
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p48_list_of_dicts",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(pt_br='Lado a lado', en='Side by Side', ja='並べてみると'),
            caption=line(
                pt_br=(
                    'Com a pilha inteira, aparece o que uma ficha sozinha escondia: fichas quase iguais, em que só '
                    'o número do nome muda.'
                ),
                en=(
                    'With the whole stack, you see what a single card was hiding: nearly identical cards where only '
                    'the number in the name changes.'
                ),
                ja='山全体を見ると、1枚では見えなかったものが見える。名前の番号だけがちがう、ほとんど同じカード。',
            ),
            alt=line(
                pt_br='Fichas espalhadas lado a lado num varal, e a gatinha percebe que todas são quase iguais.',
                en="Cards hung side by side on a clothesline, and the kitten notices they're all nearly the same.",
                ja='物干しロープにカードが並び、子ネコはどれもほとんど同じだと気づく。',
            ),
        ),
    ),
)


FUNCTION_ENTRY = GlossaryEntry(
    note_id=NOTE_FUNCTION,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Função e return",
        en="Functions and return",
        ja="関数と return",
    ),
    summary=line(
        pt_br=(
            "Uma função é código com nome: você ensina uma vez e chama quantas vezes quiser. O que ela recebe vai "
            "entre parênteses, e o `return` devolve o resultado."
        ),
        en=(
            "A function is code with a name: you teach it once and call it as often as you like. What it takes "
            "goes in the parentheses, and `return` gives the result back."
        ),
        ja=(
            "関数は、名前のついたコード。一度教えれば、何度でも呼べる。受け取るものはかっこの中、"
            "結果は `return` で返す。"
        ),
    ),
    key_syntax="def <name>(<input>):\n    <code>\n    return <result>\n\n<variable> = <name>(<value>)",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p49_function",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Nove cópias",
                en="Nine Copies",
                ja="コピー9個",
            ),
            caption=line(
                pt_br=(
                    "Copiar e colar cria nove filhos iguais! Um dia a regra muda, você conserta oito, e o nono "
                    "adoece sozinho!"
                ),
                en=(
                    "Copy and paste makes nine identical kids! One day the rule changes, you fix eight, and the "
                    "ninth gets sick alone!"
                ),
                ja="コピペは、そっくりな子が9人！ルールが変わって8人直しても、9人目がひとりで病気になる！",
            ),
            alt=line(
                pt_br=(
                    "Nove máquinas iguais em fila; uma delas esconde uma engrenagem vermelha errada, e a gatinha "
                    "se assusta."
                ),
                en="Nine identical machines stand in a row; one hides a wrong red gear, and the kitten is startled.",
                ja="同じ機械が9台並び、1台にまちがった赤い歯車がかくれていて、子ネコがびっくりしている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p50_function",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Ensina uma vez",
                en="Teach It Once",
                ja="一度だけ教える",
            ),
            caption=line(
                pt_br=(
                    "`def feed(cats):` cria a função: o nome é `feed`, e `cats` é o que ela recebe! O que é dela "
                    "vai recuado, embaixo!"
                ),
                en=(
                    "`def feed(cats):` creates the function: its name is `feed`, and `cats` is what it takes! Its "
                    "code goes below, indented!"
                ),
                ja="`def feed(cats):` で関数ができる。名前は `feed`、受け取るのは `cats`！中身は下に字下げして書く！",
            ),
            alt=line(
                pt_br=(
                    "A gatinha monta uma única máquina, com um funil de entrada em cima, um botão e uma saída "
                    "embaixo."
                ),
                en=(
                    "The kitten builds a single machine with one hopper on top, one button and one exit chute at "
                    "the bottom."
                ),
                ja="子ネコが機械を1台だけ組み立てる。上に入り口、ボタンが1つ、下に出口。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p51_function",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="Chama pelo nome",
                en="Call It by Name",
                ja="名前で呼ぶ",
            ),
            caption=line(
                pt_br=(
                    "`feed(cats)` põe a máquina pra trabalhar! Troca o que entra, e a receita continua a mesma! "
                    "Curou uma, curou todas!"
                ),
                en=(
                    "`feed(cats)` puts the machine to work! Change what goes in and the recipe stays the same! Fix "
                    "it once, fixed for all!"
                ),
                ja="`feed(cats)` で機械が動く！入れるものを変えても、作り方は同じ！1つ直せば、全部直る！",
            ),
            alt=line(
                pt_br="Cestos passam um de cada vez pela mesma máquina, e a gatinha aperta o botão.",
                en="Baskets go one by one through the same machine while the kitten presses the button.",
                ja="かごが1つずつ同じ機械を通り、子ネコがボタンを押している。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p52_function",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="Devolver não é gritar",
                en="Returning Isn't Shouting",
                ja="返すのと叫ぶのはちがう",
            ),
            caption=line(
                pt_br=(
                    "`return` põe o resultado na sua mão e encerra a função! `print` só grita o número: quem "
                    "chamou fica com `None`!"
                ),
                en=(
                    "`return` puts the result in your hand and ends the function! `print` only shouts it: the "
                    "caller is left with `None`!"
                ),
                ja="`return` は結果を手に渡して、関数を終える！`print` は叫ぶだけ。呼んだ人に残るのは `None`！",
            ),
            alt=line(
                pt_br=(
                    "O resultado desliza da saída da máquina para as patas da gatinha; ao lado, um megafone fica "
                    "desligado da tomada."
                ),
                en=(
                    "The result slides out of the machine's chute into the kitten's paws; beside it, a megaphone "
                    "is left unplugged."
                ),
                ja="結果が機械の出口から子ネコの手にすべり落ちる。横のメガホンはコンセントが抜けている。",
            ),
        ),
    ),
)


SCOPE_ENTRY = GlossaryEntry(
    note_id=NOTE_SCOPE,
    arc=ARC_INDEX_CH01,
    title=line(
        pt_br="Escopo",
        en="Scope",
        ja="スコープ",
    ),
    summary=line(
        pt_br=(
            "O que nasce dentro da função só existe lá dentro, enquanto ela roda. Do lado de fora, guarde em uma "
            "variável o que o `return` entrega."
        ),
        en=(
            "What is born inside a function only exists in there, while it runs. On the outside, store in a "
            "variable what `return` hands over."
        ),
        ja="関数の中で生まれたものは、動いている間、その中にだけある。外では、`return` が渡すものを変数に入れる。",
    ),
    key_syntax="def <name>():\n    <inside> = <value>\n    return <inside>\n\n<outside> = <name>()",
    slides=(
        MangaPanelSlide(
            image_tag="manga ch01_p53_scope",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Porta fechada",
                en="Closed Door",
                ja="閉じたドア",
            ),
            caption=line(
                pt_br=(
                    "O que nasce na função fica na função! Igual pia de copa: lá dentro é um drama, e aqui fora "
                    "ninguém sabe da louça!"
                ),
                en=(
                    "What's born in the function stays in the function! Like a kitchen sink: drama inside, and "
                    "nobody outside knows!"
                ),
                ja="関数で生まれたものは関数の中！給湯室の流しと同じ。中は大さわぎ、外はだれも知らない！",
            ),
            alt=line(
                pt_br="Numa cozinha minúscula de porta fechada, a gatinha lava uma montanha de louça.",
                en="Inside a tiny kitchen with the door closed, the kitten washes a mountain of dishes.",
                ja="ドアの閉まった小さなキッチンで、子ネコが山のような皿を洗っている。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p54_scope",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Aqui fora não tem",
                en="Not Out Here",
                ja="外にはない",
            ),
            caption=line(
                pt_br=(
                    "Pedir `dishes` do lado de fora dá `NameError`! Não sumiu: esse nome nunca existiu deste lado "
                    "da porta!"
                ),
                en=(
                    "Asking for `dishes` on the outside gives `NameError`! It isn't lost: that name never existed "
                    "on this side of the door!"
                ),
                ja="外で `dishes` を呼ぶと `NameError`！消えたんじゃない。ドアのこっち側には、最初からない名前なの！",
            ),
            alt=line(
                pt_br=(
                    "Do lado de fora, outra gatinha procura um prato e só encontra a porta fechada, com um ponto "
                    "de interrogação."
                ),
                en="Outside, another kitten looks for a dish and finds only the closed door, with a question mark.",
                ja="外では別の子ネコが皿を探しているが、閉じたドアと「？」しかない。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p55_scope",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_GRIN,
            heading=line(
                pt_br="A janelinha",
                en="The Little Hatch",
                ja="小さな窓",
            ),
            caption=line(
                pt_br="Só o `return` abre a janelinha! Ele passa o valor pra fora. O nome de dentro fica lá dentro!",
                en="Only `return` opens the hatch! It passes the value outside. The inside name stays inside!",
                ja="小さな窓を開けるのは `return` だけ！値を外に渡す。中の名前は、中に残るの！",
            ),
            alt=line(
                pt_br="Uma janelinha se abre na porta da cozinha, e uma pata entrega um prato limpo.",
                en="A serving hatch opens in the kitchen door and a paw passes out one clean dish.",
                ja="キッチンのドアの小窓が開き、手がきれいな皿を1枚差し出している。",
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch01_p56_scope",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXCITED,
            heading=line(
                pt_br="O seu pote",
                en="Your Own Jar",
                ja="自分の入れ物",
            ),
            caption=line(
                pt_br=(
                    "`clean = wash()` guarda o que saiu num pote seu! Dentro e fora, use dois nomes, e você nunca "
                    "confunde as salas!"
                ),
                en=(
                    "`clean = wash()` keeps what came out in a jar of yours! Two names, inside and outside, and "
                    "you never mix up the rooms!"
                ),
                ja="`clean = wash()` で、出てきたものを自分の入れ物に！中と外で名前を分ければ、部屋をまちがえない！",
            ),
            alt=line(
                pt_br="A gatinha de fora põe o prato num pote com uma etiqueta em branco e vai embora contente.",
                en="The kitten outside puts the dish in a jar with a blank tag and walks away happy.",
                ja="外の子ネコが、白いラベルの入れ物に皿を入れて、うれしそうに持っていく。",
            ),
        ),
    ),
)


CH01_ENTRIES: tuple[GlossaryEntry, ...] = (
    VARIABLE_TEXT_ENTRY,
    F_STRING_ENTRY,
    TEXT_METHODS_ENTRY,
    READ_ERROR_ENTRY,
    TYPES_INT_ENTRY,
    COMPARISON_ENTRY,
    AND_OR_NOT_ENTRY,
    LIST_INDEX_ENTRY,
    SLICE_ENTRY,
    APPEND_ENTRY,
    DICT_ENTRY,
    LIST_OF_DICTS_ENTRY,
    FUNCTION_ENTRY,
    SCOPE_ENTRY,
)
