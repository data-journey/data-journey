"""Roteiro do episódio 2.9: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.same_second.rules import (
    ERR_ALWAYS_ONE,
    ERR_EVERYONE,
    ERR_NEVER_ADDS,
    ERR_NO_RESERVE,
    ERR_ONLY_PEOPLE,
    ERR_OTHER_COUNTS,
    ERR_STILL_TEXT,
    LINE_COUNT,
    LINE_OPEN,
    LINE_SUSPECT,
)
from engines.challenges.same_second.rules import ERR_BLANK as ERR_SECOND_BLANK
from engines.challenges.same_second.rules import ERR_PYTHON as ERR_SECOND_PYTHON
from engines.challenges.stop_report.rules import (
    ERR_BLANK,
    ERR_LOOSE_ERROR,
    ERR_NO_MESSAGE,
    ERR_PYTHON,
    ERR_RAISED_TEXT,
    ERR_STILL_PUBLISHED,
    LINE_STOP,
)
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_COUNT_GROUP, NOTE_RAISE
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.9 A ------------------------------------------------------------------------
STOP_REPORT = ChallengeLines(
    title=line(
        pt_br="O script disse não",
        en="The Script Said No",
        ja="スクリプトの「だめ」",
    ),
    prompt=line(
        pt_br=(
            "O total passou do esperado, e o relatório sai assim mesmo, bonito e errado.\n"
            "Linha 4: quando os totais não baterem, pare o programa com um `ValueError` e um recado seu.\n"
            "Clique em TESTAR: só o total certo é publicado."
        ),
        en=(
            "The total went past the expected one, and the report goes out anyway, pretty and wrong.\n"
            "Line 4: when the totals don't match, stop the program with a `ValueError` and a message of yours.\n"
            "Click TEST: only the right total gets published."
        ),
        ja=(
            "合計が予定より多いのに、レポートはそのまま出てしまう。きれいで、間違ったまま。\n"
            "4行目：合計が合わないとき、`ValueError` と自分のメッセージで、プログラムを止める。\n"
            "「テスト」をクリック。正しい合計だけが公開される。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Pediram um número bonito. Este é falso. Avisar e publicar assim mesmo não é avisar.",
            en="They asked for a pretty number. This one is false. Warning and publishing anyway isn't warning.",
            ja="きれいな数字を頼まれた。これは、うそ。知らせながら公開するのは、知らせたことにならない。",
        ),
        concept=line(
            pt_br=(
                "`raise` para o programa de propósito e mostra o recado que você escreveu: `raise "
                'ValueError("recado")`.\n'
                "O que vem depois não roda. Quem lê a tela sabe o motivo."
            ),
            en=(
                "`raise` stops the program on purpose and shows the message you wrote: `raise "
                'ValueError("message")`.\n'
                "Whatever comes after doesn't run. Whoever reads the screen knows why."
            ),
            ja=(
                "`raise` は、わざとプログラムを止めて、書いたメッセージを見せる：`raise "
                'ValueError("message")`。\n'
                "その先は動かない。画面を見た人には、理由が分かる。"
            ),
        ),
        example=(
            "cookies = 0\n"
            'if cookies == 0:\n    raise ValueError("no cookies left")\n'
            'print("snack time")\n'
            "# ValueError: no cookies left"
        ),
        controls=line(
            pt_br="Digitar: escreva a linha 4 · Montar com blocos · TESTAR confere 3 totais · Dica.",
            en="Type: write line 4 · Build with blocks · TEST checks 3 totals · Hint.",
            ja="入力する：4行目を書く ・ ブロックで組む ・ 「テスト」で3つの合計を確認 ・ ヒント。",
        ),
        note_id=NOTE_RAISE,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. Ele reclama e publica. Parece muita gente que eu conheço.",
        en="Run it. It complains and publishes. Like many people I know.",
        ja="実行して。文句を言いながら公開する。そういう人、よく知ってる。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Puxa a alavanca vermelha! A impressora para, e você levanta a bandeirinha explicando!",
            en="Pull the red lever! The printer stops, and you raise the little flag that explains it!",
            ja="赤いレバーを引いて！プリンターが止まるから、旗を上げて説明しよう！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="`raise`, depois o tipo do erro, `ValueError`. Entre parênteses e aspas, o motivo.",
            en="`raise`, then the kind of error, `ValueError`. In parentheses and quotes, the reason.",
            ja="`raise`、次にエラーの種類 `ValueError`。丸かっこと引用符の中に、理由。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola com buraco!\n`raise ___("totals differ")`\n'
                "Falta o tipo do erro! É o de valor errado, o mesmo que derrubou a gente na segunda!"
            ),
            en=(
                'Cheat sheet with gaps!\n`raise ___("totals differ")`\n'
                "The gap is the type of error! The one for a wrong value, the same that knocked us down on Monday!"
            ),
            ja=(
                '穴あきカンペ！\n`raise ___("totals differ")`\n'
                "穴に入るのは、エラーの種類！値がおかしいときの、月曜に倒れたあれ！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_STOP,
            pt_br="O `print` só fala! O programa ouve, acha interessante e continua!",
            en="`print` only talks! The program listens, finds it interesting and keeps going!",
            ja="`print` はしゃべるだけ！プログラムは「へえ」って聞いて、そのまま進んじゃう！",
        ),
        step(
            LINE_STOP,
            pt_br="Quem puxa o freio é o `raise`! Com o tipo do erro: `raise ValueError`!",
            en="The one that pulls the brake is `raise`! With the kind of error: `raise ValueError`!",
            ja="ブレーキを引くのは `raise`！エラーの種類もつけて：`raise ValueError`！",
        ),
        step(
            LINE_STOP,
            pt_br='E o recado, pra ninguém ficar perdido: `raise ValueError("totals differ")`!',
            en='And the message, so nobody is lost: `raise ValueError("totals differ")`!',
            ja='みんなが困らないように、メッセージも：`raise ValueError("totals differ")`！',
        ),
    ),
    feedback={
        ERR_BLANK: line(
            pt_br="O `if` ficou sem nada dentro. O que acontece quando não bate?",
            en="The `if` has nothing inside. What happens when it doesn't match?",
            ja="`if` の中が空。合わないとき、どうする？",
        ),
        ERR_RAISED_TEXT: line(
            pt_br="`raise` não levanta texto. Levanta um erro. Ponha o texto dentro de `ValueError(...)`.",
            en="`raise` doesn't raise text. It raises an error. Put the text inside `ValueError(...)`.",
            ja="`raise` に文字だけは渡せない。エラーを渡す。文字は `ValueError(...)` の中に。",
        ),
        ERR_NO_MESSAGE: line(
            pt_br="Parou. E não disse por quê. Escreva o recado entre os parênteses.",
            en="It stopped. And it didn't say why. Write the message in the parentheses.",
            ja="止まった。でも、理由を言っていない。丸かっこの中にメッセージを書いて。",
        ),
        ERR_PYTHON: line(
            pt_br=(
                "O Python parou, mas não do jeito que você mandou. Confira `raise`, `ValueError`, parênteses e aspas."
            ),
            en="Python stopped, but not the way you told it to. Check `raise`, `ValueError`, parentheses and quotes.",
            ja="止まったけれど、君が止めたのではない。`raise`、`ValueError`、丸かっこ、引用符を確認して。",
        ),
        ERR_LOOSE_ERROR: line(
            pt_br="Você criou o erro e deixou em cima da mesa. Quem puxa o freio é o `raise`, na frente dele.",
            en="You made the error and left it on the desk. `raise`, in front of it, is what pulls the brake.",
            ja="エラーを作って、机に置いただけ。ブレーキを引くのは、前につける `raise`。",
        ),
        ERR_STILL_PUBLISHED: line(
            pt_br="O número errado saiu assim mesmo. Falar não para. `raise` para.",
            en="The wrong number went out anyway. Talking doesn't stop it. `raise` does.",
            ja="間違った数字が、そのまま出た。言うだけでは止まらない。`raise` なら止まる。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Pediram um número bonito. O script disse não. Gostei dele.",
            en="They asked for a pretty number. The script said no. I like it.",
            ja="きれいな数字を頼まれて、スクリプトは断った。気に入った。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Parou, e disse por quê. Alguém vai reclamar. É assim que se sabe que funcionou.",
            en="It stopped, and said why. Someone will complain. That's how you know it worked.",
            ja="止まって、理由も言った。だれかが文句を言う。それが、動いている証拠。",
        ),
    },
)

# Desafio 2.9 B ------------------------------------------------------------------------
SAME_SECOND = ChallengeLines(
    title=line(
        pt_br="Três, sete e sete",
        en="Three, Seven, Seven",
        ja="3時7分7秒",
    ),
    prompt=line(
        pt_br=(
            "Nada novo hoje: é a semana inteira em três linhas. Cada conta traz o horário em que nasceu e os dias "
            "que jogou.\n"
            "Linha 4: abra o texto. Linha 5: fique só com quem nunca jogou. "
            "Linha 6: some 1 na contagem daquele horário.\n"
            "Clique em TESTAR: sai quantas suspeitas nasceram em cada segundo."
        ),
        en=(
            "Nothing new today: it's the whole week in three lines. Each account brings the time it was born and "
            "the days it played.\n"
            "Line 4: open the text. Line 5: keep only those who never played. "
            "Line 6: add 1 to the count of that time.\n"
            "Click TEST: out comes how many suspects were born in each second."
        ),
        ja=(
            "今日は新しいことなし。この1週間を、3行で。どのアカウントにも、生まれた時刻と、遊んだ日数がある。\n"
            "4行目：文字を開く。5行目：一度も遊んでいない人だけ残す。6行目：その時刻の数に1を足す。\n"
            "「テスト」をクリック。1秒ごとに、あやしいアカウントがいくつ生まれたか分かる。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Gente não aperta botão junto. Conte por segundo. Se for gente, ninguém empata.",
            en="People don't press a button together. Count by the second. If they're people, nobody ties.",
            ja="人は、同時にボタンを押せない。1秒ごとに数えて。人間なら、重ならない。",
        ),
        concept=line(
            pt_br=(
                "Você já sabe as três peças: `json.loads` abre o texto, o `if` separa, e o dicionário conta.\n"
                "`totais.get(nome, 0)` devolve 0 quando o nome ainda não está lá. Assim, a primeira vez também "
                "soma."
            ),
            en=(
                "You already know the three pieces: `json.loads` opens the text, `if` separates, and the "
                "dictionary counts.\n"
                "`totals.get(name, 0)` gives 0 when the name isn't there yet. That way the first time adds up too."
            ),
            ja=(
                "3つとも、もう知っている。`json.loads` で文字を開き、`if` で分けて、辞書で数える。\n"
                "`totals.get(name, 0)` は、名前がまだないとき0を返す。だから、1回目もちゃんと足せる。"
            ),
        ),
        example=(
            "totals = {}\n"
            'for pet in ["cat", "dog", "cat"]:\n    totals[pet] = totals.get(pet, 0) + 1\n'
            "print(totals)\n"
            "# {'cat': 2, 'dog': 1}"
        ),
        controls=line(
            pt_br="Digitar: escreva nas linhas 4, 5 e 6 · Montar com blocos · TESTAR confere 3 dias · Dica.",
            en="Type: write on lines 4, 5 and 6 · Build with blocks · TEST checks 3 days · Hint.",
            ja="入力する：4、5、6行目 ・ ブロックで組む ・ 「テスト」で3日分を確認 ・ ヒント。",
        ),
        note_id=NOTE_COUNT_GROUP,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. O texto está fechado de novo. Você já abriu um desses na quarta.",
        en="Run it. The text is folded again. You opened one of these on Wednesday.",
        ja="実行して。また文字が閉じている。水曜日に、一度開いたでしょう。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Abre o envelope, separa quem nunca jogou, e faz um montinho por segundo! Igual aos grãos!",
            en="Open the envelope, pick those who never played, and make one pile per second! Like the beans!",
            ja="封筒を開けて、遊んでない子を分けて、1秒ごとに山を作る！豆のときと同じ！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="`row[0]` é o horário. `row[1]`, os dias. Nunca jogou é igual a zero, com dois sinais de igual.",
            en="`row[0]` is the time. `row[1]`, the days. Never played equals zero, with two equal signs.",
            ja="`row[0]` が時刻。`row[1]` が日数。遊んでいない人は0。イコールは2つ。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola com buraco!\n`for row in json.loads(___):`\n`if row[1] == ___:`\n"
                "`counts[row[0]] = counts.get(row[0], 0) + ___`\n"
                "O texto, os dias de quem nunca jogou e quanto cada conta soma!"
            ),
            en=(
                "Cheat sheet with gaps!\n`for row in json.loads(___):`\n`if row[1] == ___:`\n"
                "`counts[row[0]] = counts.get(row[0], 0) + ___`\n"
                "The text, the days of who never played and how much each account adds!"
            ),
            ja=(
                "穴あきカンペ！\n`for row in json.loads(___):`\n`if row[1] == ___:`\n"
                "`counts[row[0]] = counts.get(row[0], 0) + ___`\n"
                "文字、一度も遊んでいない人の日数、そして1つ分の数！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_OPEN,
            pt_br="Primeiro o envelope: `json.loads(text)`! Aí cada `row` é uma conta de verdade!",
            en="The envelope first: `json.loads(text)`! Then each `row` is a real account!",
            ja="まず封筒：`json.loads(text)`！これで `row` が本物のアカウントになる！",
        ),
        step(
            LINE_SUSPECT,
            pt_br="Agora separa: `row[1] == 0`! Zero dias é quem ganhou o bônus e foi embora!",
            en="Now separate: `row[1] == 0`! Zero days means they took the bonus and left!",
            ja="次に分ける：`row[1] == 0`！0日は、ボーナスだけもらって帰った子！",
        ),
        step(
            LINE_COUNT,
            pt_br="E um montinho por segundo: `counts.get(row[0], 0) + 1`! Se não tem montinho, começa do zero!",
            en="And one pile per second: `counts.get(row[0], 0) + 1`! No pile yet? It starts from zero!",
            ja="それから1秒ごとの山：`counts.get(row[0], 0) + 1`！山がなければ、0から始まる！",
        ),
    ),
    feedback={
        ERR_SECOND_BLANK: line(
            pt_br="Falta uma linha. São três: abrir, separar, contar.",
            en="One line is missing. There are three: open, separate, count.",
            ja="1行足りない。全部で3つ。開く、分ける、数える。",
        ),
        ERR_STILL_TEXT: line(
            pt_br="Ainda é texto. Letra não tem horário. Linha 4: `json.loads`.",
            en="It's still text. Letters have no time. Line 4: `json.loads`.",
            ja="まだ文字のまま。文字に時刻はない。4行目に `json.loads`。",
        ),
        ERR_NO_RESERVE: line(
            pt_br="Na primeira vez, o segundo ainda não está no dicionário. Use `.get`, com 0 de reserva.",
            en="The first time, that second isn't in the dictionary yet. Use `.get`, with 0 as the spare.",
            ja="1回目は、その時刻がまだ辞書にない。`.get` を使って。なければ0。",
        ),
        ERR_SECOND_PYTHON: line(
            pt_br="O Python parou. Leia a linha que ele apontou. As outras duas podem estar certas.",
            en="Python stopped. Read the line it points to. The other two may be right.",
            ja="Pythonが止まった。指している行を読んで。ほかの2行は、合っているかもしれない。",
        ),
        ERR_EVERYONE: line(
            pt_br="Você contou gente junto. Quem jogou não é suspeito. Linha 5: dias iguais a zero.",
            en="You counted people too. Those who played aren't suspects. Line 5: days equal to zero.",
            ja="人間まで数えている。遊んだ人は、あやしくない。5行目：日数が0。",
        ),
        ERR_ONLY_PEOPLE: line(
            pt_br="Ficou só quem jogou. Essas são as inocentes. Inverte a pergunta.",
            en="Only those who played are left. Those are the innocent ones. Flip the question.",
            ja="残ったのは、遊んだ人だけ。その人たちは無実。質問を逆に。",
        ),
        ERR_ALWAYS_ONE: line(
            pt_br="Cada segundo parou em 1. Você escreve por cima em vez de somar ao que já tinha.",
            en="Every second stopped at 1. You're writing over it instead of adding to what was there.",
            ja="どの時刻も1で止まる。前の数に足さないで、上から書いている。",
        ),
        ERR_NEVER_ADDS: line(
            pt_br="Todos ficaram em zero. Você leu quanto já tinha, mas não somou esta conta.",
            en="They all stayed at zero. You read what was there, but never added this account.",
            ja="全部0のまま。今の数は読めている。でも、このアカウントの分を足していない。",
        ),
        ERR_OTHER_COUNTS: line(
            pt_br="A conta não fecha com a lista. Confira: horário é `row[0]`, dias é `row[1]`.",
            en="The count doesn't match the list. Check: time is `row[0]`, days is `row[1]`.",
            ja="数が、リストと合わない。時刻は `row[0]`、日数は `row[1]`。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="...Duas no mesmo segundo. Roda com a semana inteira. Agora.",
            en="...Two in the same second. Run it on the whole week. Now.",
            ja="...同じ1秒に、2つ。1週間分で実行して。今すぐ。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Contou. Por segundo. Passa a semana inteira aí dentro e não pisca.",
            en="You counted. By the second. Put the whole week through it, and don't blink.",
            ja="数えられた。1秒ごとに。1週間分を入れて。まばたきしないで。",
        ),
    },
)
