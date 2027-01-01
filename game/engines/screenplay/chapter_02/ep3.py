"""Roteiro do episódio 2.3: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.collect_ids.rules import (
    ERR_NO_BRACKETS,
    ERR_NO_FOR,
    ERR_NO_LIST,
    ERR_OTHER_LIST,
    ERR_WHOLE_CARDS,
    LINE_IDS,
)
from engines.challenges.collect_ids.rules import ERR_PYTHON as ERR_COLLECT_PYTHON
from engines.challenges.unique_ids.rules import ERR_NO_SET, ERR_OTHER_IDS, ERR_REPEATED, LINE_UNIQUE
from engines.challenges.unique_ids.rules import ERR_PYTHON as ERR_UNIQUE_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_COMPREHENSION, NOTE_SET
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.3 A -------------------------------------------------------------------------
COLLECT_IDS = ChallengeLines(
    title=line(pt_br="Só os ids, por favor", en="Just the ids, Please", ja="idだけ、お願いします"),
    prompt=line(
        pt_br=(
            "A Íris só quer os ids. Do jeito que está, `ids` leva as fichas inteiras, com pontos e tudo.\n"
            'Linha 5: monte uma lista com o `player["id"]` de cada `player` em `players`, numa linha só.\n'
            "Clique em TESTAR: sai um id por ficha, na mesma ordem."
        ),
        en=(
            "Íris only wants the ids. Right now, `ids` carries the whole cards, points and all.\n"
            'Line 5: build a list with the `player["id"]` of each `player` in `players`, in a single line.\n'
            "Click TEST: one id comes out for each card, in the same order."
        ),
        ja=(
            "イリスがほしいのは `id` だけ。今の `ids` には、点も入ったカードがまるごと入っている。\n"
            '5行目：`players` の `player` ごとに `player["id"]` を取り出すリストを、1行で書く。\n'
            "「テスト」をクリック。カード1枚につき `id` が1つ、同じ順番で出ればいい。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Mandar a ficha inteira pra Íris é chegar de mudança! Ela pediu só a etiqueta!",
            en="Sending Íris the whole card is like showing up with a moving truck! She asked for the tag!",
            ja="カードまるごと送るのは、引っ越しトラックで行くようなもの！頼まれたのは名札だけ！",
        ),
        concept=line(
            pt_br=(
                "É o `for` que você já conhece, dentro de colchetes: `[o que eu quero for item in lista]`.\n"
                "O Python passa por cada item, guarda a resposta e devolve uma lista nova. A original não muda. "
                "O nome disso é comprehension."
            ),
            en=(
                "It's the `for` you already know, inside brackets: `[what I want for item in values]`.\n"
                "Python goes through each item, keeps the answer and gives back a new list. The original doesn't "
                "change. This is called a comprehension."
            ),
            ja=(
                "知っている `for` を、角かっこの中に書く：`[item for item in values]`。最初に「ほしいもの」。\n"
                "Pythonが1つずつ見て、答えを新しいリストにする。もとのリストは変わらない。これを「内包表記」と呼ぶ。"
            ),
        ),
        example=(
            'menu = [\n    {"name": "pie", "price": 7},\n    {"name": "tea", "price": 2},\n]\n'
            "names = [food[\"name\"] for food in menu]\nprint(names)\n# ['pie', 'tea']"
        ),
        controls=line(
            pt_br="Digitar: escreva o pedaço da linha 5 · Montar com blocos · TESTAR confere 3 dias · Dica.",
            en="Type: write the piece on line 5 · Build with blocks · TEST checks 3 days · Hint.",
            ja="入力する：5行目の続きを書く ・ ブロックで組む ・ 「テスト」で3日分を確認 ・ ヒント。",
        ),
        note_id=NOTE_COMPREHENSION,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Roda e olha o tamanho disso! Ela vai devolver com régua!",
        en="Run it and look at the size of that! She'll send it back with a ruler!",
        ja="実行して、この大きさを見て！定規つきで返されちゃう！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Você já fez isso com `for` e `append`! Agora cabe tudo entre dois colchetes!",
            en="You already did this with `for` and `append`! Now it all fits between two brackets!",
            ja="`for` と `append` で、もうやったことある！今度は角かっこの中に全部入るよ！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br='Abre colchete. O que você quer: `player["id"]`. De onde vem: `for player in players`. Fecha.',
            en='Open bracket. What you want: `player["id"]`. Where from: `for player in players`. Close.',
            ja='角かっこを開く。ほしいもの：`player["id"]`。どこから：`for player in players`。閉じる。',
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola com buraco!\n`[player["___"] for player in ___]`\n'
                "Primeiro buraco: o que a Íris pediu! Segundo: a lista onde moram as fichas!"
            ),
            en=(
                'Cheat sheet with gaps!\n`[player["___"] for player in ___]`\n'
                "First gap: what Íris asked for! Second: the list where the cards live!"
            ),
            ja=(
                '穴あきカンペ！\n`[player["___"] for player in ___]`\n'
                "最初の穴は、イリスがほしいもの！次の穴は、カードのリスト！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_IDS,
            pt_br='`players` é o saco inteiro! A gente quer uma coisinha só de cada ficha: `player["id"]`!',
            en='`players` is the whole sack! We want one little thing from each card: `player["id"]`!',
            ja='`players` は袋まるごと！ほしいのは、カード1枚につき1つだけ：`player["id"]`！',
        ),
        step(
            LINE_IDS,
            pt_br="Depois dele, diz de onde vem: `for player in players`! Sem dois-pontos no fim!",
            en="After it, say where it comes from: `for player in players`! No colon at the end!",
            ja="そのあとに、どこから来るか：`for player in players`！最後にコロンはいらない！",
        ),
        step(
            LINE_IDS,
            pt_br='Põe colchetes em volta: `[player["id"] for player in players]`! A lista já sai pronta!',
            en='Put brackets around it: `[player["id"] for player in players]`! The list comes out ready!',
            ja='角かっこで囲む：`[player["id"] for player in players]`！これでリストの完成！',
        ),
    ),
    feedback={
        ERR_NO_LIST: line(
            pt_br="A linha 5 tá vazia! A Íris ia responder com uma linha vazia também, só que com número!",
            en="Line 5 is empty! Íris would answer with an empty line too, only hers would be numbered!",
            ja="5行目が空っぽ！イリスも空っぽの返事をくれるよ、番号つきで！",
        ),
        ERR_WHOLE_CARDS: line(
            pt_br='Foi a ficha inteira! Com pontos, mala e cuia! Pega só o `player["id"]` de cada uma!',
            en='The whole card went! Points, luggage and all! Take only the `player["id"]` of each one!',
            ja='カードまるごと行っちゃった！荷物も全部！1枚ずつ `player["id"]` だけ取って！',
        ),
        ERR_NO_FOR: line(
            pt_br="O Python não sabe de qual ficha! Conta pra ele: `for player in players`, dentro dos colchetes!",
            en="Python doesn't know which card! Tell it: `for player in players`, inside the brackets!",
            ja="どのカードのことか、Pythonにはわからない！角かっこの中で `for player in players` と教えて！",
        ),
        ERR_NO_BRACKETS: line(
            pt_br="O `for` tá certo, mas solto! Põe `[` antes de tudo e `]` no fim! É o que vira lista!",
            en="The `for` is right, but it's loose! Put `[` before it all and `]` at the end! That makes the list!",
            ja="`for` は合ってる、でも外に出てる！最初に `[`、最後に `]`！それでリストになる！",
        ),
        ERR_COLLECT_PYTHON: line(
            pt_br="Quase! Confere a ordem: o que eu quero, `for`, um nome, `in`, a lista! E `id` entre aspas!",
            en="Almost! Check the order: what I want, `for`, a name, `in`, the list! And `id` in quotes!",
            ja="おしい！順番を見て：ほしいもの、`for`、名前、`in`、リスト！`id` には引用符！",
        ),
        ERR_OTHER_LIST: line(
            pt_br="Saiu uma lista! Só que não é a dos ids, um por ficha! Compara Esperado e Saiu!",
            en="A list came out! Just not the one with the ids, one per card! Compare Expected and Got!",
            ja="リストは出た！でも、カードごとの `id` じゃない！期待値と結果を比べて！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Uma linha! Só etiqueta! Isso cabe debaixo da porta dela!",
            en="One line! Just tags! That fits under her door!",
            ja="1行！名札だけ！これならドアの下からでも入る！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Só os ids, na ordem! Cola também é pedido por escrito!",
            en="Just the ids, in order! A cheat sheet is a written request too!",
            ja="`id` だけ、順番どおり！カンペだって、書面でのお願いだよ！",
        ),
    },
)

# Desafio 2.3 B -------------------------------------------------------------------------
UNIQUE_IDS = ChallengeLines(
    title=line(pt_br="Uma Vez Cada", en="Once Each", ja="一人一回"),
    prompt=line(
        pt_br=(
            "Quem jogou duas vezes aparece duas vezes em `ids`. A Íris só entrega cada pessoa uma vez.\n"
            "Linha 2: passe `ids` por um `set`, que não deixa entrar repetido.\n"
            "Clique em TESTAR: cada id aparece uma vez. A linha 3 só põe em ordem para mostrar."
        ),
        en=(
            "Whoever played twice appears twice in `ids`. Íris hands over each person only once.\n"
            "Line 2: pass `ids` through a `set`, which lets no repeats in.\n"
            "Click TEST: each id appears once. Line 3 only sorts them to show."
        ),
        ja=(
            "2回遊んだ人は、`ids` にも2回出てくる。イリスが渡すのは、一人につき一回だけ。\n"
            "2行目：`ids` を `set` に通す。同じものは中に入れない。\n"
            "「テスト」をクリック。どの `id` も1回ずつ出ればいい。3行目は、見せるために並べるだけ。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="O `P12` está duas vezes no pedido. Ele jogou duas vezes. Ele não é duas pessoas.",
            en="`P12` is in the request twice. They played twice. They are not two people.",
            ja="`P12` が2回入っている。2回遊んだだけ。2人いるわけではない。",
        ),
        concept=line(
            pt_br=(
                "`set(lista)` devolve um conjunto: cada valor entra uma vez só.\n"
                "Ele não guarda a ordem nem quantas vezes o valor apareceu. Se precisar de ordem, use `sorted`."
            ),
            en=(
                "`set(values)` gives back a set: each value gets in only once.\n"
                "It doesn't keep the order, or how many times a value appeared. If you need order, use `sorted`."
            ),
            ja=(
                "`set(values)` は「集合」を返す。同じ値は1回しか入らない。\n"
                "順番も、何回あったかも覚えていない。順番がいるときは `sorted` を使う。"
            ),
        ),
        example='snacks = ["tea", "pie", "tea"]\nprint(len(snacks))\nprint(len(set(snacks)))\n# 3\n# 2',
        controls=line(
            pt_br="Digitar: escreva o pedaço da linha 2 · Montar com blocos · TESTAR confere 3 listas · Dica.",
            en="Type: write the piece on line 2 · Build with blocks · TEST checks 3 lists · Hint.",
            ja="入力する：2行目の続きを書く ・ ブロックで組む ・ 「テスト」で3つのリストを確認 ・ ヒント。",
        ),
        note_id=NOTE_SET,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. Conta quantas vezes o `P12` aparece.",
        en="Run it. Count how many times `P12` appears.",
        ja="実行して。`P12` が何回出るか、数えて。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="É a caixa com um furo pra cada formato! O segundo igual bate na tampa e volta!",
            en="It's the box with one hole for each shape! The second one bumps the lid and bounces back!",
            ja="形ごとに穴が1つの箱！同じ形の2個目は、ふたに当たってはね返る！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="O nome é `set`. Depois, parênteses, e a lista dentro deles.",
            en="The name is `set`. Then parentheses, with the list inside them.",
            ja="名前は `set`。そのあと丸かっこ。その中にリスト。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=("Cola com buraco!\n`___(ids)`\nTrês letras! É o porteiro que não deixa ninguém entrar duas vezes!"),
            en=("Cheat sheet with gaps!\n`___(ids)`\nThree letters! It's the doorman who lets nobody in twice!"),
            ja=("穴あきカンペ！\n`___(ids)`\n3文字！同じ人を2回入れない、門番の名前！"),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_UNIQUE,
            pt_br="`ids` tem o `P12` duas vezes, e `unique` ficou igualzinho! Ninguém conferiu na porta!",
            en="`ids` has `P12` twice, and `unique` came out just the same! Nobody checked at the door!",
            ja="`ids` には `P12` が2回！`unique` もそっくりそのまま！入口でだれも確認してない！",
        ),
        step(
            LINE_UNIQUE,
            pt_br="Chama o segurança: `set`! Ele pergunta 'você já entrou?' pra cada um!",
            en="Call the bouncer: `set`! It asks each one 'are you already in?'!",
            ja="警備員を呼ぼう：`set`！一人ずつ「もう入った？」って聞いてくれる！",
        ),
        step(
            LINE_UNIQUE,
            pt_br="A lista vai dentro dos parênteses: `set(ids)`! Pronto, uma vez cada!",
            en="The list goes inside the parentheses: `set(ids)`! Done, once each!",
            ja="リストは丸かっこの中：`set(ids)`！これで一人一回！",
        ),
    ),
    feedback={
        ERR_NO_SET: line(
            pt_br="A linha 2 não diz o que `unique` recebe. Chame o `set` e entregue a lista `ids`.",
            en="Line 2 doesn't say what `unique` gets. Call `set` and hand it the list `ids`.",
            ja="2行目の `unique` に入れるものがない。`set` を呼んで、`ids` を渡す。",
        ),
        ERR_UNIQUE_PYTHON: line(
            pt_br="O Python parou. A linha 3 precisa receber vários ids. Confira o `set` e os dois parênteses.",
            en="Python stopped. Line 3 needs to receive several ids. Check `set` and both parentheses.",
            ja="Pythonが止まった。3行目には、いくつかの `id` が必要。`set` と丸かっこを確認。",
        ),
        ERR_REPEATED: line(
            pt_br="O `P12` entrou duas vezes. Pôr em ordem não tira ninguém. Falta quem confira na porta.",
            en="`P12` got in twice. Sorting removes nobody. Someone has to check at the door.",
            ja="`P12` が2回入っている。並べても減らない。入口で確認する役が必要。",
        ),
        ERR_OTHER_IDS: line(
            pt_br="Não são os ids da lista, uma vez cada. Entregue a lista inteira ao `set`.",
            en="Those aren't the ids from the list, once each. Hand the whole list to `set`.",
            ja="リストの `id` が一回ずつ、になっていない。リスト全体を `set` に渡す。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Uma vez cada. ...Ela vai gostar disso. Não conta que eu falei.",
            en="Once each. ...She'll like this. Don't tell her I said so.",
            ja="一人一回。...気に入ると思う。私が言ったことは、内緒で。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Uma vez cada. Ninguém sumiu, ninguém sobrou. Pode mandar.",
            en="Once each. Nobody missing, nobody extra. You can send it.",
            ja="一人一回。足りない人も、余る人もいない。送っていい。",
        ),
    },
)
