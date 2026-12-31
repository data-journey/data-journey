"""Roteiro do episódio 1.5: as falas dos 2 desafios, na ordem em que aparecem na tela."""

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
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA
from engines.data.glossary_model import (
    NOTE_LIST_INDEX,
    NOTE_SLICE,
)
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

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
