"""Roteiro do Capítulo 1: todas as falas dos desafios do Notebook, na ordem em que aparecem na tela."""

from engines.challenges.active_player.rules import (
    ERR_ANSWERS_DIFFER,
    ERR_EITHER,
    ERR_LOGIN_ONLY,
    ERR_NO_HAS_PLAYED,
    ERR_ONE_MATCH_COUNTS,
    ERR_PLAYED_ONLY,
    ERR_SYMBOL,
    ERR_ZERO_COUNTS,
    LINE_ACTIVE,
    LINE_HAS_PLAYED,
)
from engines.challenges.active_player.rules import ERR_NOT_YES_OR_NO as ERR_ACTIVE_NOT_YES_OR_NO
from engines.challenges.active_player.rules import ERR_PYTHON as ERR_ACTIVE_PYTHON
from engines.challenges.champion.rules import (
    ERR_FIXED_NAME,
    ERR_LAST,
    ERR_NO_CHAMPION,
    ERR_OTHER_PLAYER,
    ERR_OUT_OF_LIST,
    ERR_PARENTHESES,
    ERR_SECOND,
    ERR_WHOLE_LIST,
    LINE_CHAMPION,
)
from engines.challenges.champion.rules import ERR_NOT_A_NUMBER as ERR_POSITION_NOT_A_NUMBER
from engines.challenges.champion.rules import ERR_PYTHON as ERR_CHAMPION_PYTHON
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
from engines.challenges.goal_check.rules import (
    ERR_DEPENDS,
    ERR_EXACT_MISSED,
    ERR_FIXED_ANSWER,
    ERR_NOT_EQUAL,
    ERR_NOT_YES_OR_NO,
    ERR_ONLY_EXACT,
    ERR_REVERSED,
    ERR_SINGLE_EQUAL,
    ERR_SWAPPED_SYMBOL,
    LINE_GOAL,
)
from engines.challenges.goal_check.rules import ERR_PYTHON as ERR_GOAL_PYTHON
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
from engines.challenges.hourly_total.rules import ERR_COMPARED as ERR_TOTAL_COMPARED
from engines.challenges.hourly_total.rules import (
    ERR_COUNTED_TWICE,
    ERR_NO_TOTAL,
    ERR_STILL_RESETS,
    LINE_BEFORE,
    LINE_INSIDE,
)
from engines.challenges.hourly_total.rules import ERR_NOT_A_NUMBER as ERR_TOTAL_NOT_A_NUMBER
from engines.challenges.hourly_total.rules import ERR_PYTHON as ERR_HOURLY_PYTHON
from engines.challenges.hourly_total.rules import ERR_STARTS_FULL as ERR_TOTAL_STARTS_FULL
from engines.challenges.hourly_total.rules import ERR_TOTAL_DIFFERS as ERR_HOURLY_DIFFERS
from engines.challenges.party_list.rules import (
    ERR_ADDED,
    ERR_ASSIGNED_APPEND,
    ERR_BOTH_BLANK,
    ERR_LOOSE_APPEND,
    ERR_NO_APPEND,
    ERR_NO_LIST,
    ERR_NOT_A_LIST,
    ERR_OTHER_ITEM,
    ERR_REPLACED,
    ERR_SQUARE_APPEND,
    LINE_APPEND,
    LINE_EMPTY_LIST,
)
from engines.challenges.party_list.rules import ERR_PYTHON as ERR_PARTY_PYTHON
from engines.challenges.party_list.rules import ERR_STARTS_FULL as ERR_PARTY_STARTS_FULL
from engines.challenges.player_status.rules import (
    ERR_COMPARED,
    ERR_ELSE_WITH_QUESTION,
    ERR_NO_COLON,
    ERR_NO_CONDITION,
    ERR_NO_QUOTES,
    ERR_NO_STATUS,
    ERR_OTHER_WORD,
    ERR_SECOND_IF,
    ERR_SEVEN_MISSED,
    ERR_TWO_ANSWERS,
    ERR_WRONG_RANGE,
    LINE_CONDITION,
    LINE_STATUS,
)
from engines.challenges.player_status.rules import ERR_PYTHON as ERR_STATUS_PYTHON
from engines.challenges.player_status.rules import ERR_REVERSED as ERR_STATUS_REVERSED
from engines.challenges.podium.rules import (
    ERR_CHAMPION_LEFT_OUT,
    ERR_COMMA,
    ERR_DASH,
    ERR_LIST_DIFFERS,
    ERR_NO_PODIUM,
    ERR_ONE_PERSON,
    ERR_ONE_TOO_MANY,
    ERR_STILL_TWO,
    LINE_PODIUM,
)
from engines.challenges.podium.rules import ERR_PYTHON as ERR_PODIUM_PYTHON
from engines.challenges.read_error.rules import ERR_FIRST_NAME, ERR_NEW_NAME, ERR_SECOND_NAME
from engines.challenges.read_error.rules import ERR_PYTHON as ERR_READ_PYTHON
from engines.challenges.read_error.rules import ERR_TEXT_DIFFERS as ERR_READ_DIFFERS
from engines.challenges.read_error.rules import LINE_MESSAGE as LINE_READ_MESSAGE
from engines.challenges.read_error.rules import LINE_PRINT as LINE_READ_PRINT
from engines.challenges.total_gems.rules import (
    ERR_CONVERTED_LATE,
    ERR_FIXED_TOTAL,
    ERR_GLUED,
    ERR_HALF_CONVERTED,
    ERR_NOT_A_NUMBER,
    ERR_TOTAL_DIFFERS,
    LINE_TOTAL,
)
from engines.challenges.total_gems.rules import ERR_PYTHON as ERR_TOTAL_PYTHON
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
from engines.data.glossary_model import (
    NOTE_ALGO_IF_ELSE,
    NOTE_AND_OR_NOT,
    NOTE_APPEND,
    NOTE_COMPARISON,
    NOTE_F_STRING,
    NOTE_LIST_INDEX,
    NOTE_LOOP_ACCUMULATOR,
    NOTE_READ_ERROR,
    NOTE_SLICE,
    NOTE_TEXT_METHODS,
    NOTE_TYPES_INT,
    NOTE_VARIABLE_TEXT,
)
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

# Desafio 1.3 A — Trenzinho (tipos e int). Mentora: Lia, aos cochichos, embaixo da mesa da reunião.
TOTAL_GEMS = ChallengeLines(
    title=line(
        pt_br="Trenzinho",
        en="Little Train",
        ja="数字の電車",
    ),
    prompt=line(
        pt_br=(
            "O `total.py` grudou `300` e `50` e deu 30050. Faça ele somar de verdade.\n"
            "As linhas 1 e 2 vêm das lojas, com aspas: são textos. Na linha 3, use `int()` para virar número.\n"
            "Clique em TESTAR: a mesma linha precisa somar 3 dias."
        ),
        en=(
            "`total.py` glued `300` and `50` together and got 30050. Make it really add.\n"
            "Lines 1 and 2 come from the stores, in quotes: they are text. On line 3, use `int()` to get numbers.\n"
            "Click TEST: the same line has to add up 3 days."
        ),
        ja=(
            "`total.py` は `300` と `50` をくっつけて 30050 にした。ちゃんと足し算させよう。\n"
            "1行目と2行目はお店から届く、引用符つきの文字列。3行目で `int()` を使って数字にする。\n"
            "「テスト」をクリック。同じ1行で3日分を足せれば合格。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "Fala baixo! As lojas mandaram os valores com aspas, então o Python juntou dois textos. "
                "O bolo tá sendo encomendado agora, com recheio e tudo!"
            ),
            en=(
                "Keep it down! The stores sent the values in quotes, so Python joined two texts. "
                "The cake is being ordered right now, filling and all!"
            ),
            ja=(
                "小さい声でね！お店の数字は引用符つきで届いたから、Python は文字列を2つつなげちゃったの。"
                "ケーキ、今まさに注文中だよ。中身のクリームまで！"
            ),
        ),
        concept=line(
            pt_br=(
                "Texto (`str`) e número inteiro (`int`) são tipos diferentes. Com texto, o `+` gruda. "
                "Com número, ele soma.\n"
                "`int()` recebe um texto com cara de número e devolve o número."
            ),
            en=(
                "Text (`str`) and whole numbers (`int`) are different types. With text, `+` glues. "
                "With numbers, it adds.\n"
                "`int()` takes a text that looks like a number and returns the number."
            ),
            ja=(
                "文字列（`str`）と整数（`int`）は別の型。`+` は、文字列ならつなげ、数字なら足す。\n"
                "`int()` は、数字の形をした文字列を受け取って、数字を返す。"
            ),
        ),
        example='coins = "3"\nprint(coins + "1")\n# 31\nprint(int(coins) + 1)\n# 4',
        controls=line(
            pt_br=(
                "Digitar: clique no pedaço editável e escreva · Montar com blocos: escolha a conta numa lista · "
                "TESTAR soma os 3 dias · Dica, se travar."
            ),
            en=(
                "Type: click the editable part and write · Build with blocks: pick the sum from a list · "
                "TEST adds up the 3 days · Hint, if you get stuck."
            ),
            ja=(
                "入力する：編集できる部分をクリックして書く ・ ブロックで組む：リストから計算を選ぶ ・ "
                "「テスト」で3日分を足す ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_TYPES_INT,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Testa baixinho! Quero ver esse trenzinho nos outros dias também!",
        en="Test it quietly! I want to see that little train on the other days too!",
        ja="こっそりテストして！ほかの日もその電車が走ってるか見たいの！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "É papelzinho com valor escrito! Cola dois papéis e você tem um papel comprido. "
                "Troca os dois por moeda primeiro, e aí conta!"
            ),
            en=(
                "They're slips of paper with amounts on them! Tape two slips together and you get one long slip. "
                "Swap both for coins first, then count!"
            ),
            ja=(
                "金額を書いた紙きれと同じ！2枚つなげても、長い紙になるだけ。"
                "先に両方ともコインに替えて、それから数えるの！"
            ),
        ),
        2: say(
            MENTOR_LIA,
            pt_br=(
                "O `int()` abraça um texto de cada vez, antes do `+`. São dois textos, então são dois abraços! "
                "Abraçar os dois juntos não vale: aí eles já grudaram!"
            ),
            en=(
                "`int()` hugs one text at a time, before the `+`. Two texts, so two hugs! "
                "Hugging both together doesn't count: by then they're already glued!"
            ),
            ja=(
                "`int()` は、`+` の前に文字列を1つずつ抱きしめるの。文字列が2つなら、ハグも2回！"
                "まとめてハグはだめ。もうくっついちゃったあとだから！"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! É a conta do meu almoço:\n"
                "`lunch = int(rice) + int(juice)`\n"
                "Agora faz com `store_a` e `store_b`! Sem aspas neles, que são etiquetas!"
            ),
            en=(
                "Cheat sheet! This is my lunch bill:\n"
                "`lunch = int(rice) + int(juice)`\n"
                "Now do it with `store_a` and `store_b`! No quotes on them, they're labels!"
            ),
            ja=(
                "カンペ！これは私のお昼代：\n"
                "`lunch = int(rice) + int(juice)`\n"
                "これを `store_a` と `store_b` でやってみて！ラベルだから引用符はいらないよ！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="Olha as aspas nas linhas 1 e 2! Pro Python, isso é palavra. 'Trezentos' também é palavra!",
            en="See the quotes on lines 1 and 2? To Python, those are words. 'Three hundred' is a word too!",
            ja="1行目と2行目の引用符を見て！Python にとっては言葉なの。「さんびゃく」だって言葉でしょ！",
        ),
        step(
            LINE_TOTAL,
            pt_br="Primeiro `store_a`: põe `int(` antes e `)` depois. O papel virou moeda!",
            en="First `store_a`: put `int(` before it and `)` after it. The slip turned into coins!",
            ja="まず `store_a`。前に `int(`、後ろに `)`。紙がコインになったよ！",
        ),
        step(
            LINE_TOTAL,
            pt_br="Agora a mesma coisa com `store_b`. O `+` fica do lado de fora, no meio dos dois!",
            en="Now the same with `store_b`. The `+` stays outside, between the two!",
            ja="次は `store_b` も同じ。`+` はかっこの外、2つの真ん中に置いてね！",
        ),
        step(
            pt_br="Dois números, um sinal de mais, e ninguém virou trem. TESTAR, antes que chegue o recheio!",
            en="Two numbers, one plus sign, and nobody became a train. TEST, before the filling gets here!",
            ja="数字2つ、プラス1つ、電車はなし。クリームが届く前に、テスト！",
        ),
    ),
    feedback={
        ERR_GLUED: line(
            pt_br="Trenzinho nos três dias! Os dois lados do `+` ainda são texto. Converte antes de somar!",
            en="Little trains on all three days! Both sides of the `+` are still text. Convert before adding!",
            ja="3日とも電車になってる！`+` の両側がまだ文字列だよ。足す前に数字にして！",
        ),
        ERR_CONVERTED_LATE: line(
            pt_br="Quase! O `int()` chegou depois da cola: virou número, só que o número errado. Um `int()` pra cada!",
            en="So close! `int()` arrived after the glue: it's a number now, just the wrong one. One `int()` each!",
            ja="おしい！`int()` が、くっついたあとに来たの。数字にはなったけど、違う数字。1つずつに `int()` を！",
        ),
        ERR_HALF_CONVERTED: line(
            pt_br="Um lado é número e o outro ainda é papel! O Python não sabe se soma ou se gruda. Converte os dois!",
            en=(
                "One side is a number and the other is still paper! Python can't tell if it adds or glues. "
                "Convert both!"
            ),
            ja="片方は数字、片方はまだ紙！足すのかつなげるのか、Python が困ってる。両方とも変換して！",
        ),
        ERR_NOT_A_NUMBER: line(
            pt_br="O `int()` recebeu uma palavra e engasgou! `store_a` vai sem aspas: é a etiqueta, não o texto!",
            en="`int()` got a word and choked! `store_a` goes without quotes: it's the label, not the text!",
            ja="`int()` が単語を渡されて、のどにつまらせた！`store_a` は引用符なし。文字列じゃなくてラベルだよ！",
        ),
        ERR_FIXED_TOTAL: line(
            pt_br=(
                "Todo dia vendeu igualzinho?! Você escreveu o resultado. Usa `store_a` e `store_b`, que mudam "
                "sozinhos!"
            ),
            en="Every day sold exactly the same?! You wrote the result. Use `store_a` and `store_b`, they change!",
            ja="毎日まったく同じ売上？！答えを直接書いちゃったね。`store_a` と `store_b` を使えば、勝手に変わるよ！",
        ),
        ERR_TOTAL_DIFFERS: line(
            pt_br=(
                "O total não é esse! Compara Esperado e Saiu: tem que somar as duas lojas, em número "
                "inteiro!"
            ),
            en="That's not the total! Compare Expected and Got: add both stores, as whole numbers!",
            ja="合計がちがうよ！「期待値」と「結果」を比べて。2つのお店を整数で足すんだよ！",
        ),
        ERR_TOTAL_PYTHON: line(
            pt_br="Ele gritou! Embaixo da mesa ecoa! Lê a frase do terminal e confere os parênteses e os nomes!",
            en="It screamed! It echoes under here! Read the terminal and check the parentheses and the names!",
            ja="叫んだ！机の下だと響く！ターミナルの文を読んで、かっこと名前を確かめて！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Trezentos e cinquenta! Magrinho, mas honesto! Bate aqui! Sem barulho! ...Foi com barulho.",
            en="Three hundred and fifty! Skinny, but honest! High five! Quietly! ...That was not quiet.",
            ja="350！やせてるけど、正直な数字！ハイタッチ！静かにね！…今の、静かじゃなかったね。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Agora soma! Foram duas testas e um teclado, e nenhuma bateu na mesa. Quase nenhuma!",
            en="Now it adds! Two foreheads, one keyboard, and nobody hit the table. Almost nobody!",
            ja="足し算できた！おでこ2つにキーボード1つ、だれも机にぶつけてない。…ほぼだれも！",
        ),
    },
)

# Desafio 1.3 B — Sim ou Não (comparação e booleano). Mentora: Yara, com o notebook em cima da mesa.
GOAL_CHECK = ChallengeLines(
    title=line(
        pt_br="Sim ou Não",
        en="Yes or No",
        ja="はい か いいえ",
    ),
    prompt=line(
        pt_br=(
            "O Bento só aceita sim ou não, e o `goal.py` responde `depends`. Faça ele dizer se a meta foi batida.\n"
            "Na linha 3, compare `total` com `goal`. O Python responde `True` ou `False`.\n"
            "Clique em TESTAR: vale para um dia abaixo, um na meta exata e um acima."
        ),
        en=(
            "Bento only takes yes or no, and `goal.py` answers `depends`. Make it say if the goal was reached.\n"
            "On line 3, compare `total` with `goal`. Python answers `True` or `False`.\n"
            "Click TEST: it has to work below the goal, exactly on it and above it."
        ),
        ja=(
            "ベントが聞くのは「はい」か「いいえ」だけ。なのに `goal.py` の答えは `depends`。達成したか答えさせよう。\n"
            "3行目で `total` と `goal` を比べる。Python は `True` か `False` で答える。\n"
            "「テスト」をクリック。目標より下、ぴったり、上の3つの日で確かめる。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="A meta era 500. O total é 350. O Bento quer uma palavra, e 'depende' não está na lista dele.",
            en="The goal was 500. The total is 350. Bento wants one word, and 'depends' is not on his list.",
            ja="目標は500。合計は350。ベントが欲しいのはひと言だけ。「場合による」は、彼のリストにないわ。",
        ),
        concept=line(
            pt_br=(
                "Uma comparação é uma pergunta. A resposta é sempre `True` ou `False`, e dá para guardar.\n"
                "`==` igual · `>` maior · `<` menor · `>=` maior ou igual · `<=` menor ou igual."
            ),
            en=(
                "A comparison is a question. The answer is always `True` or `False`, and you can store it.\n"
                "`==` equal · `>` greater · `<` less · `>=` greater or equal · `<=` less or equal."
            ),
            ja=(
                "比較は質問。答えはいつも `True` か `False` で、変数にしまえる。\n"
                "`==` 等しい ・ `>` より大きい ・ `<` より小さい ・ `>=` 以上 ・ `<=` 以下。"
            ),
        ),
        example="coins = 8\nprice = 10\nprint(coins == price)\n# False\nprint(coins < price)\n# True",
        controls=line(
            pt_br=(
                "Digitar: clique no pedaço editável e escreva · Montar com blocos: escolha a pergunta numa lista · "
                "TESTAR pergunta sobre 3 dias · Dica, se travar."
            ),
            en=(
                "Type: click the editable part and write · Build with blocks: pick the question from a list · "
                "TEST asks about 3 days · Hint, if you get stuck."
            ),
            ja=(
                "入力する：編集できる部分をクリックして書く ・ ブロックで組む：リストから質問を選ぶ ・ "
                "「テスト」で3つの日について聞く ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_COMPARISON,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="São três dias de teste. Repara no do meio: é nele que todo mundo erra.",
        en="There are three test days. Watch the one in the middle: that's where everyone slips.",
        ja="テストは3日分。真ん中の日に気をつけて。みんなそこで間違えるの。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "É aquela plaquinha de altura da montanha-russa! Você encosta nela e sai um sim ou um não. "
                "E quem tem a altura certinha da placa entra!"
            ),
            en=(
                "It's the height sign at the roller coaster! You stand next to it and you get a yes or a no. "
                "And if you're exactly as tall as the sign, you're in!"
            ),
            ja=(
                "ジェットコースターの身長の看板だよ！横に立つと、「はい」か「いいえ」が出るの。"
                "看板とぴったり同じ身長の人も、乗れるよね！"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "`total` de um lado, `goal` do outro, um símbolo no meio. "
                "Quem chega cravado na meta também bateu. Então `>` sozinho não basta."
            ),
            en=(
                "`total` on one side, `goal` on the other, a symbol in between. "
                "Landing exactly on the goal counts. So `>` alone is not enough."
            ),
            ja=(
                "片側に `total`、反対側に `goal`、真ん中に記号。"
                "目標ぴったりも達成よ。だから `>` だけでは足りない。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! É a regra pra entrar na raid:\n"
                "`can_join = level >= 10`\n"
                "Nível 10 cravado entra! Agora faz com `total` e `goal`!"
            ),
            en=(
                "Cheat sheet! This is the rule to join a raid:\n"
                "`can_join = level >= 10`\n"
                "Exactly level 10 gets in! Now do it with `total` and `goal`!"
            ),
            ja=(
                "カンペ！これはレイドに参加するルール：\n"
                "`can_join = level >= 10`\n"
                "レベル10ぴったりでも入れるよ！これを `total` と `goal` でやってみて！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="As linhas 1 e 2 são números de verdade: sem aspas, sem trenzinho! O 350 é o que a gente consertou!",
            en="Lines 1 and 2 are real numbers: no quotes, no little train! The 350 is the one we fixed!",
            ja="1行目と2行目は本物の数字。引用符なし、電車なし！350 はさっき直したやつだよ！",
        ),
        step(
            LINE_GOAL,
            pt_br="Apaga o `\"depends\"`. A pergunta começa por quem está sendo medido: `total`!",
            en="Delete `\"depends\"`. The question starts with who is being measured: `total`!",
            ja="`\"depends\"` は消しちゃおう。質問は、測られるほうから始めるの。`total` だね！",
        ),
        step(
            LINE_GOAL,
            pt_br="Agora o símbolo de 'maior ou igual': primeiro o `>`, depois o `=`, grudadinhos. E `goal` no fim!",
            en="Now the 'greater or equal' symbol: first `>`, then `=`, side by side. And `goal` at the end!",
            ja="次は「以上」の記号。先に `>`、すぐ後ろに `=`、くっつけて書くよ。最後に `goal`！",
        ),
        step(
            pt_br="Três dias, três respostas, nenhum 'depende'. TESTAR! E segura a mão do Bento. Do jeito que der!",
            en="Three days, three answers, no 'depends'. TEST! And hold Bento's hand. However that works!",
            ja="3つの日に、3つの答え。「場合による」はなし。テスト！あと、ベントの手を握ってあげて。できる範囲で！",
        ),
    ),
    feedback={
        ERR_DEPENDS: line(
            pt_br="'Depends' é um texto. Fica igual todo dia, com meta ou sem. Troque por uma comparação.",
            en="'Depends' is a text. It stays the same every day, goal or no goal. Replace it with a comparison.",
            ja="「depends」はただの文字列。目標がどうでも、毎日同じ。比較に書きかえて。",
        ),
        ERR_EXACT_MISSED: line(
            pt_br="Dois certos. No dia da meta exata, 500 não é maior que 500. É igual, e igual também conta.",
            en="Two right. On the exact-goal day, 500 is not greater than 500. It's equal, and equal counts too.",
            ja="2つは正解。目標ぴったりの日、500 は 500 より大きくない。等しいの。等しいのも達成よ。",
        ),
        ERR_ONLY_EXACT: line(
            pt_br="Quem vendeu 620 passou da meta, e você respondeu não. `==` só aceita o número cravado.",
            en="The day with 620 beat the goal, and you said no. `==` only accepts the exact number.",
            ja="620 売れた日は目標を超えたのに、答えは「いいえ」。`==` が認めるのは、ぴったりの数だけ。",
        ),
        ERR_REVERSED: line(
            pt_br="Você respondeu sim para o dia ruim e não para o melhor. O Bento ia adorar. O símbolo está virado.",
            en="You said yes to the bad day and no to the best one. Bento would love it. The symbol is backwards.",
            ja="悪い日に「はい」、一番いい日に「いいえ」。ベントは喜ぶでしょうね。記号が逆向きよ。",
        ),
        ERR_NOT_EQUAL: line(
            pt_br="Só um dia certo: o que passou da meta. Você perguntou se é diferente. Pergunte se chegou lá.",
            en="Only one day is right: the one above the goal. You asked if it differs. Ask if it got there.",
            ja="合っているのは、目標を超えた1日だけ。「違うか」を聞いたのね。「届いたか」を聞いて。",
        ),
        ERR_FIXED_ANSWER: line(
            pt_br="A mesma resposta para três dias diferentes. Isso é opinião. Compare `total` com `goal`.",
            en="The same answer for three different days. That's an opinion. Compare `total` with `goal`.",
            ja="違う3つの日に、同じ答え。それは意見というの。`total` と `goal` を比べて。",
        ),
        ERR_SINGLE_EQUAL: line(
            pt_br=(
                "Um `=` guarda, não pergunta. Para saber se são iguais, são dois. E aqui você quer mais do que "
                "igual."
            ),
            en=(
                "A single `=` stores, it doesn't ask. To ask if they're equal, use two. And here you want more "
                "than equal."
            ),
            ja="`=` 1つは「しまう」で、質問じゃない。等しいか聞くなら2つ。でも、今知りたいのはそれだけじゃないはず。",
        ),
        ERR_SWAPPED_SYMBOL: line(
            pt_br="O símbolo está de trás para frente. Escreva na ordem em que se fala: maior, depois igual.",
            en="The symbol is back to front. Write it in the order you say it: greater, then equal.",
            ja="記号の順番が逆。「大きい」、次に「等しい」。`>` を先に書いて。",
        ),
        ERR_NOT_YES_OR_NO: line(
            pt_br="Saiu outra coisa. O Bento só entende `True` ou `False`, e quem responde assim é uma comparação.",
            en="Something else came out. Bento only takes `True` or `False`, and that's what a comparison answers.",
            ja="別のものが出たわ。ベントに通じるのは `True` か `False` だけ。そう答えるのが比較よ。",
        ),
        ERR_GOAL_PYTHON: line(
            pt_br="O Python parou na linha 3. Última linha primeiro, como ontem. Confira os nomes e o símbolo.",
            en="Python stopped on line 3. Read the message first, like yesterday. Check the names and the symbol.",
            ja="Python が3行目で止まった。昨日と同じ。まず文を読んで、名前と記号を確かめて。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br=(
                "Três dias, três respostas certas. Hoje a resposta é não. Um 'não' certo vale mais que aquela "
                "corneta."
            ),
            en="Three days, three right answers. Today's is no. A correct 'no' is worth more than that horn.",
            ja="3つの日に、3つの正解。今日の答えは「いいえ」。正しい「いいえ」は、あのラッパより価値がある。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Está certo, e a meta exata conta. Agora fala para ele. Com a boca, não com o notebook.",
            en="It's right, and the exact goal counts. Now tell him. With your mouth, not with the laptop.",
            ja="正しいわ。ぴったりの日もちゃんと達成になってる。じゃあ、彼に伝えて。パソコンじゃなくて、口で。",
        ),
    },
)

# Desafio 1.4 A — Descansando (if / elif). Mentora: Yara, na ponta da mesa dela.
PLAYER_STATUS = ChallengeLines(
    title=line(pt_br="Descansando", en="Resting", ja="お休み中"),
    prompt=line(
        pt_br=(
            "Você está há 2 dias sem jogar, e o `status.py` já te chama de `LOST`. Crie a resposta do meio.\n"
            "Na linha 4, pergunte com `elif` se `days_away` é até 7. Na linha 5, guarde `\"RESTING\"` em `status`.\n"
            "Clique em TESTAR: até 1 dia é `ACTIVE`, até 7 é `RESTING`, depois é `LOST`."
        ),
        en=(
            "You have been away for 2 days, and `status.py` already calls you `LOST`. Create the middle answer.\n"
            "On line 4, use `elif` to ask if `days_away` is up to 7. On line 5, store `\"RESTING\"` in `status`.\n"
            "Click TEST: up to 1 day is `ACTIVE`, up to 7 is `RESTING`, after that `LOST`."
        ),
        ja=(
            "2日遊んでいないだけで、`status.py` はもう `LOST` と呼ぶ。真ん中の答えを作ろう。\n"
            "4行目で `elif` を使い、`days_away` が7以下か聞く。5行目で `status` に `\"RESTING\"` を入れる。\n"
            "「テスト」をクリック。1日までは `ACTIVE`、7日までは `RESTING`、その後は `LOST`。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "A regra velha só tem duas gavetas: ativo e perdido. Falta uma no meio. As linhas 4 e 5 são "
                "suas, inteiras."
            ),
            en=(
                "The old rule has only two drawers: active and lost. One is missing in the middle. Lines 4 and 5 "
                "are all yours."
            ),
            ja=(
                "古いルールの引き出しは2つだけ。アクティブか、いなくなったか。真ん中が足りない。4行目と5行目は、"
                "丸ごとあなたのもの。"
            ),
        ),
        concept=line(
            pt_br=(
                "`elif` é uma pergunta a mais, feita só se a de cima deu `False`. "
                "O Python para na primeira que servir; o `else` fica com o resto.\n"
                "A linha do `elif` termina em `:`. A de baixo é o que acontece."
            ),
            en=(
                "`elif` is one more question, asked only if the one above was `False`. "
                "Python stops at the first match; `else` keeps the rest.\n"
                "The `elif` line ends with `:`. The line below it is what happens."
            ),
            ja=(
                "`elif` は追加の質問。上の質問が `False` のときだけ聞く。"
                "Python は最初に合ったところで止まり、残りは `else` へ。\n"
                "`elif` の行は `:` で終わる。その下の行が、実行されること。"
            ),
        ),
        example=(
            'hour = 15\nif hour < 12:\n    print("coffee")\nelif hour < 18:\n    print("snack")\n'
            'else:\n    print("pizza")\n# snack'
        ),
        controls=line(
            pt_br=(
                "Digitar: escreva a linha inteira; o recuo da linha 5 já está pronto · "
                "Montar com blocos: escolha cada linha numa lista · TESTAR confere 4 contas · Dica, se travar."
            ),
            en=(
                "Type: write the whole line; the indent of line 5 is already there · "
                "Build with blocks: pick each line from a list · TEST checks 4 accounts · Hint, if you get stuck."
            ),
            ja=(
                "入力する：1行を丸ごと書く。5行目の字下げは準備ずみ ・ "
                "ブロックで組む：各行をリストから選ぶ ・ 「テスト」で4つのアカウントを確認 ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_ALGO_IF_ELSE,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Quatro contas. A primeira é a sua. Descubra o que você é.",
        en="Four accounts. The first one is yours. Find out what you are.",
        ja="アカウントは4つ。最初のがあなた。自分が何者か、確かめて。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "É fila de brinquedo! Primeira plaquinha: até 1 dia. Passou dela, tem a segunda: até 7. "
                "Quem passou das duas cai no `else`!"
            ),
            en=(
                "It's a line for a ride! First sign: up to 1 day. Got past it? There's a second one: up to 7. "
                "Whoever gets past both lands in `else`!"
            ),
            ja=(
                "遊園地の列だよ！最初の看板は「1日まで」。そこを過ぎたら次は「7日まで」。"
                "両方過ぎた人は `else` に着くの！"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "Copie a forma da linha 2: palavra, pergunta, dois-pontos. Troque `if` por `elif` e o número por 7. "
                "A linha 5 tem a forma da linha 3."
            ),
            en=(
                "Copy the shape of line 2: word, question, colon. Change `if` to `elif` and the number to 7. "
                "Line 5 has the shape of line 3."
            ),
            ja=(
                "2行目の形をまねて。単語、質問、コロン。`if` を `elif` に、数字を7に変える。"
                "5行目は3行目と同じ形。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! Tamanho do cofrinho:\n"
                "`elif coins <= 50:`\n"
                "`    size = \"MEDIUM\"`\n"
                "Agora faz com `days_away`, `status` e `\"RESTING\"`!"
            ),
            en=(
                "Cheat sheet! Piggy bank size:\n"
                "`elif coins <= 50:`\n"
                "`    size = \"MEDIUM\"`\n"
                "Now do it with `days_away`, `status` and `\"RESTING\"`!"
            ),
            ja=(
                "カンペ！貯金箱のサイズ：\n"
                "`elif coins <= 50:`\n"
                "`    size = \"MEDIUM\"`\n"
                "これを `days_away`、`status`、`\"RESTING\"` でやってみて！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br=(
                "Lê de cima pra baixo! Linha 2 pergunta até 1 dia. Você tem 2, então ela responde não e a fila "
                "anda!"
            ),
            en="Read it top to bottom! Line 2 asks up to 1 day. You have 2, so it says no and the line moves on!",
            ja="上から読むよ！2行目は「1日まで？」。あなたは2日だから「いいえ」。列は次へ進む！",
        ),
        step(
            LINE_CONDITION,
            pt_br=(
                "Aqui entra a segunda plaquinha! Começa com `elif`, e a pergunta é se `days_away` é menor ou "
                "igual a 7!"
            ),
            en="Here goes the second sign! It starts with `elif`, and asks if `days_away` is less than or equal to 7!",
            ja="ここに2枚目の看板！`elif` で始めて、`days_away` が7以下かどうかを聞くの！",
        ),
        step(
            LINE_CONDITION,
            pt_br="Põe os dois-pontos no fim! Sem eles o Python fica esperando você terminar a frase!",
            en="Put the colon at the end! Without it Python keeps waiting for you to finish the sentence!",
            ja="最後にコロン！ないと Python は、話の続きをずっと待っちゃうの！",
        ),
        step(
            LINE_STATUS,
            pt_br="E o que acontece com quem parou nela? `status` recebe `\"RESTING\"`, com um `=` só e com aspas!",
            en="And what happens to whoever stops there? `status` gets `\"RESTING\"`, one `=` and with quotes!",
            ja="そこで止まった人はどうなる？`status` に `\"RESTING\"` を入れる。`=` は1つ、引用符つき！",
        ),
        step(
            pt_br="O `else` já tava lá, esperando o resto. TESTAR! Hoje você não é o resto!",
            en="`else` was already there, waiting for the rest. TEST! Today you're not the rest!",
            ja="`else` は最初からいて、残りを待ってる。テスト！今日のあなたは「残り」じゃないよ！",
        ),
    ),
    feedback={
        ERR_TWO_ANSWERS: line(
            pt_br="Continuam duas respostas. Você ainda é `LOST`. As linhas 4 e 5 estão em branco, e são suas.",
            en="Still two answers. You are still `LOST`. Lines 4 and 5 are blank, and they are yours.",
            ja="答えはまだ2つ。あなたはまだ `LOST`。4行目と5行目は空白。書くのはあなた。",
        ),
        ERR_NO_CONDITION: line(
            pt_br="Sem pergunta na linha 4, a linha 5 grudou no caso de cima. Quem entrou hoje virou `RESTING`.",
            en="With no question on line 4, line 5 stuck to the case above. Whoever logged in today became `RESTING`.",
            ja="4行目に質問がないから、5行目が上の場合にくっついた。今日来た人が `RESTING` になってる。",
        ),
        ERR_NO_STATUS: line(
            pt_br="Você fez a pergunta e não disse o que acontece. A linha 5 precisa guardar o novo `status`.",
            en="You asked the question and didn't say what happens. Line 5 has to store the new `status`.",
            ja="質問だけして、どうするかを書いてない。5行目で新しい `status` を入れて。",
        ),
        ERR_ELSE_WITH_QUESTION: line(
            pt_br="O `else` não pergunta nada, ele fica com o que sobrou. E já existe um. Pergunta a mais é `elif`.",
            en="`else` asks nothing, it takes what's left. And there is one already. One more question is `elif`.",
            ja="`else` は質問しない。残りを受け取るだけ。しかも、もう1つある。質問を足すなら `elif`。",
        ),
        ERR_NO_COLON: line(
            pt_br="Faltam os dois-pontos no fim da linha 4. Dois pontinhos. Já parei um prédio por menos.",
            en="The colon is missing at the end of line 4. Two little dots. I have stopped a building for less.",
            ja="4行目の最後にコロンがない。点が2つ。もっと小さい理由でビルを止めたことがある。",
        ),
        ERR_COMPARED: line(
            pt_br="Dois iguais perguntam. Na linha 5 você quer guardar, então é um só.",
            en="Two equals signs ask. On line 5 you want to store, so use just one.",
            ja="`=` 2つは質問。5行目ではしまいたいのだから、1つだけ。",
        ),
        ERR_NO_QUOTES: line(
            pt_br="Sem aspas, o Python procura uma variável com esse nome e não acha. É um texto: ponha as aspas.",
            en="Without quotes, Python looks for a variable with that name and finds none. It's a text: add quotes.",
            ja="引用符がないと、Python はその名前の変数を探して、見つからない。文字列だから、引用符をつけて。",
        ),
        ERR_STATUS_PYTHON: line(
            pt_br=(
                "O Python parou. Leia a frase do terminal e compare a sua linha com a linha 2 ou a 3, que "
                "funcionam."
            ),
            en="Python stopped. Read the terminal and compare your line with line 2 or 3, which work.",
            ja="Python が止まった。ターミナルの文を読んで、動いている2行目や3行目と見比べて。",
        ),
        ERR_SECOND_IF: line(
            pt_br=(
                "Com outro `if`, a conversa recomeça e apaga a primeira resposta. Quem entrou hoje saiu errado. "
                "Use `elif`."
            ),
            en="Another `if` starts over and erases the first answer. Today's login came out wrong. Use `elif`.",
            ja=(
                "別の `if` だと最初からやり直しになって、1つ目の答えが消える。今日来た人が違う結果に。`elif` を使"
                "って。"
            ),
        ),
        ERR_SEVEN_MISSED: line(
            pt_br="Sete dias ainda é uma semana. `<` deixa o 7 de fora. Você viu isso hoje cedo, na meta do servidor.",
            en="Seven days is still a week. `<` leaves 7 out. You saw this earlier today, in the server goal.",
            ja="7日はまだ1週間のうち。`<` だと7が入らない。今日、ケーキの前で見たはず。",
        ),
        ERR_STATUS_REVERSED: line(
            pt_br="Você deixou descansar quem sumiu e perdeu quem saiu ontem. O símbolo está virado.",
            en="You let the ones who vanished rest and lost the ones who just left. The symbol is backwards.",
            ja="長くいない人が休みで、少し離れただけの人が `LOST`。記号が逆向きよ。",
        ),
        ERR_OTHER_WORD: line(
            pt_br=(
                'A pergunta está no lugar, a palavra não. É `"RESTING"`, em maiúsculas. O resto do jogo lê letra '
                "por letra."
            ),
            en="The question is fine, the word is not. It's `\"RESTING\"`, in capitals. The game reads every letter.",
            ja="質問はいいけど、言葉が違う。`\"RESTING\"`、全部大文字。ゲームは1文字ずつ読むの。",
        ),
        ERR_WRONG_RANGE: line(
            pt_br=(
                "A gaveta do meio está do tamanho errado. Ela vai até 7 dias, incluindo o 7. Olhe a conta que "
                "falhou."
            ),
            en=(
                "The middle drawer is the wrong size. It goes up to 7 days, 7 included. Look at the account that "
                "failed."
            ),
            ja="真ん中の引き出しの大きさが違う。7日まで、7日も含む。失敗したアカウントを見て。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Quatro contas, quatro respostas certas. Você está descansando. Oficialmente. Aproveite.",
            en="Four accounts, four right answers. You are resting. Officially. Enjoy it.",
            ja="4つのアカウントに、4つの正解。あなたはお休み中。公式に。楽しんで。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Funciona. Três respostas, na ordem certa. Uma semana sem jogar não é mais motivo de despedida.",
            en="It works. Three answers, in the right order. A week away is no longer a reason for goodbye.",
            ja="動いてる。答えは3つ、順番も正しい。1週間遊ばないくらいで、もうお別れにはならない。",
        ),
    },
)

# Desafio 1.4 B — O Sócio da Academia (and / or / not). Mentora: Lia, numa cadeira em cima da fronteira.
ACTIVE_PLAYER = ChallengeLines(
    title=line(pt_br="O Sócio da Academia", en="The Gym Member", ja="ジムの会員さん"),
    prompt=line(
        pt_br=(
            "O `active.py` chama de ativa uma conta que entrou hoje e nunca jogou. Exija as duas coisas.\n"
            "Na linha 4, guarde em `has_played` se `matches` é maior que 0. Na linha 5, junte com `recent_login`.\n"
            "Clique em TESTAR: só é ativo quem entrou há pouco e jogou pelo menos 1 partida."
        ),
        en=(
            "`active.py` calls an account active when it logged in today and never played. Ask for both things.\n"
            "On line 4, store in `has_played` if `matches` is more than 0. On line 5, combine it with `recent_login`.\n"
            "Click TEST: active means a recent login and at least 1 match."
        ),
        ja=(
            "`active.py` は、今日ログインしただけで一度も遊んでいない人もアクティブと呼ぶ。両方を条件にしよう。\n"
            "4行目で、`matches` が0より多いかを `has_played` に入れる。5行目で `recent_login` と組み合わせる。\n"
            "「テスト」をクリック。最近ログインして、1試合以上遊んだ人だけがアクティブ。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "Entrou, tirou foto e foi embora! E a regra deu carteirinha de atleta! Esse caso é meu, e a "
                "linha 4 é sua!"
            ),
            en=(
                "Walked in, took a photo and left! And the rule gave them an athlete card! The case is mine, "
                "line 4 is yours!"
            ),
            ja=(
                "入って、写真を撮って、帰った！なのにルールは選手証をあげちゃった！この事件は私の担当、4行目はあ"
                "なたの担当！"
            ),
        ),
        concept=line(
            pt_br=(
                "`and` só dá `True` se os dois lados forem `True`. `or` aceita um só. `not` inverte.\n"
                "Dá para guardar cada resposta numa variável e juntar depois, na mesma linha."
            ),
            en=(
                "`and` is `True` only if both sides are `True`. `or` takes just one. `not` flips it.\n"
                "You can store each answer in a variable and combine them later, on one line."
            ),
            ja=(
                "`and` は両方が `True` のときだけ `True`。`or` は片方でいい。`not` は反対にする。\n"
                "答えを1つずつ変数にしまって、あとで1行で組み合わせられる。"
            ),
        ),
        example=(
            "sunny = True\nweekend = False\nprint(sunny and weekend)\n# False\n"
            "print(sunny or weekend)\n# True\nprint(not weekend)\n# True"
        ),
        controls=line(
            pt_br=(
                "Digitar: escreva a linha 4 inteira e mude a 5 · Montar com blocos: escolha cada linha numa lista · "
                "TESTAR confere 4 contas · Dica, se travar."
            ),
            en=(
                "Type: write the whole line 4 and change line 5 · Build with blocks: pick each line from a list · "
                "TEST checks 4 accounts · Hint, if you get stuck."
            ),
            ja=(
                "入力する：4行目を丸ごと書いて、5行目を直す ・ ブロックで組む：各行をリストから選ぶ ・ "
                "「テスト」で4つのアカウントを確認 ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_AND_OR_NOT,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Bora pegar o cara da foto! Ele é a primeira conta da lista! Tá até sorrindo!",
        en="Let's catch the photo guy! He's the first account on the list! He's even smiling!",
        ja="写真の人をつかまえよう！リストの最初のアカウントだよ！しかも笑顔！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "Pra entrar no cinema você precisa do ingresso E do sapato! Só o ingresso, não entra. "
                "Só o sapato, também não! Eu testei!"
            ),
            en=(
                "To get into the movies you need the ticket AND shoes! Just the ticket, no. "
                "Just the shoes, also no! I tested it!"
            ),
            ja=(
                "映画館に入るには、チケットと靴の両方がいるの！チケットだけじゃだめ。"
                "靴だけでもだめ！試したから知ってる！"
            ),
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "Linha 4: um nome, um `=` e uma comparação, como a linha 3. "
                "Linha 5: as duas respostas, com a palavra que exige as duas no meio."
            ),
            en=(
                "Line 4: a name, one `=` and a comparison, like line 3. "
                "Line 5: the two answers, with the word that demands both in between."
            ),
            ja=(
                "4行目：名前、`=` 1つ、比較。3行目と同じ形。"
                "5行目：2つの答えの間に、両方を求める単語を。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! A regra do cinema:\n"
                "`has_shoes = shoes > 0`\n"
                "`can_enter = has_ticket and has_shoes`\n"
                "Agora faz com `matches`, `has_played` e `recent_login`!"
            ),
            en=(
                "Cheat sheet! The movie rule:\n"
                "`has_shoes = shoes > 0`\n"
                "`can_enter = has_ticket and has_shoes`\n"
                "Now do it with `matches`, `has_played` and `recent_login`!"
            ),
            ja=(
                "カンペ！映画館のルール：\n"
                "`has_shoes = shoes > 0`\n"
                "`can_enter = has_ticket and has_shoes`\n"
                "これを `matches`、`has_played`、`recent_login` でやってみて！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="A linha 3 já tem metade da resposta: entrou há pouco, sim ou não! Falta saber se o cara suou!",
            en=(
                "Line 3 already has half the answer: recent login, yes or no! Now we need to know if the guy "
                "broke a sweat!"
            ),
            ja="3行目に答えの半分がある。最近ログインしたか、「はい」か「いいえ」！あとは汗をかいたかどうか！",
        ),
        step(
            LINE_HAS_PLAYED,
            pt_br="Cria a etiqueta `has_played` e guarda nela a pergunta: `matches` é maior que 0?",
            en="Make the label `has_played` and store the question in it: is `matches` greater than 0?",
            ja="`has_played` ってラベルを作って、質問をしまおう。`matches` は0より大きい？",
        ),
        step(
            LINE_ACTIVE,
            pt_br=(
                "Na linha 5, depois de `recent_login`, põe o `and` e a etiqueta nova! Porteiro que exige as duas "
                "coisas!"
            ),
            en="On line 5, after `recent_login`, add `and` and the new label! A doorman who wants both things!",
            ja="5行目の `recent_login` のあとに `and` と新しいラベル！両方を求める門番さんだよ！",
        ),
        step(
            pt_br="Foto sem treino, fora! Treino sem aparecer há um mês, fora também! TESTAR!",
            en="Photo with no workout, out! Workout but gone for a month, out too! TEST!",
            ja="写真だけで運動なし、アウト！運動したけど1か月来てない、それもアウト！テスト！",
        ),
    ),
    feedback={
        ERR_LOGIN_ONLY: line(
            pt_br="O cara da foto continua atleta! A linha 5 só olha o login. Junta o `has_played` nela!",
            en="The photo guy is still an athlete! Line 5 only looks at the login. Add `has_played` to it!",
            ja="写真の人がまだ選手のまま！5行目はログインしか見てないの。`has_played` も入れて！",
        ),
        ERR_ZERO_COUNTS: line(
            pt_br=(
                "Olha esse `>=`! Zero é maior ou igual a zero, então nenhuma partida contou como partida! Usa só "
                "`>`!"
            ),
            en=(
                "Look at that `>=`! Zero is greater than or equal to zero, so no matches counted as matches! "
                "Just use `>`!"
            ),
            ja="その `>=` を見て！0は0以上だから、0試合でも遊んだことになってる！`>` だけにして！",
        ),
        ERR_EITHER: line(
            pt_br="Esse é o `or`, porteiro de primo! Uma coisa só e ele abre! Aqui a gente quer o chato, o `and`!",
            en=(
                "That's `or`, the doorman who lets cousins in! One thing and it opens! Here we want the strict "
                "one, `and`!"
            ),
            ja="それは `or`、知り合いなら通しちゃう門番！1つそろえば開いちゃう！ここは厳しい `and` の出番！",
        ),
        ERR_PLAYED_ONLY: line(
            pt_br="Agora você só olhou as partidas! O veterano jogou 300 e sumiu faz um mês! Cadê o `recent_login`?",
            en=(
                "Now you only looked at the matches! The veteran played 300 and vanished a month ago! Where's "
                "`recent_login`?"
            ),
            ja="今度は試合数しか見てないよ！ベテランさんは300試合遊んで、1か月いないの！`recent_login` はどこ？",
        ),
        ERR_ONE_MATCH_COUNTS: line(
            pt_br="Coitado de quem jogou uma! Uma partida já é treino! A linha 4 precisa ser `True` com 1!",
            en="Poor one-match player! One match is a workout! Line 4 has to be `True` with 1!",
            ja="1試合の人がかわいそう！1試合でもちゃんと運動だよ！4行目は1でも `True` にして！",
        ),
        ERR_NO_HAS_PLAYED: line(
            pt_br="Você pediu o `has_played`, mas ninguém criou essa etiqueta! A linha 4 é o lugar dela!",
            en="You asked for `has_played`, but nobody made that label! Line 4 is the place for it!",
            ja="`has_played` を呼んでるけど、そのラベル、まだだれも作ってないよ！4行目で作って！",
        ),
        ERR_SYMBOL: line(
            pt_br="Esse símbolo é de outra língua! Em Python a gente escreve a palavra: `and`, `or`, `not`!",
            en="That symbol is from another language! In Python we write the word: `and`, `or`, `not`!",
            ja="その記号は別の言語のだよ！Python では単語で書くの。`and`、`or`、`not`！",
        ),
        ERR_ACTIVE_NOT_YES_OR_NO: line(
            pt_br="Saiu outra coisa no lugar do sim ou não! Compara com `>` na linha 4 e guarda a resposta!",
            en="Something else came out instead of yes or no! Compare with `>` on line 4 and store the answer!",
            ja="「はい」か「いいえ」じゃないものが出た！4行目で `>` を使って比べて、その答えをしまって！",
        ),
        ERR_ANSWERS_DIFFER: line(
            pt_br="Alguém levou carteirinha errada! Acha a conta que falhou e pergunta: entrou há pouco? Jogou?",
            en="Someone got the wrong card! Find the account that failed and ask: recent login? Any match?",
            ja="だれかの選手証が違ってる！失敗したアカウントに聞いてみて。最近ログインした？遊んだ？",
        ),
        ERR_ACTIVE_PYTHON: line(
            pt_br="Travou! Lê o terminal e confere os nomes: `matches`, `has_played`, `recent_login`. Eu troco todos!",
            en=(
                "It crashed! Read the terminal and check the names: `matches`, `has_played`, `recent_login`. I "
                "mix them all up!"
            ),
            ja=(
                "止まっちゃった！ターミナルを読んで名前を確認。`matches`、`has_played`、`recent_login`。私は全部"
                "まちがえる！"
            ),
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Pegou! O da foto saiu, o de uma partida ficou! Essa regra tem coração e tem catraca!",
            en="Got it! The photo guy is out, the one-match player stays! This rule has a heart and a turnstile!",
            ja="つかまえた！写真の人は外、1試合の人は残った！心も改札もあるルールだね！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Fechou! Agora só entra quem apareceu e jogou! Foi de mão dada com a cola, mas foi!",
            en="Done! Now only those who showed up and played get in! Hand in hand with the cheat sheet, but done!",
            ja="完成！来て、遊んだ人だけが入れる！カンペと手をつないでだけど、ゴールはゴール！",
        ),
    },
)

# Desafio 1.5 A — A Coroa Certa (lista e índice). Mentora: Lia, segurando a escada.
CHAMPION = ChallengeLines(
    title=line(pt_br="A Coroa Certa", en="The Right Crown", ja="正しい王冠"),
    prompt=line(
        pt_br=(
            "O `champion.py` deu a coroa para o segundo colocado. A lista `top_players` já vem em ordem.\n"
            "Na linha 2, guarde em `champion` a primeira pessoa da lista.\n"
            "Clique em TESTAR: nas 3 listas, a coroa vai para o primeiro nome."
        ),
        en=(
            "`champion.py` gave the crown to second place. The `top_players` list is already in order.\n"
            "On line 2, store the first person on the list in `champion`.\n"
            "Click TEST: on all 3 lists, the crown goes to the first name."
        ),
        ja=(
            "`champion.py` が、2位の人に王冠をあげてしまった。`top_players` のリストは順位どおり。\n"
            "2行目で、リストの最初の人を `champion` に入れよう。\n"
            "「テスト」をクリック。3つのリストすべてで、最初の名前に王冠が行けば成功。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="O Kaiten9 já mudou a bio e o campeão tem uma pasta de prints! Devolve a coroa antes que ele abra!",
            en=(
                "Kaiten9 already changed the bio, and the champion has a folder of screenshots! Return that "
                "crown, fast!"
            ),
            ja="Kaiten9 はもうプロフィールを変えたし、本物の王者はスクショをフォルダで持ってる！早く王冠を返そう！",
        ),
        concept=line(
            pt_br=(
                "Uma lista guarda várias coisas em ordem, entre `[` e `]`. O número da posição se chama índice.\n"
                "A contagem começa no zero: o segundo item é o `[1]`. `[-1]` pega o último."
            ),
            en=(
                "A list keeps many things in order, between `[` and `]`. The position number is called an index.\n"
                "Counting starts at zero: the second item is `[1]`. `[-1]` takes the last one."
            ),
            ja=(
                "リストは、いろいろな物を `[` と `]` の間に順番にしまう。場所の番号を「インデックス」と呼ぶ。\n"
                "数え始めは0。2番目は `[1]`。`[-1]` は最後のもの。"
            ),
        ),
        example=(
            'snacks = ["cake", "pie", "bread"]\nprint(snacks[0])\n# cake\nprint(snacks[1])\n# pie\n'
            "print(snacks[-1])\n# bread"
        ),
        controls=line(
            pt_br=(
                "Digitar: mude a linha 2 · Montar com blocos: escolha a linha numa lista · TESTAR confere 3 dias "
                "· Dica."
            ),
            en="Type: change line 2 · Build with blocks: pick the line from a list · TEST checks 3 days · Hint.",
            ja="入力する：2行目を直す ・ ブロックで組む：行をリストから選ぶ ・ 「テスト」で3日分を確認 ・ ヒント。",
        ),
        note_id=NOTE_LIST_INDEX,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="A lista de hoje tá aí, só com os dois que brigam pela coroa! Aperta TESTAR e vê quem tá usando ela!",
        en="Today's list is here, just the two fighting for the crown! Hit TEST and see who's wearing it!",
        ja="今日のリストだよ！王冠を争ってる2人だけ！「テスト」を押して、だれがかぶってるか見て！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "O número diz quantos passos a pessoa andou desde a porta! O campeão andou quantos? Ele tá de "
                "pijama!"
            ),
            en=(
                "The number says how many steps they took from the door! How many did the champion take? They're "
                "in pajamas!"
            ),
            ja="番号は、玄関から何歩歩いたかだよ！王者は何歩歩いた？まだパジャマだよ！",
        ),
        2: say(
            MENTOR_LIA,
            pt_br=(
                "Só um caractere da linha 2 tá errado! O número entre os colchetes! Quem não andou nada tem zero "
                "passo!"
            ),
            en=(
                "Only one character on line 2 is wrong! The number in the brackets! Someone who didn't move has "
                "zero steps!"
            ),
            ja="2行目でまちがってるのは1文字だけ！角かっこの中の数字！1歩も動いてない人は、0歩！",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! O primeiro da fila do pão:\n`first = bread_line[0]`\nAgora faz com `champion` e "
                "`top_players`!"
            ),
            en=(
                "Cheat sheet! First in the bread line:\n`first = bread_line[0]`\nNow do it with `champion` and "
                "`top_players`!"
            ),
            ja=(
                "カンペ！パン屋の列の先頭：\n`first = bread_line[0]`\nこれを `champion` と `top_players` でやってみ"
                "て！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="A linha 1 é a fila, em ordem! O primeiro nome é o do campeão, e ele já tá reclamando!",
            en="Line 1 is the queue, in order! The first name is the champion's, and they're already complaining!",
            ja="1行目が順番どおりの列！最初の名前が王者。もう文句を言ってるよ！",
        ),
        step(
            LINE_CHAMPION,
            pt_br="Aqui a gente chama alguém pelo número! `[1]` é quem andou um passo, então vem o segundo!",
            en="Here we call someone by number! `[1]` is whoever took one step, so the second one comes!",
            ja="ここで番号を呼ぶの！`[1]` は1歩歩いた人。だから2番目の人が来ちゃう！",
        ),
        step(
            LINE_CHAMPION,
            pt_br="Troca o número pelo de quem não saiu da porta. Zero passo!",
            en="Swap the number for the one who never left the door. Zero steps!",
            ja="玄関から出てない人の番号に変えて。0歩！",
        ),
        step(
            pt_br="TESTAR! São três listas, porque a gente quer o primeiro de qualquer dia, não só o de hoje!",
            en="TEST! There are three lists, because we want the first of any day, not just today's!",
            ja="テスト！リストは3つ。今日だけじゃなくて、どの日でも1位を取りたいからね！",
        ),
    ),
    feedback={
        ERR_SECOND: line(
            pt_br="A coroa pousou no segundo de novo! `[1]` é quem já andou um passo! O campeão não andou nenhum!",
            en="The crown landed on second place again! `[1]` already took one step! The champion took none!",
            ja="また2位の人に王冠が！`[1]` は1歩歩いた人！王者は1歩も歩いてないよ！",
        ),
        ERR_LAST: line(
            pt_br="Você coroou o último! `[-1]` entra pela porta dos fundos! A coroa mora na porta da frente!",
            en="You crowned last place! `[-1]` comes in through the back door! The crown lives at the front one!",
            ja="最下位に王冠をあげちゃった！`[-1]` は裏口から入るの！王冠は正面玄関だよ！",
        ),
        ERR_FIXED_NAME: line(
            pt_br="O mesmo nome ganhou nos três dias! Pede a posição da lista, não o nome!",
            en="The same name won all three days! Ask the list for a position, not for a name!",
            ja="3日とも同じ名前が優勝しちゃった！名前じゃなくて、リストの場所を呼んで！",
        ),
        ERR_WHOLE_LIST: line(
            pt_br="Veio mais gente do que cabe numa coroa! Põe um número só entre os colchetes e vem uma pessoa só!",
            en="More people came than one crown can fit! Put just one number in the brackets and you get one person!",
            ja="王冠1つに、人が多すぎ！角かっこの中に番号を1つだけ書けば、1人だけ来るよ！",
        ),
        ERR_OTHER_PLAYER: line(
            pt_br=(
                "Em algum dia a coroa foi pra outra pessoa! Acha a lista que falhou e conta os passos desde a "
                "porta!"
            ),
            en="On some day the crown went to someone else! Find the list that failed and count steps from the door!",
            ja="別の人に王冠が行った日がある！失敗したリストを見つけて、玄関からの歩数を数えて！",
        ),
        ERR_PARENTHESES: line(
            pt_br="Parênteses chamam uma função, tipo `print()`! Pra pegar da lista é colchete, o quadradinho: `[ ]`!",
            en="Parentheses call a function, like `print()`! To take from a list use the square ones: `[ ]`!",
            ja="丸かっこは `print()` みたいに関数を呼ぶとき！リストから取るときは四角いほう、`[ ]` だよ！",
        ),
        ERR_POSITION_NOT_A_NUMBER: line(
            pt_br="A lista só atende por número inteiro! Sem aspas, sem vírgula! É senha de padaria!",
            en="The list only answers to a whole number! No quotes, no commas! It's a bakery ticket!",
            ja="リストは整数にしか返事しないの！引用符も、コンマもなし！パン屋さんの整理券だよ！",
        ),
        ERR_OUT_OF_LIST: line(
            pt_br="`IndexError`! Você bateu numa porta que não existe! Hoje a lista só tem duas pessoas!",
            en="`IndexError`! You knocked on a door that doesn't exist! Today's list has only two people!",
            ja="`IndexError`！ないドアをノックしちゃった！今日のリストは2人だけだよ！",
        ),
        ERR_NO_CHAMPION: line(
            pt_br="A linha 3 procura o `champion`, e ninguém criou! A linha 2 começa com `champion`, com um `=` só!",
            en="Line 3 looks for `champion`, and nobody made it! Line 2 starts with `champion` and a single `=`!",
            ja="3行目が `champion` を探してるのに、だれも作ってない！2行目は `champion` と `=` 1つで始めて！",
        ),
        ERR_CHAMPION_PYTHON: line(
            pt_br="Travou! Lê o terminal e confere: o nome `top_players`, o `[` que abre e o `]` que fecha!",
            en=(
                "It crashed! Read the terminal and check: the name `top_players`, the `[` that opens, the `]` "
                "that closes!"
            ),
            ja="止まっちゃった！ターミナルを読んで確認！`top_players` の名前、開く `[`、閉じる `]`！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Três dias, três coroas na cabeça certa! O campeão pode até continuar de pijama!",
            en="Three days, three crowns on the right heads! The champion can even stay in pajamas!",
            ja="3日分、3つとも正しい人に王冠！王者はパジャマのままでもいいよ！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="A coroa voltou pra casa! O caminho teve cola, mas a porta era a certa: a de número zero!",
            en="The crown is home! There was a cheat sheet on the way, but it was the right door: number zero!",
            ja="王冠が帰ってきた！カンペは使ったけど、ドアは合ってた。0番のドア！",
        ),
    },
)

# Desafio 1.5 B — Falta Um no Pódio (fatia). Mentora: Lia, ainda na escada.
PODIUM = ChallengeLines(
    title=line(pt_br="Falta Um no Pódio", en="One Missing on the Podium", ja="表彰台に1人足りない"),
    prompt=line(
        pt_br=(
            "O `podium.py` pede os três primeiros e só recebe dois. A moldura de bronze ficou apagada.\n"
            "Na linha 2, corte a lista para `podium` ficar com os 3 primeiros, começando do campeão.\n"
            "Clique em TESTAR: são listas de outros dias. A de hoje vai direto para o telão."
        ),
        en=(
            "`podium.py` asks for the top three and gets only two. The bronze frame stayed dark.\n"
            "On line 2, slice the list so `podium` has the first 3, starting with the champion.\n"
            "Click TEST: these are lists from other days. Today's goes straight to the big screen."
        ),
        ja=(
            "`podium.py` は上位3人がほしいのに、2人しか来ない。銅の額は暗いまま。\n"
            "2行目でリストを切って、王者から数えて最初の3人を `podium` に入れよう。\n"
            "「テスト」をクリック。使うのは別の日のリスト。今日のリストは大画面に直行する。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br=(
                "Tem três molduras, um gato de dois metros e só duas pessoas! A faca parou cedo demais! Conserta "
                "o corte!"
            ),
            en="We have three frames, a two-meter cat and only two people! The knife stopped too early! Fix the cut!",
            ja="額は3つ、ネコは2メートル、なのに人は2人だけ！包丁が早く止まりすぎ！切り方を直そう！",
        ),
        concept=line(
            pt_br=(
                "Uma fatia copia um pedaço da lista: `[início:fim]`, com dois-pontos no meio.\n"
                "Ela começa no primeiro número e para antes do segundo. A lista original continua inteira."
            ),
            en=(
                "A slice copies a piece of the list: `[start:stop]`, with a colon in between.\n"
                "It starts at the first number and stops before the second. The original list stays whole."
            ),
            ja=(
                "スライスはリストの一部をコピーする。`[start:stop]` と、間にコロンを書く。\n"
                "最初の番号から始まり、2つ目の番号の手前で止まる。元のリストはそのまま。"
            ),
        ),
        example=(
            'snacks = ["cake", "pie", "bread", "jam"]\nprint(snacks[0:2])\n'
            "# ['cake', 'pie']\nprint(snacks[1:3])\n# ['pie', 'bread']"
        ),
        controls=line(
            pt_br=(
                "Digitar: mude a linha 2 · Montar com blocos: escolha a linha numa lista · TESTAR confere 3 "
                "listas · Dica."
            ),
            en="Type: change line 2 · Build with blocks: pick the line from a list · TEST checks 3 lists · Hint.",
            ja=(
                "入力する：2行目を直す ・ ブロックで組む：行をリストから選ぶ ・ 「テスト」で3つのリストを確認 ・ "
                "ヒント。"
            ),
        ),
        note_id=NOTE_SLICE,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Testa como tá! Três listas, três pódios, e em todos falta alguém no bronze! Coitado do bronze!",
        en="Test it as it is! Three lists, three podiums, and bronze is missing from all of them! Poor bronze!",
        ja="このままテストしてみて！リスト3つ、表彰台3つ、どれも銅の人がいない！銅がかわいそう！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="O segundo número é onde a faca PARA! Ela não corta o que tá ali! O terceiro nome é a posição 2!",
            en=(
                "The second number is where the knife STOPS! It doesn't cut what's there! The third name is "
                "position 2!"
            ),
            ja="2つ目の番号は、包丁が「止まる」場所！そこは切らないの！3人目の名前は2番の場所だよ！",
        ),
        2: say(
            MENTOR_LIA,
            pt_br=(
                "O começo tá certo, deixa o zero em paz! Empurra o fim um lugar pra frente, pra faca passar do "
                "bronze!"
            ),
            en="The start is right, leave zero alone! Push the end one place forward, so the knife gets past bronze!",
            ja="始まりは合ってるから、0はそのまま！終わりを1つ先にずらして、包丁に銅を越えさせて！",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! Os quatro primeiros da fila do pão:\n`early = bread_line[0:4]`\nVocê quer três, com "
                "`podium` e `top_players`!"
            ),
            en=(
                "Cheat sheet! The first four in the bread line:\n`early = bread_line[0:4]`\nYou want three, with "
                "`podium` and `top_players`!"
            ),
            ja=(
                "カンペ！パン屋の列の最初の4人：\n`early = bread_line[0:4]`\nほしいのは3人。`podium` と "
                "`top_players` でやってみて！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="Conta a fila comigo! Zero, um, dois: são os três do pódio! O bronze mora no dois!",
            en="Count the queue with me! Zero, one, two: that's the podium! Bronze lives at two!",
            ja="いっしょに数えよう！0、1、2。これが表彰台の3人！銅は2番に住んでるの！",
        ),
        step(
            LINE_PODIUM,
            pt_br="Essa faca começa no zero e para antes do dois! Então o dois fica do lado de fora!",
            en="This knife starts at zero and stops before two! So two is left outside!",
            ja="この包丁は0から始まって、2の手前で止まる！だから2番は外に残っちゃう！",
        ),
        step(
            LINE_PODIUM,
            pt_br="Pra levar o dois junto, ela precisa parar no próximo número! Muda só o segundo!",
            en="To take two along, it has to stop at the next number! Change only the second one!",
            ja="2番も連れていくには、次の番号で止まらなきゃ！変えるのは2つ目だけ！",
        ),
        step(
            pt_br="TESTAR! E repara: a linha 1 continua com todo mundo! Fatiar não come a lista!",
            en="TEST! And look: line 1 still has everyone! Slicing doesn't eat the list!",
            ja="テスト！見て、1行目にはまだ全員いる！スライスしてもリストは減らないの！",
        ),
    ),
    feedback={
        ERR_STILL_TWO: line(
            pt_br="Conta as molduras! Vieram duas pessoas! A faca para antes do segundo número, então o dois não vem!",
            en="Count the frames! Two people came! The knife stops before the second number, so two doesn't come!",
            ja="額を数えて！来たのは2人！包丁は2つ目の番号の手前で止まるから、2番は来ないの！",
        ),
        ERR_ONE_TOO_MANY: line(
            pt_br="Agora veio um a mais! O quarto colocado tá segurando a mão do gato! Para a faca um lugar antes!",
            en="Now there's one extra! Fourth place is holding the cat's hand! Stop the knife one place earlier!",
            ja="今度は1人多い！4位の人がネコと手をつないでる！包丁を1つ手前で止めて！",
        ),
        ERR_CHAMPION_LEFT_OUT: line(
            pt_br="O campeão ficou de fora! Ele não perdoa duas vezes! O começo da fatia é o lugar dele: zero!",
            en="The champion got left out! They won't forgive us twice! The slice starts at their place: zero!",
            ja="王者が外に！2回は許してくれないよ！スライスの始まりは王者の場所、0番！",
        ),
        ERR_WHOLE_LIST: line(
            pt_br="Veio a lista inteira! Eu amo todo mundo, mas só tem três molduras! Diz onde a faca para!",
            en="The whole list came! I love everyone, but there are only three frames! Say where the knife stops!",
            ja="リスト全員が来ちゃった！みんな大好きだけど、額は3つだけ！包丁が止まる場所を書いて！",
        ),
        ERR_ONE_PERSON: line(
            pt_br="Veio uma pessoa sozinha! Um número pega um; dois números com `:` no meio pegam um pedaço!",
            en="One lonely person came! One number takes one; two numbers with a `:` in between take a piece!",
            ja="1人だけ来た！番号1つなら1人。間に `:` を入れて番号2つなら、まとめて取れるよ！",
        ),
        ERR_LIST_DIFFERS: line(
            pt_br=(
                "O corte saiu torto! O primeiro número é onde começa, o segundo é onde para! Olha a lista que "
                "falhou!"
            ),
            en=(
                "The cut came out crooked! First number: where it starts. Second: where it stops! Look at the "
                "failed list!"
            ),
            ja="切り方が曲がってる！1つ目が始まり、2つ目が止まる場所！失敗したリストを見て！",
        ),
        ERR_COMMA: line(
            pt_br="Com vírgula o Python acha que são dois pedidos ao mesmo tempo! Na fatia vai dois-pontos: `:`!",
            en="With a comma, Python thinks it's two orders at once! A slice takes a colon: `:`!",
            ja="コンマだと、Python は注文が2つ同時に来たと思っちゃう！スライスにはコロン、`:` だよ！",
        ),
        ERR_DASH: line(
            pt_br="Esse tracinho é menos! O Python fez a conta e pegou outra pessoa! Na fatia vai dois-pontos: `:`!",
            en="That little dash is a minus! Python did the math and took someone else! A slice takes a colon: `:`!",
            ja="その横棒は引き算！Python が計算して、別の人を連れてきちゃった！スライスにはコロン、`:`！",
        ),
        ERR_PARENTHESES: line(
            pt_br="Parênteses chamam uma função! Faca de lista tem cabo quadrado: `[ ]`!",
            en="Parentheses call a function! A list knife has a square handle: `[ ]`!",
            ja="丸かっこは関数を呼ぶとき！リスト用の包丁は持ち手が四角いの。`[ ]`！",
        ),
        ERR_NO_PODIUM: line(
            pt_br="A linha 3 quer mostrar o `podium`, e ninguém montou! A linha 2 começa com `podium` e um `=` só!",
            en="Line 3 wants to show `podium`, and nobody built it! Line 2 starts with `podium` and a single `=`!",
            ja="3行目が `podium` を見せたいのに、だれも作ってない！2行目は `podium` と `=` 1つで始めて！",
        ),
        ERR_PODIUM_PYTHON: line(
            pt_br="Travou! Confere a fatia: `[`, um número, `:`, outro número e `]`! Tudo sem aspas!",
            en="It crashed! Check the slice: `[`, a number, `:`, another number and `]`! No quotes anywhere!",
            ja="止まっちゃった！スライスを確認。`[`、番号、`:`、番号、`]`！引用符はなし！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Ouro, prata e BRONZE! Três listas, três pódios cheios! Manda pro telão, eu quero ver quem é!",
            en="Gold, silver and BRONZE! Three lists, three full podiums! Send it up, I want to see who it is!",
            ja="金、銀、そして銅！リスト3つ、表彰台も3つとも満員！大画面に出して、だれなのか見たい！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Coube todo mundo! A faca precisou de um empurrãozinho, mas o bronze não quer nem saber!",
            en="Everyone fits! The knife needed a little push, but bronze doesn't mind at all!",
            ja="全員入った！包丁はちょっと押してもらったけど、銅の人は全然気にしてないよ！",
        ),
    },
)

# Desafio 1.6 A — A Conta Que Esquece (for com soma). Mentora: Yara, por mensagem: ele está sozinho no lobby.
HOURLY_TOTAL = ChallengeLines(
    title=line(pt_br="A Conta Que Esquece", en="The Forgetful Total", ja="忘れっぽい合計"),
    prompt=line(
        pt_br=(
            "O `total.py` só lembra da última hora, porque `total` volta a zero em cada volta do `for`.\n"
            "Faça o `total` lembrar de todas as horas. Você pode mexer nas linhas 2 e 4.\n"
            "Clique em TESTAR: são 3 listas pequenas. A de hoje, com 24 horas, roda depois."
        ),
        en=(
            "`total.py` only remembers the last hour, because `total` goes back to zero on every turn of the `for`.\n"
            "Make `total` remember every hour. You can change lines 2 and 4.\n"
            "Click TEST: there are 3 small lists. Today's, with 24 hours, runs afterwards."
        ),
        ja=(
            "`total.py` は最後の1時間しか覚えていない。`for` が回るたびに `total` が0に戻るから。\n"
            "`total` が全部の時間を覚えるようにしよう。変えられるのは2行目と4行目。\n"
            "「テスト」をクリック。使うのは小さなリスト3つ。今日の24時間分は、そのあとで動く。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Você mandou só o código, então só vou falar do código. Ele soma certo e esquece tudo em seguida.",
            en="You sent only the code, so I'll talk only about the code. It adds correctly, then forgets everything.",
            ja="送られてきたのはコードだけ。だからコードの話だけする。足し算は正しい。そのあと、全部忘れてる。",
        ),
        concept=line(
            pt_br=(
                "O que está recuado sob o `for` repete a cada volta. O que está antes dele roda uma vez só.\n"
                "O acumulador nasce antes do laço e cresce dentro dele."
            ),
            en=(
                "What is indented under the `for` repeats on every turn. What comes before it runs only once.\n"
                "The running total is born before the loop and grows inside it."
            ),
            ja=(
                "`for` の下で字下げした行は、毎回くり返す。その前の行は1回だけ動く。\n"
                "合計用の変数はループの前で生まれて、中で育つ。"
            ),
        ),
        example="steps = 0\nfor walk in [10, 5, 20]:\n    steps = steps + walk\nprint(steps)\n# 35",
        controls=line(
            pt_br=(
                "Digitar: mexa nas linhas 2 e 4; uma pode ficar em branco · "
                "Montar com blocos: escolha cada linha numa lista · "
                "TESTAR confere 3 listas · Dica, se travar."
            ),
            en=(
                "Type: change lines 2 and 4; a line may stay blank · Build with blocks: pick each line from a list · "
                "TEST checks 3 lists · Hint, if you get stuck."
            ),
            ja=(
                "入力する：2行目と4行目を変える。空っぽの行があってもいい ・ ブロックで組む：各行をリストから選ぶ ・ "
                "「テスト」で3つのリストを確認 ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_LOOP_ACCUMULATOR,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Teste primeiro. A primeira lista termina em 45. Veja quanto o seu total diz.",
        en="Test first. The first list ends in 45. See what your total says.",
        ja="まずテスト。最初のリストは45で終わる。合計がいくつになるか見て。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Tem um zero morando no lugar errado! Toda volta ele acorda, boceja e apaga tudo o que você juntou!",
            en="There's a zero living in the wrong place! Every turn it wakes up, yawns and erases all you gathered!",
            ja="0が住む場所をまちがえてる！毎回起きて、あくびして、集めた分を全部消しちゃうの！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="O começo acontece uma vez. Mude o zero de casa: sai da linha 4, vai para a linha 2. A 5 já soma.",
            en="The start happens once. Move the zero: out of line 4, into line 2. Line 5 already adds.",
            ja="始まりは1回だけ。0を引っ越しさせて。4行目から2行目へ。5行目はもう足している。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! O cofrinho:\n`coins = 0`\n`for gift in gifts:`\n`    coins = coins + gift`\nO zero fica em "
                "cima!"
            ),
            en=(
                "Cheat sheet! The piggy bank:\n`coins = 0`\n`for gift in gifts:`\n`    coins = coins + gift`\nZero "
                "goes on top!"
            ),
            ja="カンペ！貯金箱：\n`coins = 0`\n`for gift in gifts:`\n`    coins = coins + gift`\n0はいちばん上！",
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="A linha 3 pega uma hora por vez! Tudo o que tá recuado embaixo dela acontece de novo e de novo!",
            en="Line 3 takes one hour at a time! Everything indented below it happens again and again!",
            ja="3行目が1時間ずつ取り出すよ！その下の字下げした行は、何度もくり返すの！",
        ),
        step(
            LINE_BEFORE,
            pt_br="Aqui em cima acontece uma vez só! É o lugar de criar o `total`, começando do zero!",
            en="Up here it happens only once! This is the place to create `total`, starting from zero!",
            ja="ここは1回だけ動く場所！`total` を0から始めるのは、ここ！",
        ),
        step(
            LINE_INSIDE,
            pt_br="E aqui o zero apaga a memória a cada volta! Tira ele daí! A linha pode ficar em branco!",
            en="And here the zero wipes the memory on every turn! Take it out! The line can stay blank!",
            ja="ここの0が毎回記憶を消してるの！どかして！行は空っぽのままでいいよ！",
        ),
        step(
            pt_br="Agora a linha 5 soma em cima do que já tinha! TESTAR! Quero ver ele lembrar!",
            en="Now line 5 adds on top of what was there! TEST! I want to see it remember!",
            ja="これで5行目が、前の分に足していくよ！テスト！ちゃんと覚えてるか見たい！",
        ),
    ),
    feedback={
        ERR_STILL_RESETS: line(
            pt_br="O total recomeça a cada volta. Sobra só a última hora. Nada pode zerar dentro do `for`.",
            en="The total restarts on every turn. Only the last hour is left. Nothing may reset inside the `for`.",
            ja="合計が毎回やり直しになってる。残るのは最後の1時間だけ。`for` の中で0に戻さないで。",
        ),
        ERR_NO_TOTAL: line(
            pt_br="Você tirou o zero de dentro e não pôs em lugar nenhum. A linha 5 soma num `total` que não existe.",
            en="You took the zero out and put it nowhere. Line 5 adds to a `total` that doesn't exist.",
            ja="中の0を消して、どこにも置いてない。5行目は、存在しない `total` に足そうとしてる。",
        ),
        ERR_TOTAL_STARTS_FULL: line(
            pt_br="Começou com gente que não existe. Antes da primeira hora, o total é zero.",
            en="It started with people who don't exist. Before the first hour, the total is zero.",
            ja="いない人から数え始めてる。最初の1時間の前、合計は0。",
        ),
        ERR_COUNTED_TWICE: line(
            pt_br="Deu o dobro. A linha 5 já soma; a linha 4 somou a mesma hora outra vez.",
            en="It came out double. Line 5 already adds; line 4 added the same hour again.",
            ja="2倍になってる。足し算は5行目がやってる。4行目が同じ時間をもう一度足した。",
        ),
        ERR_TOTAL_COMPARED: line(
            pt_br="`==` pergunta se é igual. Para criar o total e guardar o zero, um `=` só.",
            en="`==` asks if they are equal. To create the total and store the zero, use a single `=`.",
            ja="`==` は等しいかを聞く記号。合計を作って0を入れるなら、`=` は1つ。",
        ),
        ERR_TOTAL_NOT_A_NUMBER: line(
            pt_br="O total começou como texto ou como lista. Não dá para somar gente nisso. É o número 0, sem aspas.",
            en="The total started as text or as a list. You can't add people to that. It's the number 0, no quotes.",
            ja="合計が文字列かリストで始まってる。それに人数は足せない。引用符なしの数字の0よ。",
        ),
        ERR_HOURLY_DIFFERS: line(
            pt_br="O número ainda não é a soma. Uma linha cria o zero, uma linha soma. Mais nada mexe no `total`.",
            en="The number isn't the sum yet. One line creates the zero, one line adds. Nothing else touches `total`.",
            ja="まだ合計になってない。1行が0を作り、1行が足す。ほかに `total` をさわる行はいらない。",
        ),
        ERR_HOURLY_PYTHON: line(
            pt_br=(
                "O Python parou. Leia a linha que ele aponta. O que você quer escrever tem três partes: nome, "
                "`=`, zero."
            ),
            en="Python stopped. Read the line it points to. What you want to write has three parts: name, `=`, zero.",
            ja="Python が止まった。示された行を読んで。書きたいのは3つの部品。名前、`=`、0。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Agora ele lembra. Pode rodar na lista de verdade. Seja ela qual for.",
            en="Now it remembers. You can run it on the real list. Whichever one that is.",
            ja="これで覚えてる。本物のリストで動かしていいわ。何のリストかは知らないけど。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Está certo. O zero mora do lado de fora. Anote isso; ele vai tentar voltar.",
            en="It's right. Zero lives outside. Write that down; it will try to come back.",
            ja="正しい。0の家は外。メモしておいて。また戻ってこようとするから。",
        ),
    },
)

# Desafio 1.6 B — A Porta da Festa (append com filtro). Mentora: Lia, no chão do lobby, com salgadinho.
PARTY_LIST = ChallengeLines(
    title=line(pt_br="A Porta da Festa", en="The Party Door", ja="パーティーの入口"),
    prompt=line(
        pt_br=(
            "Conte por outro caminho: sem somar, pondo numa lista só quem jogou. O `if` já está pronto.\n"
            "Na linha 2, crie a lista vazia `played`. Na linha 5, ponha `matches` nela com `append`.\n"
            "Clique em TESTAR: cada número é uma conta e as partidas dela. Quem tem 0 fica de fora."
        ),
        en=(
            "Count another way: no adding, just a list with whoever played. The `if` is already there.\n"
            "On line 2, create the empty list `played`. On line 5, put `matches` in it with `append`.\n"
            "Click TEST: each number is one account and its matches. A 0 stays out."
        ),
        ja=(
            "別の方法で数えよう。足し算はなし。遊んだ人だけをリストに入れる。`if` はもうできている。\n"
            "2行目で空のリスト `played` を作ろう。5行目で `append` を使って `matches` を入れよう。\n"
            "「テスト」をクリック。数字1つがアカウント1つの試合数。0の人は入れない。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Festa! O segurança já tá na linha 4, de óculos escuros! Falta o salão vazio e a porta! São suas!",
            en=(
                "Party! The bouncer is already on line 4, in sunglasses! We need an empty room and a door! "
                "They're yours!"
            ),
            ja="パーティーだよ！4行目にはサングラスの警備員さん！足りないのは、空っぽの会場と入口！あなたの出番！",
        ),
        concept=line(
            pt_br=(
                "`[]` é uma lista vazia. `append` põe um item no fim dela, um por vez.\n"
                "Dentro de um `if`, ele só roda para quem passou na pergunta. `len` diz quantos ficaram."
            ),
            en=(
                "`[]` is an empty list. `append` puts one item at the end of it, one at a time.\n"
                "Inside an `if`, it runs only for those who pass the question. `len` tells how many stayed."
            ),
            ja=(
                "`[]` は空のリスト。`append` は、その最後に1つずつ追加する。\n"
                "`if` の中に置けば、条件に合ったときだけ動く。`len` は入った数を教えてくれる。"
            ),
        ),
        example=(
            "big = []\nfor size in [8, 2, 9]:\n    if size > 5:\n        big.append(size)\n"
            "print(big)\n# [8, 9]\nprint(len(big))\n# 2"
        ),
        controls=line(
            pt_br=(
                "Digitar: escreva as linhas 2 e 5; o recuo da 5 já está pronto · "
                "Montar com blocos: escolha cada linha numa lista · TESTAR confere 3 listas · Dica, se travar."
            ),
            en=(
                "Type: write lines 2 and 5; the indent of line 5 is already there · "
                "Build with blocks: pick each line from a list · TEST checks 3 lists · Hint, if you get stuck."
            ),
            ja=(
                "入力する：2行目と5行目を書く。5行目の字下げは準備ずみ ・ "
                "ブロックで組む：各行をリストから選ぶ ・ 「テスト」で3つのリストを確認 ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_APPEND,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Cinco contas na fila! Duas nunca jogaram! Monta o salão, abre a porta e aperta TESTAR!",
        en="Five accounts in line! Two never played! Set up the room, open the door and hit TEST!",
        ja="列にアカウントが5つ！2つは一度も遊んでない！会場を作って、入口を開けて、「テスト」！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "São duas coisas! Antes de tudo, um salão sem ninguém! Depois, uma porta que põe um convidado "
                "por vez!"
            ),
            en=(
                "It's two things! First of all, a room with nobody in it! Then a door that lets in one guest at "
                "a time!"
            ),
            ja="やることは2つ！まず、だれもいない会場！それから、お客さんを1人ずつ入れる入口！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "Linha 2: o nome da lista, `=` e colchetes sem nada dentro. Linha 5: o nome dela, um ponto e "
                "`append( )`."
            ),
            en=(
                "Line 2: the list's name, `=` and brackets with nothing inside. Line 5: its name, a dot and "
                "`append( )`."
            ),
            ja="2行目：リストの名前、`=`、中が空の角かっこ。5行目：リストの名前、点、`append( )`。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br="Cola! A sacola do mercado:\n`bag = []`\n`bag.append(fruit)`\nAgora faz com `played` e `matches`!",
            en=(
                "Cheat sheet! The grocery bag:\n`bag = []`\n`bag.append(fruit)`\nNow do it with `played` and "
                "`matches`!"
            ),
            ja="カンペ！買い物袋：\n`bag = []`\n`bag.append(fruit)`\nこれを `played` と `matches` でやってみて！",
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_EMPTY_LIST,
            pt_br="O salão vem primeiro! `played` recebe colchetes vazios! Nem um salgadinho lá dentro!",
            en="The room comes first! `played` gets empty brackets! Not even one snack in there!",
            ja="まず会場！`played` に空の角かっこを入れて！おかし1つ入ってちゃだめ！",
        ),
        step(
            pt_br="A linha 3 chama um por um, e a 4 é o segurança: jogou mais de zero? Pode passar!",
            en="Line 3 calls them one by one, and line 4 is the bouncer: played more than zero? Come in!",
            ja="3行目が1人ずつ呼んで、4行目が警備員さん。0より多く遊んだ？どうぞ！",
        ),
        step(
            LINE_APPEND,
            pt_br="Quem passou entra na lista! O nome dela, um ponto, `append`, e `matches` entre parênteses!",
            en="Whoever passed gets on the list! Its name, a dot, `append`, and `matches` in parentheses!",
            ja="通った人はリストへ！リストの名前、点、`append`、丸かっこの中に `matches`！",
        ),
        step(
            pt_br="E o `len` conta quem ficou! TESTAR! Ninguém somou nada, e a gente vai saber o total!",
            en="And `len` counts who stayed! TEST! Nobody added anything, and we'll know the total!",
            ja="あとは `len` が人数を数える！テスト！足し算してないのに、合計がわかっちゃう！",
        ),
    ),
    feedback={
        ERR_BOTH_BLANK: line(
            pt_br="O segurança tá lá, mas não tem salão nem porta! Linha 2: a lista vazia! Linha 5: o `append`!",
            en="The bouncer is there, but there's no room and no door! Line 2: the empty list! Line 5: `append`!",
            ja="警備員さんはいるのに、会場も入口もない！2行目に空のリスト！5行目に `append`！",
        ),
        ERR_NO_LIST: line(
            pt_br="Todo mundo na porta e cadê a festa?! O `played` não existe ainda! Cria ele vazio na linha 2!",
            en=(
                "Everyone's at the door, and where's the party?! `played` doesn't exist yet! Create it empty on "
                "line 2!"
            ),
            ja="みんな入口にいるのに、会場はどこ？！`played` がまだないよ！2行目で空のまま作って！",
        ),
        ERR_NO_APPEND: line(
            pt_br="O segurança deixou passar, e aí? Não tem porta! Na linha 5, põe `matches` na lista com `append`!",
            en="The bouncer said yes, and then? There's no door! On line 5, put `matches` on the list with `append`!",
            ja="警備員さんは「どうぞ」って言ったのに、入口がない！5行目で `append` を使って `matches` をリストに！",
        ),
        ERR_NOT_A_LIST: line(
            pt_br="Isso não é um salão! Pra caber gente, `played` precisa ser uma lista: colchetes, `[ ]`, sem nada!",
            en="That's not a room! To fit people, `played` has to be a list: brackets, `[ ]`, with nothing inside!",
            ja="それは会場じゃないよ！人を入れるなら `played` はリスト！中が空の角かっこ、`[ ]`！",
        ),
        ERR_PARTY_STARTS_FULL: line(
            pt_br=(
                "Já tem gente lá dentro antes de abrir! Penetra! A lista começa vazia, senão a conta já nasce "
                "errada!"
            ),
            en="Someone's inside before it opened! A gatecrasher! The list starts empty, or the count is born wrong!",
            ja="開く前からだれかいる！もぐりこんだ人！リストは空から始めないと、数が最初からずれちゃう！",
        ),
        ERR_ASSIGNED_APPEND: line(
            pt_br=(
                "O `append` põe na lista e não devolve nada! Com `played =` na frente, você guarda o nada! Tira "
                "o `=`!"
            ),
            en=(
                "`append` puts it on the list and gives nothing back! With `played =`, you store the nothing! "
                "Drop the `=`!"
            ),
            ja=(
                "`append` は入れるだけで、何も返さないの！`played =` をつけると「何もない」を保存しちゃう！`=` を"
                "取って！"
            ),
        ),
        ERR_LOOSE_APPEND: line(
            pt_br=(
                "Porta solta no meio da rua! O `append` precisa saber de qual festa ele é: nome da lista, ponto, "
                "`append`!"
            ),
            en="A door standing in the street! `append` must know whose party it is: list name, dot, `append`!",
            ja="道のまん中にドアだけある！どのパーティーの入口か教えて。リストの名前、点、`append`！",
        ),
        ERR_SQUARE_APPEND: line(
            pt_br="Colchete é pra pegar da lista! O `append` é uma ação, e ação usa parênteses: `( )`!",
            en="Square brackets take from a list! `append` is an action, and actions use parentheses: `( )`!",
            ja="角かっこはリストから取るとき！`append` は動作だから、丸かっこ、`( )` だよ！",
        ),
        ERR_ADDED: line(
            pt_br=(
                "Salão mais número não dá, o Python nem sabe o que é isso! Aqui não se soma, se abre a porta: "
                "`append`!"
            ),
            en=(
                "Room plus number? Python doesn't even know what that is! We don't add here, we open the door: "
                "`append`!"
            ),
            ja="会場＋数字？Python も困っちゃう！ここでは足し算しないの。入口を開けるの、`append`！",
        ),
        ERR_REPLACED: line(
            pt_br="Cada um que entra expulsa a festa inteira! O `=` troca a lista toda! Pra pôr mais um é `append`!",
            en="Every guest kicks out the whole party! `=` swaps the entire list! To add one more, it's `append`!",
            ja="1人入るたびに、全員追い出されてる！`=` はリストを丸ごと取りかえるの！1人増やすなら `append`！",
        ),
        ERR_OTHER_ITEM: line(
            pt_br=(
                "Entrou a pessoa errada! Quem passou pelo segurança se chama `matches`! É esse que vai nos "
                "parênteses!"
            ),
            en=(
                "The wrong guest got in! The one who passed the bouncer is called `matches`! That goes in the "
                "parentheses!"
            ),
            ja="ちがう人が入ってる！警備員さんを通ったのは `matches`！丸かっこに入れるのはそれ！",
        ),
        ERR_PARTY_PYTHON: line(
            pt_br="Travou! O terminal diz a linha! Na 2 é `[ ]`. Na 5 é lista, ponto, `append` e parênteses!",
            en="It crashed! The terminal names the line! On 2 it's `[ ]`. On 5: list, dot, `append`, parentheses!",
            ja="止まっちゃった！ターミナルに行の番号があるよ！2行目は空の角かっこ。5行目はリスト、点、`append`、丸かっこ！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br=(
                "FESTA! Só entrou quem jogou, e quando ninguém jogou o salão ficou vazio! Agora chama a fila de "
                "verdade!"
            ),
            en="PARTY! Only players got in, and when nobody played the room stayed empty! Now call the real line!",
            ja="パーティー！遊んだ人だけ入った！だれも遊んでない日は空っぽ！さあ、本物の列を呼ぼう！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="A porta funciona! Teve ajuda na montagem, mas festa boa ninguém monta sozinho!",
            en="The door works! There was some help setting up, but nobody throws a good party alone!",
            ja="入口、動いてる！準備は手伝ってもらったけど、いいパーティーは1人じゃ作れないの！",
        ),
    },
)
