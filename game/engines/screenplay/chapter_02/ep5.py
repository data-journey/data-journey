"""Roteiro do episódio 2.5: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.import_hour.rules import (
    ERR_BACKWARDS,
    ERR_COPIED,
    ERR_NO_IMPORT,
    ERR_NOT_FOUND,
    ERR_ONLY_THE_FILE,
    LINE_IMPORT,
)
from engines.challenges.import_hour.rules import ERR_PYTHON as ERR_IMPORT_PYTHON
from engines.challenges.read_hour.rules import (
    ERR_ASKED_THE_TEXT,
    ERR_BLANK,
    ERR_CALLED,
    ERR_MINUTES,
    ERR_OTHER_HOUR,
    ERR_PIECE_OF_TEXT,
    ERR_WHOLE_DATE,
    LINE_HOUR,
)
from engines.challenges.read_hour.rules import ERR_PYTHON as ERR_HOUR_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_DATES, NOTE_IMPORT
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.5 A -------------------------------------------------------------------------
IMPORT_HOUR = ChallengeLines(
    title=line(pt_br="Não copia. Importa.", en="Don't Copy. Import.", ja="コピーしない。インポートする。"),
    prompt=line(
        pt_br=(
            "A função `local_hour` mora em `local_time.py`. A linha 1 é só um bilhete com o que há lá dentro.\n"
            "Linha 2: traga a `local_hour` desse arquivo para este.\n"
            "Clique em TESTAR: o arquivo de lá muda a cada teste, e a sua linha continua servindo."
        ),
        en=(
            "The function `local_hour` lives in `local_time.py`. Line 1 is just a note of what's in there.\n"
            "Line 2: bring `local_hour` from that file into this one.\n"
            "Click TEST: the other file changes in each test, and your line still works."
        ),
        ja=(
            "関数 `local_hour` は `local_time.py` の中にある。1行目は、その中身のメモ。\n"
            "2行目：そのファイルから `local_hour` を持ってくる。\n"
            "「テスト」をクリック。向こうのファイルが変わっても、君の行はそのまま使える。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Dois relatórios precisam da mesma conta. Duas cópias são dois consertos. Alguém esquece um.",
            en="Two reports need the same math. Two copies mean two repairs. Someone forgets one.",
            ja="2つのレポートに、同じ計算がいる。コピーが2つなら、修理も2回。だれかが、片方を忘れる。",
        ),
        concept=line(
            pt_br=(
                "`from arquivo import funcao` abre o outro arquivo e traz a função pelo nome.\n"
                "O nome do arquivo vai sem o `.py`. A função continua morando lá: consertou lá, consertou aqui.\n"
                "No seu arquivo, `% 24` faz o relógio passar da meia-noite e voltar pro zero."
            ),
            en=(
                "`from file import function` opens the other file and brings the function by its name.\n"
                "The file name goes without `.py`. The function still lives there: fix it there, it's fixed here.\n"
                "In your file, `% 24` makes the clock pass midnight and go back to zero."
            ),
            ja=(
                "`from file import function` は、別のファイルを開いて、名前で関数を持ってくる。\n"
                "ファイル名に `.py` はつけない。関数は向こうに住んだまま。向こうを直せば、こちらも直る。\n"
                "きみのファイルの `% 24` は、時計が24時をこえたら0に戻すしるし。"
            ),
        ),
        example=("# prices.py: def double(price): return price * 2\nfrom prices import double\nprint(double(7))\n# 14"),
        controls=line(
            pt_br="Digitar: escreva a linha 2 · Montar com blocos · TESTAR confere 3 versões do arquivo · Dica.",
            en="Type: write line 2 · Build with blocks · TEST checks 3 versions of the file · Hint.",
            ja="入力する：2行目を書く ・ ブロックで組む ・ 「テスト」で3つの版を確認 ・ ヒント。",
        ),
        note_id=NOTE_IMPORT,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. Ele vai dizer que não conhece a função. Ele tem razão.",
        en="Run it. It will say it doesn't know the function. It's right.",
        ja="実行して。「その関数は知らない」と言う。正しい。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="É pedir emprestado na porta do vizinho! Primeiro qual porta, depois o que você quer!",
            en="It's borrowing from a neighbor! First which door, then what you want!",
            ja="おとなりさんに借りるのと同じ！まずどのドアか、それから何がほしいか！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="Duas palavras: `from`, antes do arquivo. `import`, antes da função. Sem `.py`.",
            en="Two words: `from`, before the file. `import`, before the function. No `.py`.",
            ja="言葉は2つ。ファイルの前に `from`。関数の前に `import`。`.py` はなし。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola com buraco!\n`from ___ import local_hour`\n"
                "Falta o arquivo onde a função mora! O nome está na linha 1, e vai sem o `.py`!"
            ),
            en=(
                "Cheat sheet with gaps!\n`from ___ import local_hour`\n"
                "The gap is the file where the function lives! Its name is on line 1, and goes without `.py`!"
            ),
            ja=(
                "穴あきカンペ！\n`from ___ import local_hour`\n"
                "穴に入るのは、関数が住むファイル！名前は1行目。`.py` はなし！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_IMPORT,
            pt_br="A linha 3 chama a `local_hour`, mas ela mora em outro arquivo! Aqui ninguém conhece ela!",
            en="Line 3 calls `local_hour`, but it lives in another file! Nobody knows it here!",
            ja="3行目で `local_hour` を呼んでるけど、住んでるのは別のファイル！ここではだれも知らない！",
        ),
        step(
            LINE_IMPORT,
            pt_br="Diz de onde vem: `from local_time`! Sem `.py`, que ele já sabe que é Python!",
            en="Say where it comes from: `from local_time`! No `.py`, it already knows it's Python!",
            ja="どこから来るかを書く：`from local_time`！`.py` はいらない。Pythonだって分かってる！",
        ),
        step(
            LINE_IMPORT,
            pt_br="E diz o que você quer: `import local_hour`! Tudo na mesma linha, e ela chega!",
            en="And say what you want: `import local_hour`! All on the same line, and here it comes!",
            ja="それから、ほしいもの：`import local_hour`！全部1行に書けば、やってくる！",
        ),
    ),
    feedback={
        ERR_NO_IMPORT: line(
            pt_br="A linha 2 está vazia, e a linha 3 chama alguém que não chegou. Traga a `local_hour`.",
            en="Line 2 is empty, and line 3 calls someone who never arrived. Bring `local_hour`.",
            ja="2行目が空で、3行目はまだ来ていない関数を呼んでいる。`local_hour` を連れてきて。",
        ),
        ERR_COPIED: line(
            pt_br="Você copiou. O arquivo de lá foi consertado, e a sua cópia não ficou sabendo. Apaga. Importa.",
            en="You copied it. The other file got fixed, and your copy never heard. Delete it. Import it.",
            ja="コピーした。向こうは直ったのに、コピーは知らないまま。消して。インポートして。",
        ),
        ERR_BACKWARDS: line(
            pt_br="Você usou a função como se fosse arquivo. O arquivo é `local_time`. Ele vem depois do `from`.",
            en="You used the function as if it were a file. The file is `local_time`. It goes after `from`.",
            ja="関数を、ファイルのように書いている。ファイルは `local_time`。`from` のあとに書く。",
        ),
        ERR_NOT_FOUND: line(
            pt_br="O Python procurou e não achou. Confira letra por letra: arquivo `local_time`, função `local_hour`.",
            en="Python looked and found nothing. Check letter by letter: file `local_time`, function `local_hour`.",
            ja="探したけれど、なかった。1文字ずつ確認。ファイルは `local_time`、関数は `local_hour`。",
        ),
        ERR_ONLY_THE_FILE: line(
            pt_br="Chegou o arquivo fechado. A linha 3 chama a função pelo nome. Use `from` e peça a função.",
            en="The file arrived closed. Line 3 calls the function by name. Use `from` and ask for the function.",
            ja="ファイルは届いたけれど、閉じたまま。3行目は関数を名前で呼ぶ。`from` で関数を指定して。",
        ),
        ERR_IMPORT_PYTHON: line(
            pt_br="O Python não leu a linha 2. A ordem é `from`, o arquivo, `import`, a função.",
            en="Python couldn't read line 2. The order is `from`, the file, `import`, the function.",
            ja="Pythonが2行目を読めない。順番は `from`、ファイル、`import`、関数。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Três versões, a mesma linha. ...Vou importar isso no meu. Não mexe no nome.",
            en="Three versions, the same line. ...I'll import this into mine. Don't change the name.",
            ja="版が3つで、行は1つ。...私のほうでもインポートする。名前、変えないで。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Chegou. Um arquivo só. Quando quebrar, você sabe onde consertar.",
            en="It arrived. One single file. When it breaks, you'll know where to fix it.",
            ja="届いた。ファイルは1つだけ。壊れたとき、直す場所が分かる。",
        ),
    },
)

# Desafio 2.5 B -------------------------------------------------------------------------
READ_HOUR = ChallengeLines(
    title=line(pt_br="A que horas você nasceu?", en="What Time Were You Born?", ja="何時に生まれたの？"),
    prompt=line(
        pt_br=(
            "`text` é uma data escrita em letras. A linha 3 já a transforma numa data de verdade: `moment`.\n"
            "Linha 4: pegue só a hora que `moment` guarda.\n"
            "Clique em TESTAR: cada ficha diz a hora em que a conta foi criada."
        ),
        en=(
            "`text` is a date written in letters. Line 3 already turns it into a real date: `moment`.\n"
            "Line 4: take only the hour that `moment` keeps.\n"
            "Click TEST: each card tells the hour the account was created."
        ),
        ja=(
            "`text` は文字で書いた日付。3行目で、本物の日付 `moment` に変えてある。\n"
            "4行目：`moment` の中から、「時」だけを取り出す。\n"
            "「テスト」をクリック。カードごとに、アカウントが作られた時間が出る。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="No arquivo, a data é um desenho de data. Não responde pergunta. Vira data primeiro. Aí responde.",
            en="In the file, a date is a drawing of a date. It answers nothing. Turn it into a date. Then ask.",
            ja="ファイルの中の日付は、日付の絵。何も答えない。まず日付にする。それから聞く。",
        ),
        concept=line(
            pt_br=(
                "`datetime.fromisoformat(texto)` lê o texto e devolve uma data com partes separadas.\n"
                "Cada parte sai com um ponto: `.year`, `.month`, `.day`, `.hour`, `.minute`. Sem parênteses: "
                "é um dado guardado ali, não uma ação."
            ),
            en=(
                "`datetime.fromisoformat(text)` reads the text and gives back a date with separate parts.\n"
                "Each part comes out with a dot: `.year`, `.month`, `.day`, `.hour`, `.minute`. No parentheses: "
                "it's a value kept there, not an action."
            ),
            ja=(
                "`datetime.fromisoformat(text)` は文字を読んで、部品に分かれた日付を返す。\n"
                "部品は点で取り出す：`.year`、`.month`、`.day`、`.hour`、`.minute`。"
                "丸かっこはなし。動作ではなく、しまってある値だから。"
            ),
        ),
        example=(
            "from datetime import datetime\n"
            'party = datetime.fromisoformat("2026-06-12T19:30:00")\nprint(party.day)\nprint(party.minute)\n# 12\n# 30'
        ),
        controls=line(
            pt_br="Digitar: escreva o pedaço da linha 4 · Montar com blocos · TESTAR confere 3 fichas · Dica.",
            en="Type: write the piece on line 4 · Build with blocks · TEST checks 3 cards · Hint.",
            ja="入力する：4行目の続きを書く ・ ブロックで組む ・ 「テスト」で3枚のカードを確認 ・ ヒント。",
        ),
        note_id=NOTE_DATES,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. Ele vai responder com a data inteira. Você perguntou só a hora.",
        en="Run it. It will answer with the whole date. You only asked for the hour.",
        ja="実行して。日付が全部出る。聞きたいのは、時間だけ。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="O gelo já derreteu na linha 3! Agora é só tirar o reloginho da hora e deixar o resto!",
            en="The ice already melted on line 3! Now just take out the hour dial and leave the rest!",
            ja="氷は3行目でもうとけてる！あとは「時」の時計だけ取って、残りは置いておく！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="Quem sabe a hora é `moment`. Um ponto, e o nome da parte em inglês. Sem parênteses.",
            en="`moment` is the one that knows the hour. A dot, and the name of the part. No parentheses.",
            ja="時間を知っているのは `moment`。点を打って、部品の名前。丸かっこはなし。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola com buraco!\n`moment.___`\n"
                "Falta a parte do relógio que você quer, em inglês! Uma palavra, sem parênteses!"
            ),
            en=(
                "Cheat sheet with gaps!\n`moment.___`\n"
                "The gap is the part of the clock you want! One word, no parentheses!"
            ),
            ja=("穴あきカンペ！\n`moment.___`\n穴に入るのは、時計のどこがほしいか！英語で1語、丸かっこなし！"),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_HOUR,
            pt_br="`text` é só letra! Parece data, mas se você pergunta a hora, ele nem entende a pergunta!",
            en="`text` is only letters! It looks like a date, but it doesn't even understand the question!",
            ja="`text` はただの文字！日付に見えるけど、時間を聞いても、質問が通じない！",
        ),
        step(
            LINE_HOUR,
            pt_br="A linha 3 fez a data de verdade, e ela se chama `moment`! É pra ela que a gente pergunta!",
            en="Line 3 made the real date, and it's called `moment`! That's the one we ask!",
            ja="3行目で本物の日付ができた！名前は `moment`！聞く相手はこっち！",
        ),
        step(
            LINE_HOUR,
            pt_br="Ponto e o nome da parte: `moment.hour`! Sem parênteses, que a hora já está guardada lá!",
            en="A dot and the name of the part: `moment.hour`! No parentheses, the hour is already in there!",
            ja="点と、部品の名前：`moment.hour`！時間はもう中にあるから、丸かっこはいらない！",
        ),
    ),
    feedback={
        ERR_BLANK: line(
            pt_br="A linha 4 não diz o que `hour` recebe. Pergunte a hora para `moment`.",
            en="Line 4 doesn't say what `hour` gets. Ask `moment` for the hour.",
            ja="4行目の `hour` に入れるものがない。`moment` に時間を聞いて。",
        ),
        ERR_ASKED_THE_TEXT: line(
            pt_br="Esse não guarda hora. `text` é letra. A data de verdade nasceu na linha 3, e é `moment`.",
            en="That one keeps no hour. `text` is letters. The real date was born on line 3: `moment`.",
            ja="それは時間を持っていない。`text` は文字。本物の日付は、3行目の `moment`。",
        ),
        ERR_CALLED: line(
            pt_br="Parênteses são para pedir uma ação. A hora já está guardada. Tire os dois e leia.",
            en="Parentheses ask for an action. The hour is already kept there. Remove both and read it.",
            ja="丸かっこは、動作を頼むとき。時間はもう、しまってある。外して、読むだけ。",
        ),
        ERR_HOUR_PYTHON: line(
            pt_br="O Python parou. Confira `moment`, o ponto e `hour`, tudo junto, sem espaço.",
            en="Python stopped. Check `moment`, the dot and `hour`, all together, no spaces.",
            ja="Pythonが止まった。`moment`、点、`hour` を確認。間を空けずに書く。",
        ),
        ERR_WHOLE_DATE: line(
            pt_br="Veio a data inteira. Falta dizer qual parte você quer. Um ponto, e o nome dela.",
            en="The whole date came out. Say which part you want. A dot, and its name.",
            ja="日付が全部出た。どの部品がほしいか、言っていない。点と、その名前を。",
        ),
        ERR_MINUTES: line(
            pt_br="Doze são os minutos. Eram três e doze. A hora é o outro ponteiro.",
            en="Twelve is the minutes. It was three twelve. The hour is the other hand.",
            ja="12は「分」。3時12分だから。「時」は、もう一つの針。",
        ),
        ERR_PIECE_OF_TEXT: line(
            pt_br="Você recortou o texto. Saiu `03`, com zero na frente: ainda é letra. Peça a hora para a data.",
            en="You cut the text. Out came `03`, with a zero in front: still letters. Ask the date for the hour.",
            ja="文字を切り取った。出たのは `03`。0つきだから、まだ文字。時間は、日付に聞いて。",
        ),
        ERR_OTHER_HOUR: line(
            pt_br="Não é a hora da ficha. Cada ficha tem a sua. A resposta tem que sair de `moment`.",
            en="That isn't the card's hour. Each card has its own. The answer has to come from `moment`.",
            ja="カードの時間と違う。時間は、カードごとに別。答えは `moment` から出すこと。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Três. Três. E vinte e uma, que é o seu amigo. Agora faz com todas.",
            en="Three. Three. And twenty-one, which is your friend. Now do all of them.",
            ja="3時。3時。21時は、君の友だち。次は、全員分。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="A data respondeu. Sem parênteses. Guarda isso, porque o `.hour` engana muita gente.",
            en="The date answered. No parentheses. Remember that, because `.hour` fools a lot of people.",
            ja="日付が答えた。丸かっこなしで。覚えておいて。`.hour` は、よく間違える。",
        ),
    },
)
