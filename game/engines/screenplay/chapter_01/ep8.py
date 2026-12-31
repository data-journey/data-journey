"""Roteiro do episódio 1.8: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.first_function.rules import (
    ERR_COUNT_DIFFERS,
    ERR_NO_COLON,
    ERR_NO_DEF,
    ERR_NO_DEF_WORD,
    ERR_NO_PARAMETER,
    ERR_NO_RETURN,
    ERR_ONLY_PRINTS,
    ERR_OTHER_NAME,
    ERR_OTHER_PARAMETER,
    ERR_RETURN_OUTSIDE,
    ERR_RETURN_TOO_EARLY,
    LINE_DEF,
    LINE_RETURN,
)
from engines.challenges.first_function.rules import ERR_PYTHON as ERR_FUNCTION_PYTHON
from engines.challenges.function_result.rules import (
    ERR_ACTIVE_DIFFERS,
    ERR_FIXED_NUMBER,
    ERR_NO_ACTIVE,
    ERR_NO_ARGUMENT,
    ERR_NOT_CALLED,
    ERR_PLAYERS_OUTSIDE,
    ERR_RESULT_DROPPED,
    ERR_STILL_TOTAL,
    LINE_RESULT,
)
from engines.challenges.function_result.rules import ERR_PYTHON as ERR_RESULT_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_FUNCTION, NOTE_SCOPE
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 1.8 A — Uma Vez Só (função e return). Mentora: Lia, na bancada da copa, com o pote de macarrão.
FIRST_FUNCTION = ChallengeLines(
    title=line(pt_br="Uma Vez Só", en="Just Once", ja="一度だけ"),
    prompt=line(
        pt_br=(
            "Nove blocos iguais vão virar uma função. As linhas 7 a 10 já contam quem jogou.\n"
            "Na linha 6, comece a função: ela recebe `players` e tem o nome que a linha 12 chama. Na linha 11, "
            "devolva o `total`, com um recuo.\n"
            "Clique em TESTAR: a mesma função responde por 3 servidores."
        ),
        en=(
            "Nine identical blocks are about to become one function. Lines 7 to 10 already count who played.\n"
            "On line 6, start the function: it takes `players` and has the name line 12 calls. On line 11, give "
            "back `total`, indented once.\n"
            "Click TEST: the same function answers for 3 servers."
        ),
        ja=(
            "同じブロック9個が、1つの関数になる。7行目から10行目は、遊んだ人をもう数えている。\n"
            "6行目で関数を始めよう。`players` を受け取り、名前は12行目が呼ぶ名前。11行目で `total` を返す。"
            "字下げは1つ。\n"
            "「テスト」をクリック。同じ関数が3つのサーバーに答えれば成功。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Nove cópias, e uma ficou doente! Ensina uma vez só, com nome, e depois é só chamar!",
            en="Nine copies, and one got sick! Teach it just once, with a name, and then just call it!",
            ja="コピーが9個、そのうち1個が病気！名前をつけて一度だけ教えて、あとは呼ぶだけ！",
        ),
        concept=line(
            pt_br=(
                "`def` cria uma função: o nome, o que ela recebe entre parênteses e dois-pontos. O que é dela vai "
                "recuado.\n"
                "`return` entrega o resultado a quem chamou e encerra a função. `print` só mostra na tela."
            ),
            en=(
                "`def` creates a function: its name, what it takes in parentheses and a colon. What belongs to it "
                "is indented.\n"
                "`return` hands the result to whoever called and ends the function. `print` only shows it on screen."
            ),
            ja=(
                "`def` で関数を作る。名前、かっこの中に受け取るもの、そしてコロン。関数の中身は字下げする。\n"
                "`return` は結果を呼んだ人に渡して、関数を終える。`print` は画面に見せるだけ。"
            ),
        ),
        example=(
            "def add_prices(snacks):\n    price = 0\n    for snack in snacks:\n"
            '        price = price + snack["price"]\n    return price\n\n'
            'print(add_prices([{"price": 3}, {"price": 5}]))\n# 8'
        ),
        controls=line(
            pt_br=(
                "Digitar: escreva as linhas 6 e 11 · Tab ou →: recua a linha · Montar com blocos · TESTAR confere "
                "3 servidores · Dica."
            ),
            en=(
                "Type: write lines 6 and 11 · Tab or →: indent the line · Build with blocks · TEST checks 3 servers "
                "· Hint."
            ),
            ja=(
                "入力する：6行目と11行目を書く ・ Tab か →：字下げ ・ ブロックで組む ・ 「テスト」で3つの"
                "サーバーを確認 ・ ヒント。"
            ),
        ),
        note_id=NOTE_FUNCTION,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="O recheio tá pronto, falta a casca! A linha 12 chama pelo nome, e ninguém atende! TESTAR!",
        en="The filling is ready, the crust is missing! Line 12 calls the name and nobody answers! TEST!",
        ja="中身はできてる、足りないのは皮！12行目が名前を呼んでも、だれも出ない！「テスト」！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Função é ensinar uma vez! Em cima, o nome e o que ela recebe! Embaixo, o que ela devolve!",
            en="A function is teaching it once! On top, its name and what it takes! At the bottom, what it gives back!",
            ja="関数は一度だけ教えること！上には名前と受け取るもの！下には返すもの！",
        ),
        2: say(
            MENTOR_LIA,
            pt_br=(
                "Linha 6: `def`, o nome da linha 12, `players` nos parênteses e dois-pontos! Linha 11: `return` e "
                "quem guardou a conta, com um recuo só!"
            ),
            en=(
                "Line 6: `def`, the name from line 12, `players` in the parentheses and a colon! Line 11: `return` "
                "and whoever kept the count, indented just once!"
            ),
            ja=(
                "6行目：`def`、12行目の名前、かっこの中に `players`、コロン！11行目：`return` と、数を持ってる"
                "変数。字下げは1つだけ！"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! Uma função de lanche:\n`def add_prices(snacks):`\n`    return price`\nAgora com o nome da "
                "linha 12, `players` e `total`!"
            ),
            en=(
                "Cheat sheet! A snack function:\n`def add_prices(snacks):`\n`    return price`\nNow with the name "
                "from line 12, `players` and `total`!"
            ),
            ja=(
                "カンペ！おやつの関数：\n`def add_prices(snacks):`\n`    return price`\nこれを12行目の名前と "
                "`players` と `total` で！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="As linhas 1 a 5 são o servidor! As partidas vêm como texto, por isso tem `int()` na linha 9!",
            en="Lines 1 to 5 are the server! The matches come as text, that's why line 9 has `int()`!",
            ja="1行目から5行目がサーバー！試合数は文字列で来るから、9行目に `int()` があるの！",
        ),
        step(
            LINE_DEF,
            pt_br="Aqui a função nasce: `def`, o nome, os parênteses com `players` e os dois-pontos!",
            en="Here the function is born: `def`, the name, the parentheses with `players` and the colon!",
            ja="ここで関数が生まれる：`def`、名前、`players` の入ったかっこ、そしてコロン！",
        ),
        step(
            LINE_RETURN,
            pt_br="Aqui ela devolve a conta! Um recuo: dentro da função, fora do `for`. Com dois, sai na 1ª ficha!",
            en="Here it gives the count back! One indent: inside the function, outside the `for`. Two quits at card 1!",
            ja="ここで数を返す！字下げ1つで、関数の中、`for` の外。2つだと1枚目で終わっちゃう！",
        ),
        step(
            pt_br="TESTAR! Três servidores, uma função só. O 7 é aquele em que ninguém joga!",
            en="TEST! Three servers, one single function. Number 7 is the one where nobody plays!",
            ja="テスト！サーバーは3つ、関数は1つ。7番は、だれも遊ばないあのサーバー！",
        ),
    ),
    feedback={
        ERR_NO_DEF: line(
            pt_br="A linha 6 tá vazia! A conta tá recuada dentro de ninguém! Ela precisa de um `def` em cima!",
            en="Line 6 is empty! The count is indented inside nothing! It needs a `def` above it!",
            ja="6行目が空っぽ！計算が、何の中でもないのに字下げされてる！上に `def` がいるよ！",
        ),
        ERR_NO_DEF_WORD: line(
            pt_br="Assim você tá chamando uma função que ainda não nasceu! Pra ensinar, começa com `def`!",
            en="That way you're calling a function that isn't born yet! To teach it, start with `def`!",
            ja="それだと、まだ生まれてない関数を呼んでる！教えるときは `def` で始めて！",
        ),
        ERR_NO_COLON: line(
            pt_br="Faltaram os dois-pontos no fim da linha 6! É o 'presta atenção que eu vou explicar'!",
            en="The colon at the end of line 6 is missing! It's the 'listen up, I'm about to explain'!",
            ja="6行目の最後のコロンがない！「これから説明するよ」の合図だよ！",
        ),
        ERR_NO_PARAMETER: line(
            pt_br="Parênteses vazios! A linha 12 entrega um servidor e a função não tem mão pra pegar! Põe `players`!",
            en=(
                "Empty parentheses! Line 12 hands over a server and the function has no hands to take it! Add "
                "`players`!"
            ),
            ja="かっこが空っぽ！12行目がサーバーを渡してるのに、関数に受け取る手がない！`players` を入れて！",
        ),
        ERR_OTHER_NAME: line(
            pt_br="A linha 12 chama por um nome, e a sua função atende por outro! Copia letra por letra!",
            en="Line 12 calls one name and your function answers to another! Copy it letter by letter!",
            ja="12行目が呼ぶ名前と、関数の名前がちがう！1文字ずつ同じに書いて！",
        ),
        ERR_OTHER_PARAMETER: line(
            pt_br="A linha 8 procura `players`, e nos parênteses entrou outro nome! Os dois têm que ser iguais!",
            en="Line 8 looks for `players`, but another name went in the parentheses! They have to match!",
            ja="8行目は `players` を探してるのに、かっこの中は別の名前！同じにしなきゃ！",
        ),
        ERR_ONLY_PRINTS: line(
            pt_br="Ela gritou o número e devolveu nada: `None`! Igual à máquina: disse obrigado e cadê o biscoito?",
            en=(
                "It shouted the number and gave back nothing: `None`! Like the machine: it said thanks, so where's "
                "my cookie?"
            ),
            ja="数字を叫んだだけで、返したのは `None`！あの自販機と同じ。お礼は言ったのに、ビスケットは？",
        ),
        ERR_RETURN_OUTSIDE: line(
            pt_br="O `return` tá do lado de fora! Ele só existe dentro de uma função: um Tab pra direita!",
            en="The `return` is outside! It only exists inside a function: one Tab to the right!",
            ja="`return` が外に出てる！関数の中でしか使えないの。Tabを1回！",
        ),
        ERR_NO_RETURN: line(
            pt_br="Saiu `None`! Ela contou direitinho e foi embora sem entregar! Falta o `return` com a conta!",
            en="It came out `None`! It counted just fine and left without delivering! `return` the count!",
            ja="`None` が出た！ちゃんと数えたのに、渡さないで帰っちゃった！数を `return` して！",
        ),
        ERR_RETURN_TOO_EARLY: line(
            pt_br="Ela leu uma ficha e foi pra casa! Com dois recuos, o `return` é do `for`. Volta um, com Shift+Tab!",
            en=(
                "It read one card and went home! Two indents put `return` inside the `for`. Go back one, with "
                "Shift+Tab!"
            ),
            ja="カードを1枚読んで帰っちゃった！字下げ2つだと `return` は `for` の中。Shift+Tabで1つ戻して！",
        ),
        ERR_COUNT_DIFFERS: line(
            pt_br="Voltou alguma coisa, mas não é a conta! Quem guardou quantos jogaram foi o `total`!",
            en="Something came back, but it's not the count! The one that kept how many played is `total`!",
            ja="何か返ってきたけど、数じゃない！遊んだ人数を持ってるのは `total` だよ！",
        ),
        ERR_FUNCTION_PYTHON: line(
            pt_br="Travou! Lê o terminal, última linha primeiro! Depois confere as linhas 6 e 11!",
            en="It crashed! Read the terminal, last line first! Then check lines 6 and 11!",
            ja="止まっちゃった！ターミナルを最後の行から読んで！それから6行目と11行目を確認！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Três servidores, uma função! Ela nasceu, tem nome e já trabalha! Eu não tô chorando!",
            en="Three servers, one function! It was born, it has a name and it already works! I'm not crying!",
            ja="サーバー3つに関数1つ！生まれて、名前があって、もう働いてる！泣いてないよ！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Funcionou! Com cola, mas o nome é seu! Agora, quando curar uma, curou as nove!",
            en="It works! With a cheat sheet, but the name is yours! Now fix one and you've fixed all nine!",
            ja="動いた！カンペは使ったけど、名前はきみのもの！これからは1つ直せば9つ直る！",
        ),
    },
)

# Desafio 1.8 B — Do Lado de Fora (escopo). Mentora: Yara, enchendo a garrafa.
FUNCTION_RESULT = ChallengeLines(
    title=line(pt_br="Do Lado de Fora", en="On the Outside", ja="外側で"),
    prompt=line(
        pt_br=(
            "A função está pronta nas linhas 1 a 6. A linha 12 procura o `total` do lado de fora, e ele não existe "
            "ali.\n"
            "Na linha 12, chame a função com `server` e guarde em `active` o que ela devolve.\n"
            "Clique em TESTAR: nos 3 servidores, a linha 13 mostra a contagem."
        ),
        en=(
            "The function is ready on lines 1 to 6. Line 12 looks for `total` on the outside, and it doesn't exist "
            "there.\n"
            "On line 12, call the function with `server` and store in `active` what it gives back.\n"
            "Click TEST: on all 3 servers, line 13 prints the count."
        ),
        ja=(
            "関数は1行目から6行目にできている。12行目は外側で `total` を探しているが、そこにはない。\n"
            "12行目で、`server` を渡して関数を呼び、返ってきたものを `active` に入れよう。\n"
            "「テスト」をクリック。3つのサーバーで、13行目が人数を出せば成功。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Eu pedi o `total`. Ele nasceu dentro da função e não sai de lá. O resultado sai.",
            en="I asked for `total`. It was born inside the function and it doesn't leave. The result does.",
            ja="`total` を頼んだけど、関数の中で生まれたものは外に出ない。出るのは結果。",
        ),
        concept=line(
            pt_br=(
                "Uma variável criada dentro da função só existe enquanto ela roda: isso é escopo.\n"
                "Do lado de fora, guarde o que o `return` entrega: `name = function(input)`."
            ),
            en=(
                "A variable created inside a function only exists while it runs: that is scope.\n"
                "On the outside, store what `return` hands over: `name = function(input)`."
            ),
            ja=(
                "関数の中で作った変数は、関数が動いている間しかない。これがスコープ。\n"
                "外側では、`return` が渡すものを受け取る：`name = function(input)`。"
            ),
        ),
        example=(
            "def add_one(number):\n    result = number + 1\n    return result\n\n"
            "next_level = add_one(7)\nprint(next_level)\n# 8"
        ),
        controls=line(
            pt_br=(
                "Digitar: mude a linha 12 · Montar com blocos: escolha a linha numa lista · TESTAR confere 3 "
                "servidores · Dica."
            ),
            en="Type: change line 12 · Build with blocks: pick the line from a list · TEST checks 3 servers · Hint.",
            ja="入力する：12行目を直す ・ ブロックで組む：行をリストから選ぶ ・ 「テスト」で3つを確認 ・ ヒント。",
        ),
        note_id=NOTE_SCOPE,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="A linha 12 pede o `total` do lado de fora. Teste e leia a última linha do erro.",
        en="Line 12 asks for `total` from the outside. Test it and read the last line of the error.",
        ja="12行目は外側から `total` を呼んでる。テストして、エラーの最後の行を読んで。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="O que nasce na função fica na função! Só o que o `return` entrega sai! Põe um pote embaixo!",
            en=(
                "What's born in the function stays in the function! Only what `return` hands over gets out! Put a "
                "jar under it!"
            ),
            ja="関数で生まれたものは関数の中！外に出るのは `return` が渡すものだけ！下に入れ物を置いて！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="À esquerda do `=`, o pote: `active`. À direita, a chamada: o nome da linha 1, com `server` dentro.",
            en="Left of the `=`, the jar: `active`. Right of it, the call: the name on line 1, with `server` inside.",
            ja="`=` の左は入れ物の `active`。右は呼び出し。1行目の名前に `server` を渡す。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br="Cola! O nível seguinte:\n`next_level = add_one(7)`\nAgora com `active`, a sua função e `server`!",
            en=(
                "Cheat sheet! The next level:\n`next_level = add_one(7)`\nNow with `active`, your function and "
                "`server`!"
            ),
            ja="カンペ！次のレベル：\n`next_level = add_one(7)`\nこれを `active` と自分の関数と `server` で！",
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="As linhas 1 a 6 são a sua função. O `total` nasce na 2 e some quando a 6 termina.",
            en="Lines 1 to 6 are your function. `total` is born on line 2 and is gone once line 6 ends.",
            ja="1行目から6行目があなたの関数。`total` は2行目で生まれて、6行目が終わると消える。",
        ),
        step(
            LINE_RESULT,
            pt_br="Esta linha está fora da função. Aqui ninguém conhece `total`.",
            en="This line is outside the function. Nobody here knows `total`.",
            ja="この行は関数の外。ここでは、だれも `total` を知らない。",
        ),
        step(
            LINE_RESULT,
            pt_br="Chame a função, entregue `server` e guarde a resposta em `active`. Uma linha só.",
            en="Call the function, hand it `server` and store the answer in `active`. One single line.",
            ja="関数を呼んで、`server` を渡して、答えを `active` に入れる。1行で済む。",
        ),
        step(
            pt_br="Teste. São três servidores. Em um deles ninguém jogou, e zero também é resposta.",
            en="Test it. There are three servers. In one of them nobody played, and zero is an answer too.",
            ja="テストして。サーバーは3つ。1つはだれも遊んでない。ゼロも答えのうち。",
        ),
    ),
    feedback={
        ERR_STILL_TOTAL: line(
            pt_br="`total` só existe dentro da função. Aqui fora, quem traz o resultado é a chamada.",
            en="`total` only exists inside the function. Out here, the call is what brings the result.",
            ja="`total` は関数の中にしかない。外では、呼び出しが結果を持ってくる。",
        ),
        ERR_PLAYERS_OUTSIDE: line(
            pt_br="`players` é o nome que a função dá, lá dentro, ao que recebe. Aqui fora a lista se chama `server`.",
            en="`players` is what the function calls its input, on the inside. Out here the list is called `server`.",
            ja="`players` は、関数が受け取ったものにつける中での名前。外では、リストの名前は `server`。",
        ),
        ERR_RESULT_DROPPED: line(
            pt_br="Ela contou, devolveu, e ninguém guardou em `active`. Você deixou cair no chão.",
            en="It counted, it gave the number back, and nobody stored it in `active`. You dropped it on the floor.",
            ja="数えて返したのに、だれも `active` に入れてない。床に落としたのと同じ。",
        ),
        ERR_NO_ACTIVE: line(
            pt_br="A linha 13 usa `active`, e ninguém criou essa variável. A linha 12 começa com `active =`.",
            en="Line 13 uses `active`, and nobody created that variable. Line 12 starts with `active =`.",
            ja="13行目は `active` を使うのに、だれも作ってない。12行目は `active =` で始まる。",
        ),
        ERR_NO_ARGUMENT: line(
            pt_br="Parênteses vazios. Ela precisa de um servidor para contar. Entregue `server`.",
            en="Empty parentheses. It needs a server to count. Hand it `server`.",
            ja="かっこが空。数えるにはサーバーがいる。`server` を渡して。",
        ),
        ERR_NOT_CALLED: line(
            pt_br="Você guardou a função, não o resultado. Sem parênteses, ela não trabalha.",
            en="You stored the function, not the result. Without parentheses, it doesn't work.",
            ja="入れたのは関数で、結果じゃない。かっこがないと、関数は働かない。",
        ),
        ERR_FIXED_NUMBER: line(
            pt_br="Certo em um servidor, errado nos outros. Número escrito à mão não conta ninguém.",
            en="Right on one server, wrong on the others. A number written by hand counts nobody.",
            ja="1つのサーバーだけ正解で、ほかは不正解。手で書いた数字は、だれも数えてない。",
        ),
        ERR_ACTIVE_DIFFERS: line(
            pt_br="`active` não é o que a função devolveu. Compare o esperado com o que saiu.",
            en="`active` isn't what the function gave back. Compare the expected value with the output.",
            ja="`active` が、関数の返した値になってない。期待した値と出た値を比べて。",
        ),
        ERR_RESULT_PYTHON: line(
            pt_br="Travou. Última linha do terminal primeiro. Depois, o nome da função e os parênteses.",
            en="It crashed. Last line of the terminal first. Then the function's name and the parentheses.",
            ja="止まった。まずターミナルの最後の行。次に、関数の名前とかっこ。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Saiu da função e caiu no lugar certo. Agora eu consigo usar.",
            en="It left the function and landed in the right place. Now I can use it.",
            ja="関数から出て、正しい場所に入った。これなら私も使える。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="O resultado está do lado de fora. Da próxima vez, sem a cola.",
            en="The result is on the outside. Next time, without the cheat sheet.",
            ja="結果は外側にある。次はカンペなしで。",
        ),
    },
)
