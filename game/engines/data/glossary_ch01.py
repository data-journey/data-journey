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
    NOTE_F_STRING,
    NOTE_READ_ERROR,
    NOTE_TEXT_METHODS,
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
                pt_br="`strip()` corta as pontas",
                en="`strip()` Trims the Ends",
                ja="`strip()` ははしを切る",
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
                pt_br="`lower()` nivela as letras",
                en="`lower()` Levels the Letters",
                ja="`lower()` は高さをそろえる",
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

CH01_ENTRIES: tuple[GlossaryEntry, ...] = (
    VARIABLE_TEXT_ENTRY,
    F_STRING_ENTRY,
    TEXT_METHODS_ENTRY,
    READ_ERROR_ENTRY,
)
