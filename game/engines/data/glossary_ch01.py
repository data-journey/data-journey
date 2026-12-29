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
    NOTE_COMPARISON,
    NOTE_F_STRING,
    NOTE_READ_ERROR,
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

CH01_ENTRIES: tuple[GlossaryEntry, ...] = (
    VARIABLE_TEXT_ENTRY,
    F_STRING_ENTRY,
    TEXT_METHODS_ENTRY,
    READ_ERROR_ENTRY,
    TYPES_INT_ENTRY,
    COMPARISON_ENTRY,
    AND_OR_NOT_ENTRY,
)
