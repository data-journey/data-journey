"""Roteiro do Capítulo 1: todas as falas dos desafios do Notebook, na ordem em que aparecem na tela."""

from engines.challenges.greeting_label.rules import (
    ERR_HARDCODED_NAME,
    ERR_LABEL_NOT_READ,
    ERR_NAME_WITHOUT_QUOTES,
    ERR_ONLY_STORED,
    ERR_OTHER_NAME,
    ERR_PYTHON,
    ERR_QUOTED_LABEL,
    ERR_STILL_VISITOR,
    ERR_TEXT_DIFFERS,
    LINE_NAME,
    LINE_PRINT,
)
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 1.1 A — Bom Dia, Quem? (variável e texto). Mentora: Lia (a Yara ainda não chegou).
GREETING_LABEL = ChallengeLines(
    title=line(
        pt_br="Bom Dia, Quem?",
        en="Good Morning, Who?",
        ja="おはよう、誰さん？",
    ),
    prompt=line(
        pt_br=(
            "O `greeting.py` chama todo mundo de VISITOR. Faça ele dizer o seu nome.\n"
            "Na linha 1, guarde o seu nome em `player_name`. Na linha 2, faça o `print` ler `player_name`.\n"
            "Clique em TESTAR: o código também precisa funcionar com outro nome."
        ),
        en=(
            "`greeting.py` calls everyone VISITOR. Make it say your name.\n"
            "On line 1, store your name in `player_name`. On line 2, make `print` read `player_name`.\n"
            "Click TEST: the code also has to work with another name."
        ),
        ja=(
            "`greeting.py` は誰でも VISITOR と呼ぶ。自分の名前を呼ばせよう。\n"
            "1行目で自分の名前を `player_name` にしまう。2行目で `print` に `player_name` を読ませる。\n"
            "「テスト」をクリック。別の名前でも動けば合格。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "Missão secreta! O `greeting.py` só sabe dizer VISITOR. Bota o seu nome num pote e faz o `print` ler. "
                "Se a Yara perguntar, eu tava regando a cafeteira!"
            ),
            en=(
                "Secret mission! `greeting.py` only knows how to say VISITOR. Put your name in a jar and make `print` "
                "read it. If Yara asks, I was watering the coffee machine!"
            ),
            ja=(
                "極秘ミッション！`greeting.py` は VISITOR しか言えないの。名前をビンに入れて、`print` に読ませて！"
                "ヤラに聞かれたら、私はコーヒーマシンに水やりしてたってことで！"
            ),
        ),
        concept=line(
            pt_br=(
                'Uma variável é uma etiqueta para um valor: `snack = "pudding"` guarda o texto na etiqueta `snack`.\n'
                "Com aspas, é texto. Sem aspas, é a etiqueta, e o Python usa o que ela guarda."
            ),
            en=(
                'A variable is a label for a value: `snack = "pudding"` stores the text under the label `snack`.\n'
                "With quotes, it is text. Without quotes, it is the label, and Python uses what it holds."
            ),
            ja=(
                '変数は、値につけるラベル。`snack = "pudding"` で、文字列を `snack` というラベルでしまう。\n'
                "引用符ありは文字列。引用符なしはラベルで、Python はその中身を使う。"
            ),
        ),
        example='snack = "pudding"\nprint("Today:", snack)\n# Today: pudding',
        controls=line(
            pt_br=(
                "Digitar: clique no pedaço editável e escreva · Montar com blocos: escolha uma peça para cada pedaço · "
                "TESTAR roda os 2 testes · Dica, se travar."
            ),
            en=(
                "Type: click the editable part and write · Build with blocks: pick a piece for each part · "
                "TEST runs both tests · Hint, if you get stuck."
            ),
            ja=(
                "入力する：編集できる部分をクリックして書く ・ ブロックで組む：部分ごとにブロックを選ぶ ・ "
                "「テスト」で2つのテストを実行 ・ 困ったらヒント。"
            ),
        ),
        note_id=None,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br=(
            "O código já roda! Ele só cumprimenta a pessoa errada, com muita confiança. Clica em TESTAR pra ver, "
            'depois mexe nos dois `"VISITOR"`!'
        ),
        en=(
            "The code already runs! It just greets the wrong person, very confidently. Click TEST to see it, "
            'then change both `"VISITOR"`!'
        ),
        ja=(
            "コードはもう動くよ！ただ、自信満々で人違いしてるの。まず「テスト」で見てみて、"
            'それから2つの `"VISITOR"` を直そう！'
        ),
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "São duas coisas! `player_name` é a etiqueta, colada por fora. O seu nome é o recheio, lá dentro. "
                "A linha 1 enche o pote. A linha 2 só precisa saber qual pote abrir!"
            ),
            en=(
                "They're two different things! `player_name` is the label, stuck on the outside. Your name is the "
                "filling, inside. Line 1 fills the jar. Line 2 just needs to know which jar to open!"
            ),
            ja=(
                "この2つは別ものだよ！`player_name` は外に貼るラベル。名前は中に入れるもの。"
                "1行目でビンに入れて、2行目は「どのビンを開けるか」を教えるだけ！"
            ),
        ),
        2: say(
            MENTOR_LIA,
            pt_br=(
                "Seu nome é texto: linha 1, com aspas! `player_name` é etiqueta: linha 2, sem aspas! "
                "Aspas querem dizer 'fala isso aqui, letra por letra'."
            ),
            en=(
                "Your name is text: line 1, with quotes! `player_name` is a label: line 2, no quotes! "
                "Quotes mean 'say exactly this, letter by letter'."
            ),
            ja=(
                "名前は文字列だから、1行目は引用符あり！`player_name` はラベルだから、2行目は引用符なし！"
                "引用符は「このまま一字一句読んで」って意味だよ。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! Na linha 1, troca o Bento por você:\n"
                '`player_name = "Bento"`\n'
                "A linha 2 começa assim, e você termina com a etiqueta:\n"
                '`print("Good morning,",`'
            ),
            en=(
                "Cheat sheet! On line 1, swap Bento for you:\n"
                '`player_name = "Bento"`\n'
                "Line 2 starts like this, and you finish it with the label:\n"
                '`print("Good morning,",`'
            ),
            ja=(
                "カンペ！1行目の Bento を自分の名前に変えてね：\n"
                '`player_name = "Bento"`\n'
                "2行目の始まりはこう。最後にラベルを入れて完成：\n"
                '`print("Good morning,",`'
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="Cada linha tem um trabalho: a 1 guarda, a 2 fala. Hoje as duas dizem VISITOR, cada uma por si.",
            en="Each line has one job: line 1 stores, line 2 speaks. Right now both say VISITOR, separately.",
            ja="1行目はしまう係、2行目はしゃべる係。今は別々に VISITOR って言ってるの。",
        ),
        step(
            LINE_NAME,
            pt_br="O que vai dentro do pote? O seu nome! É texto, então leva aspas dos dois lados.",
            en="What goes in the jar? Your name! It's text, so it gets quotes on both sides.",
            ja="ビンに入れるのは自分の名前！文字列だから、両側に引用符をつけてね。",
        ),
        step(
            LINE_PRINT,
            pt_br="Aqui vai a etiqueta: `player_name`, sem aspas. O `print` abre o pote e fala o que tiver dentro.",
            en="Here goes the label: `player_name`, no quotes. `print` opens the jar and says whatever is inside.",
            ja="ここはラベルの `player_name`、引用符なし。`print` がビンを開けて中身を読むよ。",
        ),
        step(
            pt_br="O 2º teste troca o recheio do pote. A etiqueta continua a mesma, então a linha 2 acerta. TESTAR!",
            en="The 2nd test swaps what's in the jar. The label stays the same, so line 2 gets it right. TEST!",
            ja="2つ目のテストは中身を入れ替えるの。ラベルは同じだから、2行目はそのままで正解。テスト！",
        ),
    ),
    feedback={
        ERR_STILL_VISITOR: line(
            pt_br="O pote ainda tem VISITOR dentro! Troca pelo seu nome na linha 1.",
            en="The jar still has VISITOR inside! Swap it for your name on line 1.",
            ja="ビンの中身がまだ VISITOR だよ！1行目を自分の名前に変えてね。",
        ),
        ERR_NAME_WITHOUT_QUOTES: line(
            pt_br=(
                "Faltaram as aspas no nome! O Python achou que era etiqueta, procurou o pote e voltou de mãos vazias."
            ),
            en=(
                "The name is missing its quotes! Python took it for a label, looked for the jar "
                "and came back empty-handed."
            ),
            ja="名前に引用符がないよ！Python がラベルだと思ってビンを探しに行って、手ぶらで帰ってきた。",
        ),
        ERR_ONLY_STORED: line(
            pt_br=(
                "Você já guardou um nome no pote, mas o `print` nem abriu! "
                'Na linha 2, troca `"VISITOR"` por `player_name`, sem aspas.'
            ),
            en=(
                "You already stored a name in the jar, but `print` never opened it! "
                'On line 2, swap `"VISITOR"` for `player_name`, no quotes.'
            ),
            ja=(
                "名前はもうビンに入ってるのに、`print` が開けてない！"
                '2行目の `"VISITOR"` を、引用符なしの `player_name` に変えてね。'
            ),
        ),
        ERR_HARDCODED_NAME: line(
            pt_br=(
                "Pra você, funcionou! Aí veio outra pessoa e ganhou o seu nome de presente. "
                "Na linha 2 vai a etiqueta, não o nome."
            ),
            en=(
                "It worked for you! Then someone else came along and got your name as a gift. "
                "Line 2 needs the label, not the name."
            ),
            ja=(
                "自分のときは成功！でも次に来た人まで同じ名前で呼ばれちゃった。"
                "2行目に入れるのは名前じゃなくて、ラベルだよ。"
            ),
        ),
        ERR_QUOTED_LABEL: line(
            pt_br=(
                "Ele leu a etiqueta em voz alta! Com aspas, `player_name` vira texto. Tira as aspas e ele abre o pote."
            ),
            en="It read the label out loud! With quotes, `player_name` is just text. Drop them and it opens the jar.",
            ja="ラベルをそのまま読み上げちゃった！引用符つきだとただの文字列。外せばビンを開けてくれるよ。",
        ),
        ERR_LABEL_NOT_READ: line(
            pt_br="O `print` passou reto pelo pote, nem olhou! Na linha 2, falta a etiqueta: `player_name`, sem aspas.",
            en=(
                "`print` walked right past the jar, not even a glance! "
                "Line 2 needs the label: `player_name`, no quotes."
            ),
            ja=(
                "`print` がビンを素通りしちゃった、見向きもしない！"
                "2行目にラベルの `player_name` を、引用符なしで入れてね。"
            ),
        ),
        ERR_OTHER_NAME: line(
            pt_br="O pote funciona! Só que o nome lá dentro não é o do seu crachá. Confere a linha 1, letra por letra.",
            en="The jar works! But the name inside isn't the one on your badge. Check line 1, letter by letter.",
            ja=("ビンはちゃんと動いてる！でも中の名前が、名札の名前と違うよ。1行目を一文字ずつ確認してね。"),
        ),
        ERR_TEXT_DIFFERS: line(
            pt_br=(
                "Quase! É só um espaço ou uma maiúscula. Compara Esperado e Saiu: cada `·` é um espaço. "
                "Eles se escondem bem!"
            ),
            en=(
                "So close! It's just a space or a capital letter. Compare Expected and Got: each `·` is a space. "
                "They're good at hiding!"
            ),
            ja=(
                "惜しい！違うのはスペースか、大文字・小文字だけ。「期待値」と「結果」を比べてみて。"
                "`·` はスペース。隠れるのがうまいの！"
            ),
        ),
        ERR_PYTHON: line(
            pt_br=(
                "Calma, nada quebrou! O Python só parou. Olha a linha no terminal: ele é dramático, mas dá o endereço!"
            ),
            en=(
                "Easy, nothing broke! Python just stopped. Check the line in the terminal: "
                "it's dramatic, but it gives directions!"
            ),
            ja=(
                "大丈夫、何も壊れてないよ！Python が止まっただけ。"
                "ターミナルの行を見て。大げさだけど、場所は教えてくれる！"
            ),
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="ELE LEU O POTE! O seu e o da outra pessoa! ...Se o café descafeinou agora, eu assumo a culpa!",
            en="IT READ THE JAR! Yours and the other person's! ...If the coffee just went decaf, I'll take the blame!",
            ja="ビンの中身、読んだーっ！別の人のもバッチリ！…今のでカフェインが抜けてたら、私のせいでいいよ！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Passou! Precisou de uma mãozinha? Ué, ninguém abre pote de palmito sem pedir ajuda!",
            en="It passed! Needed a hand? So what, nobody opens a pickle jar without asking for help!",
            ja="合格！ちょっと手を借りた？いいのいいの、固いビンのフタは誰だって人に頼むでしょ！",
        ),
    },
)
