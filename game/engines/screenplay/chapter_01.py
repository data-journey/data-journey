"""Roteiro do Capítulo 1: todas as falas dos desafios do Notebook, na ordem em que aparecem na tela."""

from engines.challenges.clean_name.rules import (
    ERR_LOOSE_METHOD,
    ERR_MISSING_CALL,
    ERR_NOT_LOWERCASE,
    ERR_QUOTED_NAME,
    ERR_STILL_SPACES,
    ERR_UNTOUCHED,
    LINE_FIRST_CLEANUP,
    LINE_SECOND_CLEANUP,
)
from engines.challenges.clean_name.rules import ERR_PYTHON as ERR_CLEAN_PYTHON
from engines.challenges.clean_name.rules import ERR_TEXT_DIFFERS as ERR_CLEAN_DIFFERS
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
from engines.challenges.read_error.rules import ERR_FIRST_NAME, ERR_NEW_NAME, ERR_SECOND_NAME
from engines.challenges.read_error.rules import ERR_PYTHON as ERR_READ_PYTHON
from engines.challenges.read_error.rules import ERR_TEXT_DIFFERS as ERR_READ_DIFFERS
from engines.challenges.read_error.rules import LINE_MESSAGE as LINE_READ_MESSAGE
from engines.challenges.read_error.rules import LINE_PRINT as LINE_READ_PRINT
from engines.challenges.welcome_message.rules import (
    ERR_GLUED_TEXT,
    ERR_MISSING_BRACES,
    ERR_MISSING_F,
    ERR_ONE_ACCOUNT,
    ERR_SAME_FOR_ALL,
    LINE_MESSAGE,
)
from engines.challenges.welcome_message.rules import ERR_PYTHON as ERR_WELCOME_PYTHON
from engines.challenges.welcome_message.rules import ERR_TEXT_DIFFERS as ERR_WELCOME_DIFFERS
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_F_STRING, NOTE_READ_ERROR, NOTE_TEXT_METHODS, NOTE_VARIABLE_TEXT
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
        note_id=NOTE_VARIABLE_TEXT,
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
            pt_br=(
                "O `print` passou reto pelo pote, nem olhou! Na linha 2, falta a etiqueta: `player_name`, sem "
                "aspas."
            ),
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
            pt_br=(
                "O pote funciona! Só que o nome lá dentro não é o do seu crachá. Confere a linha 1, letra por "
                "letra."
            ),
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

# Desafio 1.1 B — Bem-vindo, Fulano (f-string). Mentora: Yara; a Lia dá as dicas 1 e 3.
WELCOME_MESSAGE = ChallengeLines(
    title=line(
        pt_br="Bem-vindo, Fulano",
        en="Welcome, So-and-So",
        ja="ようこそ、〇〇さん",
    ),
    prompt=line(
        pt_br=(
            "O `welcome.py` manda a mesma mensagem para todo mundo. Faça cada conta receber o próprio nome.\n"
            "A linha 1 é do serviço: ele troca o nome a cada envio. "
            "Na linha 2, escreva uma f-string com `player_name`.\n"
            "Clique em TESTAR: a mesma linha precisa servir para 3 contas."
        ),
        en=(
            "`welcome.py` sends everyone the same message. Make each account get its own name.\n"
            "Line 1 belongs to the service: it swaps the name on every send. On line 2, write an f-string with "
            "`player_name`.\n"
            "Click TEST: the same line has to work for 3 accounts."
        ),
        ja=(
            "`welcome.py` は全員に同じメッセージを送る。アカウントごとに、その人の名前が届くようにしよう。\n"
            "1行目はサービスの担当。送るたびに名前が入れ替わる。2行目に `player_name` を使った f-string を書く。\n"
            "「テスト」をクリック。同じ1行が3つのアカウントで動けば合格。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "Toda conta nova recebe `Welcome, player!`. Ninguém se chama player. "
                "Primeiro vão três contas de teste. Se as três vierem certas, eu libero o envio."
            ),
            en=(
                "Every new account gets `Welcome, player!`. Nobody is called player. "
                "Three test accounts go first. If all three come out right, I approve the send."
            ),
            ja=(
                "新しいアカウントには全員 `Welcome, player!` が届く。player という名前の人はいないわ。"
                "まずはテスト用の3アカウント。3つとも正しければ、送信を許可する。"
            ),
        ),
        concept=line(
            pt_br=(
                "Uma f-string é um texto com um `f` antes das aspas. O que estiver entre chaves é trocado pelo valor.\n"
                "Sem o `f`, as chaves saem escritas. Sem as chaves, sai a palavra."
            ),
            en=(
                "An f-string is text with an `f` before the quotes. Whatever is in braces is replaced by its value.\n"
                "Without the `f`, the braces are printed. Without the braces, the word is printed."
            ),
            ja=(
                "f-string は、引用符の前に `f` をつけた文字列。波かっこの中が値に置きかわる。\n"
                "`f` がないと波かっこがそのまま出る。波かっこがないと単語がそのまま出る。"
            ),
        ),
        example='snack = "pudding"\nprint(f"Today: {snack}.")\n# Today: pudding.',
        controls=line(
            pt_br=(
                "Digitar: clique no pedaço editável e escreva · Montar com blocos: escolha a mensagem numa lista · "
                "TESTAR manda para as 3 contas · Dica, se travar."
            ),
            en=(
                "Type: click the editable part and write · Build with blocks: pick the message from a list · "
                "TEST sends it to the 3 accounts · Hint, if you get stuck."
            ),
            ja=(
                "入力する：編集できる部分をクリックして書く ・ ブロックで組む：リストからメッセージを選ぶ ・ "
                "「テスト」で3つのアカウントに送信 ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_F_STRING,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Testa antes de mexer. Quero que você veja o problema três vezes seguidas. Eu vi por um ano.",
        en="Test before you touch anything. I want you to see the problem three times in a row. I saw it for a year.",
        ja="触る前にテストして。同じ問題を3回続けて見てほしいの。私は1年見てきたから。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "É um cartão de festa com um buraco recortado! A frase fica parada, e o nome aparece pelo buraco. "
                "Troca o pote atrás do cartão, troca o nome!"
            ),
            en=(
                "It's a party card with a hole cut in it! The sentence stays put, and the name shows through the hole. "
                "Swap the jar behind the card and you swap the name!"
            ),
            ja=(
                "穴のあいたパーティーカードだよ！文はそのままで、穴から名前が見えるの。"
                "カードの裏のビンを替えれば、名前も替わる！"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "São duas marcas. Um `f` colado antes das aspas. Chaves em volta de `player_name`, dentro das aspas. "
                "Com uma só, não funciona."
            ),
            en=(
                "Two marks. An `f` right before the quotes. Braces around `player_name`, inside the quotes. "
                "One without the other does nothing."
            ),
            ja=(
                "印は2つ。引用符の直前に `f`。引用符の中で `player_name` を囲む波かっこ。"
                "片方だけでは動かないわ。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! É a mensagem de quem sobe de nível:\n"
                '`f"Level up, {player_name}!"`\n'
                "Agora faz a de boas-vindas. O `f` e as chaves ficam onde estão!"
            ),
            en=(
                "Cheat sheet! This is the level-up message:\n"
                '`f"Level up, {player_name}!"`\n'
                "Now make the welcome one. The `f` and the braces stay right where they are!"
            ),
            ja=(
                "カンペ！これはレベルアップのメッセージ：\n"
                '`f"Level up, {player_name}!"`\n'
                "これを「ようこそ」のメッセージにしてみて。`f` と波かっこの場所はそのまま！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="A linha 1 é o serviço enchendo o pote: cada conta entra com um nome. A gente nem encosta nela!",
            en="Line 1 is the service filling the jar: each account brings a name. We don't even touch it!",
            ja="1行目はサービスがビンに名前を入れてるところ。アカウントごとに違うの。ここは触らないよ！",
        ),
        step(
            LINE_MESSAGE,
            pt_br="Cola um `f` antes das aspas. É ele que avisa: 'essa frase tem buraco'!",
            en="Stick an `f` before the quotes. It's what says 'this sentence has a hole in it'!",
            ja="引用符の前に `f` をつけてね。「この文には穴があるよ」って合図なの！",
        ),
        step(
            LINE_MESSAGE,
            pt_br="No lugar de `player`, põe `{player_name}`, com as chaves. A vírgula e o ponto de exclamação ficam!",
            en="Where it says `player`, put `{player_name}`, braces and all. The comma and the exclamation mark stay!",
            ja="`player` のところに `{player_name}` を波かっこごと入れて。コンマとびっくりマークはそのまま！",
        ),
        step(
            pt_br="Uma frase, três contas. O teste troca o pote, e o buraco mostra o que tiver atrás. TESTAR!",
            en="One sentence, three accounts. The test swaps the jar, and the hole shows whatever is behind it. TEST!",
            ja="文は1つ、アカウントは3つ。テストがビンを替えて、穴から中身が見えるよ。テスト！",
        ),
    ),
    feedback={
        ERR_SAME_FOR_ALL: line(
            pt_br="Três contas, a mesma mensagem. O nome está em `player_name`, e a frase não usa.",
            en="Three accounts, one message. The name is in `player_name`, and the sentence doesn't use it.",
            ja="3つのアカウントに同じメッセージ。名前は `player_name` にあるのに、文が使っていないわ。",
        ),
        ERR_ONE_ACCOUNT: line(
            pt_br="Test_01 adorou. As outras duas também se chamam Test_01 agora. Use a variável, não o nome.",
            en="Test_01 loved it. The other two are also called Test_01 now. Use the variable, not the name.",
            ja="Test_01 は大喜び。残りの2つも Test_01 になったわ。名前ではなく、変数を使って。",
        ),
        ERR_MISSING_F: line(
            pt_br="As chaves saíram impressas. Falta o `f` antes das aspas: sem ele, chave é só enfeite.",
            en="The braces got printed. The `f` before the quotes is missing: without it, braces are decoration.",
            ja="波かっこがそのまま出たわ。引用符の前に `f` がない。`f` なしの波かっこは、ただの飾り。",
        ),
        ERR_MISSING_BRACES: line(
            pt_br="Saiu a palavra, não o nome. `player_name` vai entre chaves, sem aspas próprias.",
            en="That's the word, not the name. `player_name` goes in braces, with no quotes of its own.",
            ja="出たのは単語で、名前じゃない。`player_name` を波かっこで囲んで。専用の引用符はいらない。",
        ),
        ERR_GLUED_TEXT: line(
            pt_br=(
                "As três vieram certas. Mas são pedaços colados, e eu pedi uma frase só. "
                "Faz com `f` e chaves: na próxima mensagem você agradece."
            ),
            en=(
                "All three are right. But those are glued pieces, and I asked for a single sentence. "
                "Use `f` and braces: you'll thank me on the next message."
            ),
            ja=(
                "3つとも正しいわ。でも、それは切れ端の貼り合わせ。頼んだのは1つの文よ。"
                "`f` と波かっこで書いて。次のメッセージで感謝するから。"
            ),
        ),
        ERR_WELCOME_DIFFERS: line(
            pt_br="O texto não é o combinado. Compare Esperado e Saiu: cada `·` é um espaço. Vírgula também conta.",
            en="That's not the agreed text. Compare Expected and Got: each `·` is a space. Commas count too.",
            ja="決めた文と違うわ。「期待値」と「結果」を比べて。`·` はスペース。コンマも見るわよ。",
        ),
        ERR_WELCOME_PYTHON: line(
            pt_br="O Python parou na linha 2. Leia a frase no terminal antes de mexer. Ela diz o que falta.",
            en="Python stopped on line 2. Read the terminal before changing anything. It says what's wrong.",
            ja="Python が2行目で止まったわ。直す前にターミナルの文を読んで。何が足りないか書いてある。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Está certo. ...Vou ler de novo. Não é desconfiança. É que ficou bom.",
            en="It's right. ...I'm reading it again. It's not distrust. It's just good.",
            ja="正しいわ。…もう一度読む。疑ってるんじゃないの。よくできてるから。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Está certo. Você travou e chamou. Era essa a regra.",
            en="It's right. You got stuck and you called. That was the rule.",
            ja="正しいわ。詰まって、ちゃんと呼んだ。それがルールだったでしょ。",
        ),
    },
)

# Desafio 1.2 A — Espaço Espaço LUNA (métodos de texto). Mentora: Lia, com a Yara de costas a quatro metros.
CLEAN_NAME = ChallengeLines(
    title=line(
        pt_br="Espaço Espaço LUNA",
        en="Space Space LUNA",
        ja="スペース スペース LUNA",
    ),
    prompt=line(
        pt_br=(
            "O nome chega torto: espaço sobrando nas pontas e letra grande misturada. "
            "Arrume antes de a mensagem sair.\n"
            "Nas linhas 2 e 3, use `strip()` e `lower()` em `player_name`: um método por linha.\n"
            "Clique em TESTAR: as mesmas linhas precisam arrumar 3 nomes."
        ),
        en=(
            "The names arrive crooked: extra spaces around them and mixed capitals. "
            "Fix them before the message goes out.\n"
            "On lines 2 and 3, use `strip()` and `lower()` on `player_name`: one method per line.\n"
            "Click TEST: the same lines have to fix 3 names."
        ),
        ja=(
            "名前が崩れて届く。前後に余分なスペース、大文字と小文字はごちゃまぜ。送る前に直そう。\n"
            "2行目と3行目で、`player_name` に `strip()` と `lower()` を使う。1行に1つずつ。\n"
            "「テスト」をクリック。同じ行で3つの名前が直れば合格。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "A sua frase tá certinha! Torto é o que tinha dentro do pote. "
                "A Luna, o Rei do Pão e a Bia digitaram o nome desse jeito, e a gente mandou do jeito que veio."
            ),
            en=(
                "Your sentence is perfect! What was inside the jar is crooked. "
                "Luna, the Bread King and Bia typed their names like that, and we sent them exactly as they came."
            ),
            ja=(
                "文は完ぺき！崩れてたのは、ビンの中身のほう。"
                "ルナもパンの王さまもビアも、名前をああ入力してて、うちはそのまま送っちゃったの。"
            ),
        ),
        concept=line(
            pt_br=(
                "Método é uma ação que o texto já sabe fazer: ponto, nome da ação e parênteses.\n"
                "Ele devolve um texto novo. O antigo só muda se você guardar o novo no lugar dele."
            ),
            en=(
                "A method is something a text already knows how to do: a dot, the action's name and parentheses.\n"
                "It returns a new text. The old one only changes if you store the new one in its place."
            ),
            ja=(
                "メソッドは、文字列がもともとできる動作。点、動作の名前、かっこの順に書く。\n"
                "新しい文字列が返ってくる。元の変数は、しまい直さないと変わらない。"
            ),
        ),
        example=(
            'snack = "  PudDing "\nsnack = snack.strip()\n# snack: "PudDing"\n'
            'snack = snack.lower()\n# snack: "pudding"'
        ),
        controls=line(
            pt_br=(
                "Digitar: clique no pedaço editável e escreva · Tab troca de linha · "
                "Montar com blocos: escolha cada pedaço numa lista · TESTAR arruma os 3 nomes · Dica, se travar."
            ),
            en=(
                "Type: click the editable part and write · Tab changes line · "
                "Build with blocks: pick each part from a list · TEST fixes the 3 names · Hint, if you get stuck."
            ),
            ja=(
                "入力する：編集できる部分をクリックして書く ・ Tabで行を移動 ・ "
                "ブロックで組む：リストから選ぶ ・ 「テスト」で3つの名前を直す ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_TEXT_METHODS,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Aperta TESTAR do jeito que tá! Cada pontinho que aparecer é um espaço de penetra na festa!",
        en="Hit TEST just as it is! Every little dot you see is a space that crashed the party!",
        ja="まずはそのままテスト！出てくる点は、ぜんぶ勝手にまぎれこんだスペースだよ！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "É desembrulhar coisa frágil! Um método corta o plástico-bolha das duas pontas. "
                "O outro põe todas as letras na mesma altura. E guarda o resultado no pote!"
            ),
            en=(
                "It's unwrapping something fragile! One method trims the bubble wrap off both ends. "
                "The other brings every letter down to the same height. And put the result back in the jar!"
            ),
            ja=(
                "割れものの荷ほどきと同じ！片方のメソッドは、両はしのプチプチを切る。"
                "もう片方は、文字の高さをそろえる。できたものはビンに戻してね！"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "Variável, ponto, método, parênteses. Nessa ordem. "
                "`strip()` tira os espaços das pontas. `lower()` deixa tudo minúsculo. Uma linha para cada."
            ),
            en=(
                "Variable, dot, method, parentheses. In that order. "
                "`strip()` removes the spaces at both ends. `lower()` makes it all lowercase. One line each."
            ),
            ja=(
                "変数、点、メソッド、かっこ。この順番。"
                "`strip()` は前後のスペースを取る。`lower()` は全部小文字にする。1行に1つずつ。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! Foi assim que eu arrumei a senha do Wi-Fi:\n"
                "`password = password.strip()`\n"
                "`password = password.lower()`\n"
                "Agora faz com o `player_name`! O pedaço antes do `=` já tá pronto!"
            ),
            en=(
                "Cheat sheet! This is how I fixed the Wi-Fi password:\n"
                "`password = password.strip()`\n"
                "`password = password.lower()`\n"
                "Now do it with `player_name`! The part before the `=` is already there!"
            ),
            ja=(
                "カンペ！Wi-Fiのパスワードはこうやって直したよ：\n"
                "`password = password.strip()`\n"
                "`password = password.lower()`\n"
                "これを `player_name` でやってみて！`=` の左はもう書いてあるからね！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="A linha 1 é o nome do jeito que a pessoa digitou. Com luva, com sono, com o gato em cima!",
            en="Line 1 is the name just as the person typed it. In gloves, half asleep, with the cat on the keys!",
            ja="1行目は、本人が入力したままの名前。手袋でも、寝ぼけてても、ネコが乗っててもそのまま！",
        ),
        step(
            LINE_FIRST_CLEANUP,
            pt_br="Depois de `player_name`, põe `.strip()`. Ele corta os espaços das pontas e não toca no meio!",
            en="After `player_name`, add `.strip()`. It trims the spaces at both ends and never touches the middle!",
            ja="`player_name` のあとに `.strip()` をつけてね。前後のスペースだけ切って、真ん中には触らないよ！",
        ),
        step(
            LINE_SECOND_CLEANUP,
            pt_br="Aqui é a vez do `.lower()`. O nome já chegou sem espaço, porque a linha de cima guardou!",
            en="Now it's `.lower()`'s turn. The name gets here with no spaces, because the line above stored it!",
            ja="今度は `.lower()` の番。上の行でしまい直したから、もうスペースなしで届いてるよ！",
        ),
        step(
            pt_br="A linha 4 nem ficou sabendo de nada. Ela abre o pote e encontra um nome de banho tomado. TESTAR!",
            en="Line 4 has no idea any of this happened. It opens the jar and finds a freshly showered name. TEST!",
            ja="4行目は何も知らないまま。ビンを開けたら、お風呂上がりの名前が入ってるだけ。テスト！",
        ),
    ),
    feedback={
        ERR_UNTOUCHED: line(
            pt_br=(
                "Saiu igualzinho a como entrou! `player_name` sozinho só se olha no espelho. Falta o ponto e o "
                "método!"
            ),
            en=(
                "It came out exactly as it went in! `player_name` alone just looks in the mirror. Add a dot and "
                "a method!"
            ),
            ja="入れたときのまま出てきた！`player_name` だけだと、鏡を見てるだけなの。点とメソッドを足して！",
        ),
        ERR_STILL_SPACES: line(
            pt_br="Tá vendo os pontinhos `·`? Ainda tem espaço nas pontas! Quem corta ponta é o `strip()`!",
            en="See the little `·` dots? There are still spaces at the ends! The one who trims ends is `strip()`!",
            ja="`·` の点が見える？まだはしっこにスペースがいるよ！はしを切るのは `strip()` の仕事！",
        ),
        ERR_NOT_LOWERCASE: line(
            pt_br="Os espaços foram embora! Mas ainda tem letra de salto. O `lower()` põe todo mundo de chinelo!",
            en="The spaces are gone! But some letters are still in heels. `lower()` puts everyone in flip-flops!",
            ja="スペースは消えた！でも、まだヒールの文字がいるね。`lower()` で全員サンダルにしちゃおう！",
        ),
        ERR_MISSING_CALL: line(
            pt_br="Faltaram os parênteses! Sem `()`, você só apontou pra tesoura. Com `()`, ela corta!",
            en="The parentheses are missing! Without `()`, you only pointed at the scissors. With `()`, they cut!",
            ja="かっこがないよ！`()` なしだと、ハサミを指さしただけ。`()` をつけると切ってくれる！",
        ),
        ERR_LOOSE_METHOD: line(
            pt_br=(
                "O método não anda sozinho! Ele vem grudado no texto: primeiro `player_name`, depois o ponto, "
                "depois ele!"
            ),
            en=(
                "A method never walks alone! It sticks to the text: first `player_name`, then the dot, then the "
                "method!"
            ),
            ja="メソッドはひとりじゃ動けないの！文字列にくっつくんだよ。`player_name`、点、メソッドの順！",
        ),
        ERR_QUOTED_NAME: line(
            pt_br="Com aspas, você limpou a palavra player_name! Ela tá brilhando. O nome da Luna continua no pote!",
            en="With quotes, you cleaned the word player_name! It's sparkling. Luna's name is still in the jar!",
            ja="引用符をつけたから、player_name って単語を洗っちゃった！ぴっかぴか。ルナの名前はビンの中だよ！",
        ),
        ERR_ONE_ACCOUNT: line(
            pt_br="Três pessoas com o mesmo nome! O Rei do Pão perdeu a coroa! Arruma o que tá no pote, não troca!",
            en="Three people with one name! The Bread King lost his crown! Fix what's in the jar, don't swap it!",
            ja="3人とも同じ名前になってる！パンの王さまが王冠をなくしたよ！取り替えないで、中身を直して！",
        ),
        ERR_CLEAN_DIFFERS: line(
            pt_br="O nome mudou demais no caminho! Compara Esperado e Saiu: só some espaço da ponta e letra grande.",
            en=(
                "The name changed too much on the way! Compare Expected and Got: only end spaces and capitals "
                "should go."
            ),
            ja="途中で名前が変わりすぎ！「期待値」と「結果」を比べて。消えるのは前後のスペースと大文字だけだよ。",
        ),
        ERR_CLEAN_PYTHON: line(
            pt_br="O Python tropeçou! Lê a frase do terminal: ela diz a linha. Confere ponto, nome e parênteses!",
            en=(
                "Python tripped! Read the terminal: it tells you the line. Check the dot, the name and the "
                "parentheses!"
            ),
            ja="Python がつまずいた！ターミナルの文に行番号があるよ。点、名前、かっこを確かめて！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Três nomes de banho tomado! E olha o Rei do Pão: perdeu as maiúsculas, manteve o reino!",
            en="Three freshly showered names! And look at the Bread King: he lost his capitals and kept the kingdom!",
            ja="3人ともお風呂上がり！パンの王さまを見て。大文字はなくしたけど、王国は無事だよ！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br=(
                "Limpinhos! A gente desembrulhou junto, e nada quebrou. Isso já é mais do que eu consigo na "
                "mudança!"
            ),
            en="Squeaky clean! We unwrapped them together and nothing broke. That beats any house move of mine!",
            ja="ぴかぴか！いっしょに荷ほどきして、何も割れなかったね。私の引っ越しより優秀だよ！",
        ),
    },
)

# Desafio 1.2 B — Tampa de Panela (ler o erro). Mentora: Lia, na bancada, com a tampa do notebook aberta.
READ_ERROR = ChallengeLines(
    title=line(
        pt_br="Tampa de Panela",
        en="A Lid on the Pot",
        ja="おなべのふた",
    ),
    prompt=line(
        pt_br=(
            "O `resend.py` para no meio, e a tela fica vermelha. Faça o arquivo rodar até o fim.\n"
            "Clique em TESTAR e leia o erro de baixo para cima: a última linha diz o nome que o Python não conhece, "
            "e `line` diz onde.\n"
            "Conserte só essa linha e teste de novo."
        ),
        en=(
            "`resend.py` stops halfway and the screen turns red. Make the file run to the end.\n"
            "Click TEST and read the error from the bottom up: the last line gives the name Python does not know, "
            "and `line` tells you where.\n"
            "Fix only that line and test again."
        ),
        ja=(
            "`resend.py` が途中で止まって、画面が真っ赤になる。最後まで動くようにしよう。\n"
            "「テスト」をクリックして、エラーを下から読む。最後の行が Python の知らない名前、`line` がその場所。\n"
            "その行だけ直して、もう一度テスト。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "É o arquivo de antes, só que digitado correndo. Agora ele grita. "
                "O grito tem quatro linhas, e as mais úteis são as do fim!"
            ),
            en=(
                "It's the same file as before, only typed in a hurry. Now it screams. "
                "The scream has four lines, and the useful ones are at the end!"
            ),
            ja=(
                "さっきのファイルを、あわてて打ち直したもの。それで今、叫んでるの。"
                "叫びは4行。役に立つのは最後のほうだよ！"
            ),
        ),
        concept=line(
            pt_br=(
                "O erro do Python se lê de baixo para cima: primeiro o que houve, depois em que linha.\n"
                "`NameError` quer dizer que esse nome não existe. Maiúscula e minúscula contam como nomes diferentes."
            ),
            en=(
                "You read a Python error from the bottom up: first what happened, then on which line.\n"
                "`NameError` means that name does not exist. Uppercase and lowercase count as different names."
            ),
            ja=(
                "Python のエラーは下から読む。まず何が起きたか、次にどの行か。\n"
                "`NameError` は「その名前は存在しない」という意味。大文字と小文字は別の名前になる。"
            ),
        ),
        example=(
            'snack = "pudding"\nprint(snak)\n'
            '# File "snack.py", line 2\n# NameError: name \'snak\' is not defined'
        ),
        controls=line(
            pt_br=(
                "TESTAR roda o arquivo e mostra o erro no terminal · Digitar: clique em qualquer linha e escreva · "
                "Montar com blocos: escolha numa lista · Dica, se travar."
            ),
            en=(
                "TEST runs the file and shows the error in the terminal · Type: click any line and write · "
                "Build with blocks: pick from a list · Hint, if you get stuck."
            ),
            ja=(
                "「テスト」でファイルを動かし、エラーをターミナルに表示 ・ 入力する：好きな行をクリックして書く ・ "
                "ブロックで組む：リストから選ぶ ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_READ_ERROR,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Aperta TESTAR e deixa ele gritar! Hoje ninguém fecha a tampa. Eu tô segurando!",
        en="Hit TEST and let it scream! Nobody closes the lid today. I'm holding it!",
        ja="テストを押して、叫ばせてあげて！今日はふたを閉めないよ。私が押さえてるから！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "Erro é igual a fofoca! O fim conta quem foi, e o meio dá o endereço. "
                "Vai até o endereço e procura o nome que ninguém conhece!"
            ),
            en=(
                "An error is like gossip! The end says who did it, and the middle gives the address. "
                "Go to the address and look for the name nobody knows!"
            ),
            ja=(
                "エラーはうわさ話といっしょ！最後に「だれが」、真ん中に「どこで」。"
                "その場所に行って、だれも知らない名前を探そう！"
            ),
        ),
        2: say(
            MENTOR_LIA,
            pt_br=(
                "Pega o nome entre aspas da última linha. Agora compara, letra por letra, com os nomes que ficam "
                "à esquerda do `=`. Só vale o que nasceu lá! E o Python só mostra um erro por vez."
            ),
            en=(
                "Take the name in quotes from the last line. Now compare it, letter by letter, with the names on the "
                "left of an `=`. Only the ones born there count! And Python only shows one error at a time."
            ),
            ja=(
                "最後の行で、引用符に入ってる名前を見て。それを `=` の左にある名前と1文字ずつ比べるの。"
                "そこで生まれた名前しか使えないよ！あと、Python が見せるエラーは一度に1つだけ。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! Nesse arquivo só nasceram dois nomes: `player_name` e `message`, os dois minúsculos.\n"
                "Linha 4: o que tá entre chaves não é nenhum dos dois.\n"
                "Linha 5: olha o tamanho da primeira letra!"
            ),
            en=(
                "Cheat sheet! Only two names were born in this file: `player_name` and `message`, both lowercase.\n"
                "Line 4: what's in the braces is neither of them.\n"
                "Line 5: look at the size of that first letter!"
            ),
            ja=(
                "カンペ！このファイルで生まれた名前は2つだけ。`player_name` と `message`、どっちも小文字。\n"
                "4行目：波かっこの中は、そのどっちでもないよ。\n"
                "5行目：最初の文字の大きさを見て！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br=(
                "Primeiro a última linha do erro: ela fala qual nome o Python não conhece. Depois o `line`, que "
                "é o endereço!"
            ),
            en="First, the last line of the error: it says which name Python doesn't know. Then `line`, the address!",
            ja="まずエラーの最後の行。Python の知らない名前が書いてあるよ。次に `line`、これが住所！",
        ),
        step(
            LINE_READ_MESSAGE,
            pt_br="Linha 4! Aqui dentro das chaves tem um `nome` no lugar de `name`. Troca, e o primeiro grito para!",
            en="Line 4! Inside these braces it says `nome` instead of `name`. Swap it, and the first scream stops!",
            ja="4行目！波かっこの中が `name` じゃなくて `nome` になってる。直せば、最初の叫びは止まるよ！",
        ),
        step(
            LINE_READ_PRINT,
            pt_br=(
                "Linha 5! A mensagem nasceu `message`, de chinelo, e aqui chamaram ela de salto. Põe tudo "
                "minúsculo!"
            ),
            en="Line 5! It was born `message`, in flip-flops, and here it's called in heels. Make it all lowercase!",
            ja="5行目！生まれたときは `message` ってサンダルだったのに、ここではヒールで呼ばれてる。全部小文字に！",
        ),
        step(
            pt_br="As linhas 2 e 3 são inocentes! Deixa elas em paz e aperta TESTAR!",
            en="Lines 2 and 3 are innocent! Leave them alone and hit TEST!",
            ja="2行目と3行目は無実！そっとしておいて、テストを押そう！",
        ),
    ),
    feedback={
        ERR_FIRST_NAME: line(
            pt_br=(
                "Ele gritou! Agora lê a última linha: qual nome ele não conhece? Depois acha o `line`. É lá que "
                "a gente mexe!"
            ),
            en=(
                "It screamed! Now read the last line: which name doesn't it know? Then find `line`. That's where "
                "we go!"
            ),
            ja="叫んだ！最後の行を読んで。知らない名前はどれ？次に `line` を探して。直すのはそこだよ！",
        ),
        ERR_SECOND_NAME: line(
            pt_br=(
                "Mudou o grito! Isso é ótimo, o primeiro você consertou! Ele para num erro por vez. Lê de novo, "
                "de baixo!"
            ),
            en=(
                "It's a different scream! That's great, you fixed the first one! It stops at one error at a "
                "time. Read up from the bottom!"
            ),
            ja="叫びが変わった！最初のは直ったってことだよ、すごい！エラーは一度に1つ。また下から読んでみて！",
        ),
        ERR_NEW_NAME: line(
            pt_br="Apareceu mais um desconhecido! Compara com os nomes à esquerda do `=`, letra por letra!",
            en="One more stranger showed up! Compare it with the names on the left of the `=`, letter by letter!",
            ja="知らない人がもうひとり増えた！`=` の左の名前と、1文字ずつ比べてみて！",
        ),
        ERR_READ_DIFFERS: line(
            pt_br=(
                "Ninguém gritou, mas a mensagem saiu diferente! Compara Esperado e Saiu. Quem não gritou não "
                "precisava de conserto!"
            ),
            en=(
                "Nobody screamed, but the message came out different! Compare Expected and Got. Quiet lines "
                "needed no fixing!"
            ),
            ja="叫びはないけど、メッセージが違うよ！「期待値」と「結果」を比べて。静かな行は直さなくていいの！",
        ),
        ERR_READ_PYTHON: line(
            pt_br=(
                "Esse grito é outro! Lê a frase do terminal e confere aspas, chaves e parênteses da linha que "
                "ela diz!"
            ),
            en=(
                "That's a different kind of scream! Read the terminal and check the quotes, braces and "
                "parentheses on that line!"
            ),
            ja="これは別の種類の叫び！ターミナルの文を読んで、その行の引用符とかっこを確かめて！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Dois gritos, dois consertos, e a tampa ficou aberta o tempo todo! Eu nem precisei segurar!",
            en="Two screams, two fixes, and the lid stayed open the whole time! I didn't even have to hold it!",
            ja="叫び2回、修理2回、ふたはずっと開いたまま！私が押さえなくても平気だったね！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Voltou a rodar! O segredo é esse: ele grita, a gente lê. Ele se acalma, a gente come alguma coisa!",
            en="It runs again! That's the secret: it screams, we read. It calms down, we eat something!",
            ja="また動いた！コツはこれだけ。叫ばれたら読む。落ち着いたら、何か食べる！",
        ),
    },
)
