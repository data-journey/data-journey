"""Roteiro do episódio 1.4: as falas dos 2 desafios, na ordem em que aparecem na tela."""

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
    ERR_SWAPPED_SYMBOL,
    ERR_TWO_ANSWERS,
    ERR_WRONG_RANGE,
    LINE_CONDITION,
    LINE_STATUS,
)
from engines.challenges.player_status.rules import ERR_PYTHON as ERR_STATUS_PYTHON
from engines.challenges.player_status.rules import ERR_REVERSED as ERR_STATUS_REVERSED
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import (
    NOTE_ALGO_IF_ELSE,
    NOTE_AND_OR_NOT,
)
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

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
                "Montar com blocos: escolha cada linha numa lista · TESTAR confere 5 contas · Dica, se travar."
            ),
            en=(
                "Type: write the whole line; the indent of line 5 is already there · "
                "Build with blocks: pick each line from a list · TEST checks 5 accounts · Hint, if you get stuck."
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
        pt_br="Cinco contas. A primeira é a sua. Descubra o que você é.",
        en="Five accounts. The first one is yours. Find out what you are.",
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
        ERR_SWAPPED_SYMBOL: line(
            pt_br="O símbolo está de trás para frente. Escreva na ordem em que se fala: menor, depois igual.",
            en="The symbol is back to front. Write it in the order you say it: less, then equal.",
            ja="記号の順番が逆。言う順番どおりに書いて。「小さい」、次に「等しい」。",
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
            pt_br="Cinco contas, cinco respostas certas. Você está descansando. Oficialmente. Aproveite.",
            en="Five accounts, five right answers. You are resting. Officially. Enjoy it.",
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
