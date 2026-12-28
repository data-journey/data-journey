"""Chapter 1 Notebook notes and their Manga Guide slides (variable and text, f-string).

Pure data, as in `engines.data.glossary_ch00`. Each `alt` describes the art asked for in
`openspec/specs/story-script/ch01.md`; until the art exists, the panel shows a placeholder.
"""

from engines.challenges.shared.chapter_01 import ARC_INDEX_CH01
from engines.core.mentors import (
    EXPR_EXCITED,
    EXPR_EXPLAINING,
    EXPR_GRIN,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.glossary_model import NOTE_F_STRING, NOTE_VARIABLE_TEXT, GlossaryEntry, MangaPanelSlide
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

CH01_ENTRIES: tuple[GlossaryEntry, ...] = (VARIABLE_TEXT_ENTRY, F_STRING_ENTRY)
