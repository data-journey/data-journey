"""Roteiro do episódio 1.2: as falas dos 2 desafios, na ordem em que aparecem na tela."""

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
from engines.challenges.read_error.rules import ERR_FIRST_NAME, ERR_NEW_NAME, ERR_SECOND_NAME
from engines.challenges.read_error.rules import ERR_PYTHON as ERR_READ_PYTHON
from engines.challenges.read_error.rules import ERR_TEXT_DIFFERS as ERR_READ_DIFFERS
from engines.challenges.read_error.rules import LINE_MESSAGE as LINE_READ_MESSAGE
from engines.challenges.read_error.rules import LINE_PRINT as LINE_READ_PRINT
from engines.challenges.welcome_message.rules import (
    ERR_ONE_ACCOUNT,
)
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import (
    NOTE_READ_ERROR,
    NOTE_TEXT_METHODS,
)
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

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
