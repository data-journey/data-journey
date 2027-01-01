"""Roteiro do episódio 2.2: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.sort_cards.rules import (
    ERR_NO_KEY,
    ERR_NO_LAMBDA,
    ERR_NOT_ORDERED,
    ERR_OTHER_FIELD,
    ERR_TEXT_KEY,
    ERR_TIE_BROKEN,
    ERR_UPSIDE_DOWN,
    ERR_WHOLE_CARD,
    LINE_KEY,
)
from engines.challenges.sort_cards.rules import ERR_PYTHON as ERR_CARDS_PYTHON
from engines.challenges.sort_points.rules import ERR_ARRIVAL, ERR_ASCENDING, ERR_NO_ORDER, ERR_OTHER_LIST, LINE_ORDER
from engines.challenges.sort_points.rules import ERR_PYTHON as ERR_POINTS_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_LAMBDA, NOTE_SORTED
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.2 A -------------------------------------------------------------------------
SORT_POINTS = ChallengeLines(
    title=line(pt_br="O Maior Primeiro", en="Biggest First", ja="大きい順"),
    prompt=line(
        pt_br=(
            "`sorted(points)` devolve os pontos em ordem, mas do menor para o maior. O último lugar fica no topo.\n"
            "Linha 2: peça a mesma lista do maior para o menor.\n"
            "Clique em TESTAR: nas 3 listas, o número do topo é o maior."
        ),
        en=(
            "`sorted(points)` gives back the points in order, but from smallest to biggest. Last place is on top.\n"
            "Line 2: ask for the same list from biggest to smallest.\n"
            "Click TEST: in all 3 lists, the number on top is the biggest."
        ),
        ja=(
            "`sorted(points)` は点を順番に並べて返す。でも、小さい順。最下位がいちばん上に来る。\n"
            "2行目：同じリストを、大きい順で頼む。\n"
            "「テスト」をクリック。3つのリストで、先頭がいちばん大きい数になればいい。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="O ranking começa por quem fez 3 pontos. Inverta antes que alguém comemore.",
            en="The ranking starts with whoever made 3 points. Flip it before somebody celebrates.",
            ja="ランキングの先頭が3点の人。だれかが喜ぶ前に、逆にして。",
        ),
        concept=line(
            pt_br=(
                "`sorted(lista)` devolve uma lista nova, do menor para o maior. A lista original não muda.\n"
                "`reverse=True`, depois da vírgula, vira a ordem: do maior para o menor. `True` quer dizer sim e "
                "começa com maiúscula."
            ),
            en=(
                "`sorted(values)` gives back a new list, from smallest to biggest. The original list doesn't "
                "change.\n"
                "`reverse=True`, after the comma, flips the order: biggest to smallest. `True` means yes and starts "
                "with a capital letter."
            ),
            ja=(
                "`sorted(values)` は、小さい順の新しいリストを返す。もとのリストは変わらない。\n"
                "コンマのあとの `reverse=True` で、大きい順になる。`True` は「はい」の意味で、最初は大文字。"
            ),
        ),
        example=(
            "prices = [7, 2, 5]\nprint(sorted(prices))\nprint(sorted(prices, reverse=True))\n# [2, 5, 7]\n# [7, 5, 2]"
        ),
        controls=line(
            pt_br="Digitar: escreva o pedaço da linha 2 · Montar com blocos · TESTAR confere 3 listas · Dica.",
            en="Type: write the piece on line 2 · Build with blocks · TEST checks 3 lists · Hint.",
            ja="入力する：2行目の続きを書く ・ ブロックで組む ・ 「テスト」で3つのリストを確認 ・ ヒント。",
        ),
        note_id=NOTE_SORTED,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda e olha o primeiro número. Você daria o troféu a ele?",
        en="Run it and look at the first number. Would you give it the trophy?",
        ja="実行して、最初の数を見る。その人にトロフィーを渡す？",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="A fila tá certinha, só que de costas! O `sorted` aceita mais um pedido depois da lista!",
            en="The line is neat, it's just facing backwards! `sorted` takes one more request after the list!",
            ja="列はきれい！でも後ろ向き！`sorted` には、リストのあとにもう1つお願いできるよ！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="Dentro dos parênteses: `points`, vírgula, `reverse`, um sinal de igual e `True`, com maiúscula.",
            en="Inside the parentheses: `points`, a comma, `reverse`, one equals sign and `True`, with a capital.",
            ja="丸かっこの中は、`points`、コンマ、`reverse`、イコール1つ、大文字で始まる `True`。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br="Cola da lanchonete!\n`sorted(prices, reverse=True)`\nTroca `prices` pela lista daqui!",
            en="Snack bar cheat sheet!\n`sorted(prices, reverse=True)`\nSwap `prices` for the list here!",
            ja="売店のカンペ！\n`sorted(prices, reverse=True)`\n`prices` をここのリストの名前に変えて！",
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_ORDER,
            pt_br="`sorted(points)` deu `[3, 40, 8450, 9120]`! Tá em ordem, só que o topo é o menor!",
            en="`sorted(points)` gave `[3, 40, 8450, 9120]`! It's in order, but the top one is the smallest!",
            ja="`sorted(points)` は `[3, 40, 8450, 9120]`！順番どおり。でも先頭がいちばん小さい！",
        ),
        step(
            LINE_ORDER,
            pt_br="Depois de `points`, põe uma vírgula e `reverse=True`! É a alavanca que vira a fila!",
            en="After `points`, add a comma and `reverse=True`! It's the lever that turns the line around!",
            ja="`points` のあとに、コンマと `reverse=True`！列をくるっと回すレバー！",
        ),
        step(
            LINE_ORDER,
            pt_br="Fica `sorted(points, reverse=True)`! O 9120 sobe pro topo e o 3 vai lá pro fim!",
            en="It becomes `sorted(points, reverse=True)`! 9120 climbs to the top and 3 goes to the end!",
            ja="`sorted(points, reverse=True)` の完成！9120が先頭へ、3は最後へ！",
        ),
    ),
    feedback={
        ERR_NO_ORDER: line(
            pt_br="A linha 2 não diz o que `ranking` recebe. Chame o `sorted` e entregue a lista de pontos.",
            en="Line 2 doesn't say what `ranking` gets. Call `sorted` and hand it the list of points.",
            ja="2行目の `ranking` に入れるものがない。`sorted` を呼んで、点のリストを渡す。",
        ),
        ERR_POINTS_PYTHON: line(
            pt_br="O Python não entendeu o pedido. Confira a vírgula, `reverse` e `True` com T maiúsculo.",
            en="Python didn't understand the request. Check the comma, `reverse` and `True` with a capital T.",
            ja="Pythonに伝わっていない。コンマと `reverse`、大文字のTで始まる `True` を確認。",
        ),
        ERR_ASCENDING: line(
            pt_br="Está em ordem. Na ordem errada. Quem fez 3 pontos já está ligando pra família.",
            en="It is in order. The wrong order. The one with 3 points is already calling the family.",
            ja="順番には、なっている。逆の順番。3点の人が、もう家族に電話している。",
        ),
        ERR_ARRIVAL: line(
            pt_br="Essa é a lista do jeito que chegou. Ninguém ordenou nada. Falta o `sorted`.",
            en="That's the list the way it arrived. Nobody sorted anything. `sorted` is missing.",
            ja="それは、届いたままのリスト。だれも並べていない。`sorted` が足りない。",
        ),
        ERR_OTHER_LIST: line(
            pt_br="O ranking precisa de todos os pontos, do maior para o menor. Compare Esperado e Saiu.",
            en="The ranking needs every point, from biggest to smallest. Compare Expected and Got.",
            ja="ランキングには全員の点が必要。大きい順で。期待値と結果を比べて。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Em ordem. ...E agora me diz de quem é o 8450.",
            en="In order. ...Now tell me whose 8450 that is.",
            ja="並んだ。...では、8450点はだれの点？",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="A ordem está certa. Dica é documentação que fala. Falta saber de quem são os pontos.",
            en="The order is right. A hint is documentation that talks. Now, whose points are they?",
            ja="順番は正しい。ヒントは、しゃべる説明書。あとは、だれの点なのか。",
        ),
    },
)

# Desafio 2.2 B -------------------------------------------------------------------------
SORT_CARDS = ChallengeLines(
    title=line(pt_br="O Bilhetinho do sorted", en="A Note for sorted", ja="sortedへのメモ"),
    prompt=line(
        pt_br=(
            "Agora a lista tem fichas inteiras. O `sorted` não sabe qual campo comparar: quem diz é o `key`.\n"
            "Linha 8: escreva uma `lambda` que recebe `player` e devolve os pontos dele.\n"
            "Clique em TESTAR: a ficha anda inteira, e no empate fica na frente quem chegou primeiro."
        ),
        en=(
            "Now the list has whole cards. `sorted` doesn't know which field to compare: `key` tells it.\n"
            "Line 8: write a `lambda` that takes `player` and gives back their points.\n"
            "Click TEST: the whole card moves, and in a tie whoever arrived first stays ahead."
        ),
        ja=(
            "今度のリストは、カードまるごと。`sorted` はどの項目を比べるか知らない。教えるのが `key`。\n"
            "8行目：`player` を受け取り、その点を返す `lambda` を書く。\n"
            "「テスト」をクリック。カードはまるごと動き、同点なら先に来た人が前のまま。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Número sem dono não ganha prêmio! Vamos pôr a ficha inteira na fila, olhando só os pontos!",
            en="A number without an owner wins no prize! Let's line up whole cards, looking only at the points!",
            ja="持ち主のない数字に賞品は出ない！点だけを見て、カードまるごと並べよう！",
        ),
        concept=line(
            pt_br=(
                "`lambda` é uma função curta e sem nome: `lambda entrada: resposta`. Não leva `def` nem `return`.\n"
                "O `sorted` chama a `lambda` uma vez para cada ficha e compara as respostas. Em empate, mantém a "
                "ordem em que as fichas já estavam."
            ),
            en=(
                "A `lambda` is a short function with no name: `lambda input: answer`. No `def`, no `return`.\n"
                "`sorted` calls the `lambda` once for each card and compares the answers. In a tie, it keeps the "
                "order the cards were already in."
            ),
            ja=(
                "`lambda` は、名前のない短い関数：`lambda input: answer`（入力：答え）。"
                "`def` も `return` もいらない。\n"
                "`sorted` はカード1枚ごとに `lambda` を呼んで、答えを比べる。同点なら、もとの順番のまま。"
            ),
        ),
        example=(
            'menu = [\n    {"name": "pie", "price": 7},\n    {"name": "tea", "price": 2},\n]\n'
            'cheap = sorted(menu, key=lambda food: food["price"])\nprint(cheap[0]["name"])\n# tea'
        ),
        controls=line(
            pt_br="Digitar: escreva o pedaço da linha 8 · Montar com blocos · TESTAR confere 3 filas · Dica.",
            en="Type: write the piece on line 8 · Build with blocks · TEST checks 3 lines of cards · Hint.",
            ja="入力する：8行目の続きを書く ・ ブロックで組む ・ 「テスト」で3つの列を確認 ・ ヒント。",
        ),
        note_id=NOTE_LAMBDA,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br='Eu já rodei com `"points"`! Ele reclamou! Roda você também, a reclamação é boa!',
        en='I already ran it with `"points"`! It complained! Run it too, it\'s a good complaint!',
        ja='もう `"points"` で動かしてみた！怒られた！実行してみて、いい怒られ方だから！',
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="O `key` quer uma função, não uma palavra! Um bilhetinho: 'dessa ficha aqui, olha só isso!'",
            en="`key` wants a function, not a word! A little note: 'from this card here, look only at this!'",
            ja="`key` がほしいのは言葉じゃなくて関数！「このカードの、ここだけ見て！」っていうメモ！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "`lambda`, um espaço, `player`, dois-pontos. Depois, o campo `points` da ficha, com colchete e aspas."
            ),
            en="`lambda`, a space, `player`, a colon. Then the card's `points` field, with brackets and quotes.",
            ja="`lambda`、スペース、`player`、コロン。そのあと、カードの `points` を角かっこと引用符で。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola do cardápio!\n`lambda food: food["price"]`\nTroca `food` por `player` nos dois lugares, e '
                "`price` por `points`!"
            ),
            en=(
                'Menu cheat sheet!\n`lambda food: food["price"]`\nSwap `food` for `player` in both places, and '
                "`price` for `points`!"
            ),
            ja=(
                'メニューのカンペ！\n`lambda food: food["price"]`\n`food` を2か所とも `player` に、`price` を '
                "`points` に変えて！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_KEY,
            pt_br='`"points"` é só uma palavra! O `sorted` tentou chamar ela como função e deu `TypeError`!',
            en='`"points"` is just a word! `sorted` tried to call it like a function and got a `TypeError`!',
            ja='`"points"` はただの言葉！`sorted` が関数みたいに呼ぼうとして `TypeError`！',
        ),
        step(
            LINE_KEY,
            pt_br="Começa com `lambda player:`! É 'me dá uma ficha, que eu chamo ela de `player`'!",
            en="Start with `lambda player:`! It means 'hand me a card, I'll call it `player`'!",
            ja="まず `lambda player:`！「カードを1枚ちょうだい、`player` って呼ぶから」って意味！",
        ),
        step(
            LINE_KEY,
            pt_br='Depois dos dois-pontos vai a resposta: `player["points"]`! Pronto, ele só olha os pontos!',
            en='After the colon goes the answer: `player["points"]`! Done, it only looks at the points!',
            ja='コロンのあとが答え：`player["points"]`！これで、点だけを見てくれる！',
        ),
    ),
    feedback={
        ERR_NO_KEY: line(
            pt_br="O `key=` ficou sem nada! Ele quer saber qual campo olhar! Escreve o bilhetinho!",
            en="`key=` has nothing after it! It wants to know which field to look at! Write the note!",
            ja="`key=` のあとが空っぽ！どの項目を見るか知りたいの！メモを書いて！",
        ),
        ERR_TEXT_KEY: line(
            pt_br='`"points"` entre aspas é só uma palavra! O `key` quer uma função! Começa com `lambda player:`!',
            en='`"points"` in quotes is just a word! `key` wants a function! Start with `lambda player:`!',
            ja='引用符の `"points"` はただの言葉！`key` は関数がほしい！`lambda player:` で始めて！',
        ),
        ERR_NO_LAMBDA: line(
            pt_br="Quem é `player`? Ninguém apresentou! Põe `lambda player:` na frente, aí ele conhece a ficha!",
            en="Who is `player`? Nobody introduced them! Put `lambda player:` in front and it meets the card!",
            ja="`player` ってだれ？紹介されてない！前に `lambda player:` を置けば、カードのことだとわかる！",
        ),
        ERR_WHOLE_CARD: line(
            pt_br="O `sorted` comparou o que não dá pra comparar! A `lambda` tem de devolver só os pontos da ficha!",
            en="`sorted` tried to compare things it can't! The `lambda` must give back only the card's points!",
            ja="`sorted` が比べられないものを比べちゃった！`lambda` が返すのは、カードの点だけ！",
        ),
        ERR_CARDS_PYTHON: line(
            pt_br="Tropeçou na escrita! Confere: `lambda`, o nome da ficha, dois-pontos e o campo entre aspas!",
            en="A writing stumble! Check it: `lambda`, the card's name, a colon and the field in quotes!",
            ja="書き方でつまずいた！`lambda`、カードの名前、コロン、引用符つきの項目！順番に見て！",
        ),
        ERR_NOT_ORDERED: line(
            pt_br="Ninguém saiu do lugar! A resposta da `lambda` é igual pra todo mundo! Devolve os pontos da ficha!",
            en="Nobody moved! The `lambda` answers the same for everyone! Give back the card's own points!",
            ja="だれも動いてない！`lambda` の答えが全員同じ！カードごとの点を返して！",
        ),
        ERR_UPSIDE_DOWN: line(
            pt_br="De ponta-cabeça! O `reverse=True` da linha 9 já vira a fila sozinho! Só devolve os pontos!",
            en="Upside down! The `reverse=True` on line 9 already flips the line! Just give back the points!",
            ja="さかさま！`reverse=True` はもう9行目にあって、勝手に逆にしてくれる！点をそのまま返して！",
        ),
        ERR_TIE_BROKEN: line(
            pt_br="No empate, alguém furou a fila! Só os pontos contam, o resto é a ordem de chegada!",
            en="Somebody cut in line in the tie! Only points count, the rest is the order of arrival!",
            ja="同点のところで割り込みが！数えるのは点だけ、あとは来た順番！",
        ),
        ERR_OTHER_FIELD: line(
            pt_br="A fila andou, mas olhando outro campo! A regra fala de pontos! É o campo `points`!",
            en="The line moved, but looking at another field! The rule is about points! Use the `points` field!",
            ja="並んだけど、見てる項目がちがう！ルールは点のこと！`points` の項目だよ！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Cada ponto com o seu dono! E o empate respeitou a fila! Agora pode tirar o post-it!",
            en="Every point has its owner! And the tie respected the line! Now you can take off the sticky note!",
            ja="点がぜんぶ持ち主のところに！同点も来た順のまま！もう、ふせんをはがしていいよ！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="A fila tá certa! Com cola ou sem, quem chegou primeiro ficou na frente!",
            en="The line is right! Cheat sheet or not, whoever came first stayed ahead!",
            ja="列は正しい！カンペがあってもなくても、先に来た人が前！",
        ),
    },
)
