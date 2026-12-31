"""Roteiro do episódio 1.3: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.goal_check.rules import (
    ERR_DEPENDS,
    ERR_EXACT_MISSED,
    ERR_FIXED_ANSWER,
    ERR_FIXED_GOAL,
    ERR_NOT_EQUAL,
    ERR_NOT_YES_OR_NO,
    ERR_ONLY_EXACT,
    ERR_QUOTED_QUESTION,
    ERR_REVERSED,
    ERR_SINGLE_EQUAL,
    ERR_SPLIT_SYMBOL,
    ERR_SWAPPED_SYMBOL,
    LINE_GOAL,
)
from engines.challenges.goal_check.rules import ERR_PYTHON as ERR_GOAL_PYTHON
from engines.challenges.total_gems.rules import (
    ERR_CONVERTED_LATE,
    ERR_FIXED_TOTAL,
    ERR_GLUED,
    ERR_HALF_CONVERTED,
    ERR_NOT_A_NUMBER,
    ERR_SQUARE_BRACKETS,
    ERR_TOTAL_DIFFERS,
    LINE_TOTAL,
)
from engines.challenges.total_gems.rules import ERR_PYTHON as ERR_TOTAL_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import (
    NOTE_COMPARISON,
    NOTE_TYPES_INT,
)
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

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
        ERR_SQUARE_BRACKETS: line(
            pt_br="Quase! O `int` come de parênteses, não de colchetes! Troca `[ ]` por `( )` dos dois lados!",
            en="So close! `int` eats from parentheses, not square brackets! Swap `[ ]` for `( )` on both sides!",
            ja="おしい！`int` が食べるのは丸かっこから。角かっこじゃないよ！両方とも `[ ]` を `( )` に替えて！",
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
            pt_br="No terceiro dia a meta foi superada, e você respondeu não. `==` só aceita o número cravado.",
            en="The third day beat the goal, and you said no. `==` only accepts the exact number.",
            ja="3つ目の日は目標を超えたのに、答えは「いいえ」。`==` が認めるのは、ぴったりの数だけ。",
        ),
        ERR_REVERSED: line(
            pt_br="Você respondeu sim para o dia ruim e não para o dia bom. O Bento ia adorar. O símbolo está virado.",
            en="You said yes to the bad day and no to the good one. Bento would love it. The symbol is backwards.",
            ja="悪い日に「はい」、いい日に「いいえ」。ベントは喜ぶでしょうね。記号が逆向きよ。",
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
        ERR_SPLIT_SYMBOL: line(
            pt_br="Tem um espaço no meio do símbolo. `>=` são duas teclas e uma pergunta só. Junte.",
            en="There is a space inside the symbol. `>=` is two keys and a single question. Close the gap.",
            ja="記号の間にスペースがある。`>=` は2文字で1つの質問。くっつけて。",
        ),
        ERR_QUOTED_QUESTION: line(
            pt_br="Entre aspas, a pergunta vira texto: o Python repete e não responde. Tire as aspas.",
            en="Inside quotes, the question is just text: Python repeats it and answers nothing. Drop the quotes.",
            ja="引用符の中では、質問もただの文字列。Python はくり返すだけで、答えない。引用符を外して。",
        ),
        ERR_FIXED_GOAL: line(
            pt_br="Você comparou com um número fixo, e a meta muda de um dia para o outro. Compare com `goal`.",
            en="You compared with a fixed number, and the goal changes from one day to the next. Compare with `goal`.",
            ja="決まった数と比べているわ。目標は日によって変わるの。`goal` と比べて。",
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
