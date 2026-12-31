"""Roteiro do episódio 1.6: as falas dos 2 desafios, na ordem em que aparecem na tela."""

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
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import (
    NOTE_APPEND,
    NOTE_LOOP_ACCUMULATOR,
)
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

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
