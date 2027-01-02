"""Roteiro do episódio 1.9: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.first_assert.rules import (
    ERR_NO_ASSERT,
    ERR_SINGLE_EQUALS,
    ERR_TEXT_ANSWER,
    ERR_TOO_LOOSE,
    ERR_WRONG_ANSWER,
    LINE_ASSERT,
)
from engines.challenges.first_assert.rules import ERR_PYTHON as ERR_ASSERT_PYTHON
from engines.challenges.weekly_report.rules import (
    ERR_KEPT_CARD,
    ERR_NAME_NOT_CLEAN,
    ERR_NO_CHECK,
    ERR_NO_NAME,
    ERR_NO_REPORT,
    ERR_NOT_KEPT,
    ERR_REPORT_DIFFERS,
    ERR_TEXT_NUMBER,
    ERR_WITHOUT_F,
    ERR_WRONG_INDENT,
    ERR_ZERO_COUNTS,
    LINE_CHECK,
    LINE_CLEAN,
    LINE_KEEP,
    LINE_REPORT,
)
from engines.challenges.weekly_report.rules import ERR_PYTHON as ERR_REPORT_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_TESTING
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 1.9 A — Cinco Testemunhas (escrever um teste). Mentora: Yara, às 16h22, com o zero murchando ao fundo.
FIRST_ASSERT = ChallengeLines(
    title=line(pt_br="Cinco Testemunhas", en="Five Witnesses", ja="5人の証人"),
    prompt=line(
        pt_br=(
            "As linhas 7 a 11 têm cinco fichas conhecidas. Conte à mão quantas pessoas jogaram.\n"
            "Na linha 13, troque o `print` por um teste com `assert`: o `result` tem que ser igual à sua "
            "resposta.\n"
            "Clique em TESTAR: a função certa passa, e as duas quebradas param no seu teste."
        ),
        en=(
            "Lines 7 to 11 hold five cards you know. Count by hand how many people played.\n"
            "On line 13, swap the `print` for a test with `assert`: `result` has to equal your answer.\n"
            "Click TEST: the right function passes, and the two broken ones stop at your test."
        ),
        ja=(
            "7行目から11行目は、知っている5枚のカード。何人が遊んだか、手で数えよう。\n"
            "13行目の `print` を `assert` のテストに変える。`result` が自分の答えと等しいことを確かめよう。\n"
            "「テスト」をクリック。正しい関数は通り、こわれた2つがテストで止まれば成功。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Antes de falar o que ninguém quer ouvir, prove para você. Com uma conta pequena.",
            en="Before you say what nobody wants to hear, prove it to yourself. With a small count.",
            ja="だれも聞きたくないことを言う前に、自分に証明して。小さい計算で。",
        ),
        concept=line(
            pt_br=(
                "Um teste compara o que o código devolveu com uma resposta que você já sabia.\n"
                "`assert` seguido de uma comparação: se for verdade, o código continua em silêncio. Se não for, "
                "para com `AssertionError`."
            ),
            en=(
                "A test compares what the code gave back with an answer you already knew.\n"
                "`assert` followed by a comparison: if it's true, the code carries on in silence. If it isn't, it "
                "stops with `AssertionError`."
            ),
            ja=(
                "テストは、コードが返したものと、先に知っていた答えを比べる。\n"
                "`assert` のあとに比較を書く。正しければ静かに進み、ちがえば `AssertionError` で止まる。"
            ),
        ),
        example='price = 3 + 5\nassert price == 8\nprint("ok")\n# ok',
        controls=line(
            pt_br=(
                "Digitar: mude a linha 13 · Montar com blocos: escolha a linha numa lista · TESTAR usa 3 funções, "
                "2 delas quebradas de propósito · Dica."
            ),
            en=(
                "Type: change line 13 · Build with blocks: pick the line from a list · TEST uses 3 functions, 2 of "
                "them broken on purpose · Hint."
            ),
            ja=(
                "入力する：13行目を直す ・ ブロックで組む：行をリストから選ぶ ・ 「テスト」は関数3つ、"
                "うち2つはわざとこわれている ・ ヒント。"
            ),
        ),
        note_id=NOTE_TESTING,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="A linha 13 só mostra o número. Mostrar não prova nada. Decida a resposta antes e teste.",
        en="Line 13 only shows the number. Showing proves nothing. Decide the answer first, then test.",
        ja="13行目は数字を見せるだけ。見せても証明にならない。先に答えを決めて、テストして。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "O `assert` é o amigo que não deixa você sair com a blusa do avesso! Ele só precisa saber o lado certo!"
            ),
            en=(
                "`assert` is the friend who won't let you go out with your shirt inside out! It just has to know "
                "which side is right!"
            ),
            ja="`assert` は、服が裏返しだと教えてくれる友だち！どっちが表か、教えてあげるだけでいいの！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "Conte as fichas com pelo menos uma partida. Depois: `assert`, `result`, dois iguais e a sua resposta."
            ),
            en="Count the cards with at least one match. Then: `assert`, `result`, two equals signs and your answer.",
            ja="1試合以上のカードを数えて。それから `assert`、`result`、イコール2つ、自分の答え。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! O teste do lanche:\n`assert price == 8`\nAgora com `result` e quantos jogaram! Quem jogou "
                "uma vez conta!"
            ),
            en=(
                "Cheat sheet! The snack test:\n`assert price == 8`\nNow with `result` and how many played! One "
                "match counts!"
            ),
            ja="カンペ！おやつのテスト：\n`assert price == 8`\nこれを `result` と遊んだ人数で！1試合でも数えるよ！",
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="As linhas 7 a 11 são as testemunhas. Conte quem tem pelo menos uma partida e anote.",
            en="Lines 7 to 11 are the witnesses. Count who has at least one match and write it down.",
            ja="7行目から11行目が証人。1試合以上の人を数えて、書いておいて。",
        ),
        step(
            pt_br="A linha 12 roda a função e guarda em `result`. A sua resposta já existe, então ela não influencia.",
            en="Line 12 runs the function and stores it in `result`. Your answer already exists, so it can't sway you.",
            ja="12行目が関数を動かして `result` に入れる。答えはもう決まっているから、引っぱられない。",
        ),
        step(
            LINE_ASSERT,
            pt_br="Aqui vai a pergunta: `result` é igual à minha resposta? Igual exato, com dois sinais.",
            en="The question goes here: is `result` equal to my answer? Exactly equal, with two signs.",
            ja="ここに質問を書く。`result` は自分の答えと等しいか？ぴったり等しい、記号は2つ。",
        ),
        step(
            pt_br="Teste. Duas das três funções estão quebradas de propósito. Um teste bom pega as duas.",
            en="Test it. Two of the three functions are broken on purpose. A good test catches both.",
            ja="テストして。3つの関数のうち2つは、わざとこわしてある。いいテストは両方つかまえる。",
        ),
    ),
    feedback={
        ERR_NO_ASSERT: line(
            pt_br="Sem `assert`, ninguém confere nada. As funções quebradas também dizem que passaram.",
            en="Without `assert`, nobody checks anything. The broken functions say they passed too.",
            ja="`assert` がないと、だれも確かめない。こわれた関数まで「合格」と言ってる。",
        ),
        ERR_SINGLE_EQUALS: line(
            pt_br="Um `=` guarda. Dois perguntam. Um teste é uma pergunta.",
            en="One `=` stores. Two ask. A test is a question.",
            ja="`=` 1つは入れる。2つはたずねる。テストは質問。",
        ),
        ERR_WRONG_ANSWER: line(
            pt_br=(
                "A função está certa e o seu teste a reprovou. Confira o sinal e conte de novo: "
                "só quem tem pelo menos uma partida."
            ),
            en=(
                "The function is right and your test failed it. Check the sign and count again: "
                "only those with at least one match."
            ),
            ja="関数は正しいのに、テストが落とした。記号を見て、数え直して。1試合以上の人だけ。",
        ),
        ERR_TEXT_ANSWER: line(
            pt_br="Com aspas, é texto. `result` é número. Os dois nunca são iguais. Tire as aspas.",
            en="With quotes, it is text. `result` is a number. The two are never equal. Remove the quotes.",
            ja="引用符をつけると文字列。`result` は数。この2つは等しくならない。引用符を外して。",
        ),
        ERR_TOO_LOOSE: line(
            pt_br="A certa passou, e uma quebrada também. O seu teste aceita resposta demais. Exija o número exato.",
            en=(
                "The right one passed, and so did a broken one. Your test accepts too many answers. Demand the "
                "exact number."
            ),
            ja="正しい関数も、こわれた関数も通った。答えの幅が広すぎる。ぴったりの数を求めて。",
        ),
        ERR_ASSERT_PYTHON: line(
            pt_br="Travou antes de testar. Última linha do terminal primeiro. Depois, confira a linha 13.",
            en="It crashed before testing. Last line of the terminal first. Then check line 13.",
            ja="テストの前に止まった。まずターミナルの最後の行。それから13行目を確認して。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="A certa passou, as quebradas pararam. O teste funciona. E a sua função também.",
            en="The right one passed, the broken ones stopped. The test works. And so does your function.",
            ja="正しい関数は通って、こわれた関数は止まった。テストは働いてる。あなたの関数も。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="O teste pega as duas. Teve cola, mas a conta à mão foi sua.",
            en="The test catches both. There was a cheat sheet, but the count by hand was yours.",
            ja="テストは両方つかまえた。カンペはあったけど、手で数えたのはあなた。",
        ),
    },
)

# Desafio 1.9 B — Os Cinco Dias (fechamento, sem conceito novo). Mentora: Lia, com o relógio subindo.
WEEKLY_REPORT = ChallengeLines(
    title=line(pt_br="Os Cinco Dias", en="The Five Days", ja="5日間"),
    prompt=line(
        pt_br=(
            "Quatro linhas, tudo o que você já fez na semana.\n"
            "Linha 8: deixe o nome sem espaços nas pontas e em minúsculas. Linha 9: pergunte se a pessoa jogou "
            "pelo menos 1 partida. Linha 10: se jogou, guarde o nome em `active`. Linha 11: monte o texto com "
            "quantos nomes ficaram.\n"
            "Clique em TESTAR: nos 3 servidores, o relatório sai certo."
        ),
        en=(
            "Four lines, everything you've done this week.\n"
            "Line 8: leave the name in lowercase, with no spaces at the ends. Line 9: ask if the person played at "
            "least 1 match. Line 10: if so, keep the name in `active`. Line 11: build the text with how many "
            "names were kept.\n"
            "Click TEST: the report is right on all 3 servers."
        ),
        ja=(
            "4つの行に、今週やったこと全部。\n"
            "8行目：名前の両はしの空白をとって、小文字にする。9行目：1試合以上遊んだか聞く。"
            "10行目：遊んだ人の名前を `active` に入れる。11行目：残った名前の数を文にする。\n"
            "「テスト」をクリック。3つのサーバーで、レポートが正しく出れば成功。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Você já fez cada pedaço! Agora é uma raid com os cinco dias de uma vez! Eu cubro a retaguarda!",
            en="You've already done every piece! Now it's a raid with all five days at once! I've got your back!",
            ja="どのパーツも、もうやったことある！今度は5日分まとめてレイド！後ろはまかせて！",
        ),
        concept=line(
            pt_br=(
                'Um método pode vir grudado no outro: `" PIE ".strip().lower()` corta as pontas e depois abaixa as '
                "letras. Sai `pie`.\n"
                "O resto você já usou na semana. O recuo diz quem manda: o que é do `for` leva um, o que é do `if` "
                "leva dois."
            ),
            en=(
                'One method can come right after another: `" PIE ".strip().lower()` trims the ends, then lowers the '
                "letters. Out comes `pie`.\n"
                "You've used the rest this week. Indentation says who's in charge: one for what belongs to the "
                "`for`, two for the `if`."
            ),
            ja=(
                'メソッドは続けて書ける。`" PIE ".strip().lower()` は、両はしを切ってから小文字にする。'
                "結果は `pie`。\n"
                "あとは今週やったこと。字下げが持ち主を表す。`for` の中は1つ、`if` の中は2つ。"
            ),
        ),
        example=(
            'cheap = []\nfor snack in [{"name": " PIE ", "price": "5"}]:\n'
            '    label = snack["name"].strip().lower()\n    if int(snack["price"]) < 9:\n'
            '        cheap.append(label)\nprint(f"Cheap: {len(cheap)}")\n# Cheap: 1'
        ),
        controls=line(
            pt_br=(
                "Digitar: escreva as linhas 8 a 11 · Tab ou →: recua a linha · Montar com blocos · TESTAR confere "
                "3 servidores · Dica."
            ),
            en=(
                "Type: write lines 8 to 11 · Tab or →: indent the line · Build with blocks · TEST checks 3 servers "
                "· Hint."
            ),
            ja=(
                "入力する：8行目から11行目を書く ・ Tab か →：字下げ ・ ブロックで組む ・ 「テスト」で3つの"
                "サーバーを確認 ・ ヒント。"
            ),
        ),
        note_id=None,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Uma linha de cada vez, de cima pra baixo! Limpa, pergunta, guarda, escreve! Bora!",
        en="One line at a time, from top to bottom! Clean, ask, keep, write! Let's go!",
        ja="上から順に、1行ずつ！きれいにして、聞いて、入れて、書く！いくよ！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "É a semana em fila! Limpa o nome, vira número, faz a pergunta, guarda quem jogou! "
                "Agora junta!"
            ),
            en=(
                "It's the week in a queue! Clean the name, make it a number, ask the question, keep who played! "
                "Now join them!"
            ),
            ja="1週間が順番に並んでるの！名前をきれいに、数字に、質問して、入れる！それをつなげて！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "8: `strip` e `lower`. 9: `int` nas partidas, `>` e dois-pontos. 10: `append` do nome. 11: o `f` "
                "antes das aspas e `len` nas chaves. Recuos: um, um, dois, nenhum."
            ),
            en=(
                "8: `strip` and `lower`. 9: `int` on the matches, `>` and a colon. 10: `append` the name. 11: the "
                "`f` before the quotes and `len` in the braces. Indents: one, one, two, none."
            ),
            ja=(
                "8：`strip` と `lower`。9：試合数に `int`、`>`、コロン。10：名前を `append`。11：引用符の前に "
                "`f`、波かっこに `len`。字下げは1、1、2、0。"
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola do lanche!\n`label = snack["name"].strip().lower()`\n`if int(snack["price"]) > 0:`\n'
                "`    cheap.append(label)`\nTroca pelos nomes daqui, e confere os recuos!"
            ),
            en=(
                'Snack cheat sheet!\n`label = snack["name"].strip().lower()`\n`if int(snack["price"]) > 0:`\n'
                "`    cheap.append(label)`\nSwap in the names from here, and check the indents!"
            ),
            ja=(
                'おやつのカンペ！\n`label = snack["name"].strip().lower()`\n`if int(snack["price"]) > 0:`\n'
                "`    cheap.append(label)`\nここの名前に変えて、字下げも確認！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_CLEAN,
            pt_br="Linha 8: o nome vem com espaço e gritando! `strip` corta as pontas, `lower` abaixa a voz!",
            en="Line 8: the name comes with spaces and shouting! `strip` trims the ends, `lower` turns it down!",
            ja="8行目：名前に空白があって、大文字でさけんでる！`strip` ではしを切って、`lower` で小声に！",
        ),
        step(
            LINE_CHECK,
            pt_br="Linha 9: as partidas são texto! `int()` primeiro, depois a pergunta: maior que zero?",
            en="Line 9: the matches are text! `int()` first, then the question: greater than zero?",
            ja="9行目：試合数は文字列！まず `int()`、それから質問：0より大きい？",
        ),
        step(
            LINE_KEEP,
            pt_br="Linha 10: só entra quem jogou! `append` do nome limpo, recuado dentro do `if`!",
            en="Line 10: only who played gets in! `append` the clean name, indented inside the `if`!",
            ja="10行目：入れるのは遊んだ人だけ！きれいな名前を `append`、`if` の中に字下げ！",
        ),
        step(
            LINE_REPORT,
            pt_br="Linha 11: encosta na parede, fora do `for`! O `f` liga as chaves, e o `len` conta a lista!",
            en="Line 11: against the wall, outside the `for`! The `f` turns the braces on, and `len` counts the list!",
            ja="11行目：壁ぎわ、`for` の外！`f` で波かっこが動いて、`len` がリストを数える！",
        ),
    ),
    feedback={
        ERR_NO_CHECK: line(
            pt_br="A linha 9 tá vazia! Quem decide quem entra na festa? Falta o `if` com a pergunta!",
            en="Line 9 is empty! Who decides who gets into the party? The `if` with the question is missing!",
            ja="9行目が空っぽ！だれが入れるか、だれが決めるの？質問つきの `if` がいるよ！",
        ),
        ERR_NOT_KEPT: line(
            pt_br="A linha 10 tá vazia! Você achou quem jogou e deixou a pessoa na porta! Guarda em `active`!",
            en="Line 10 is empty! You found who played and left them at the door! Keep them in `active`!",
            ja="10行目が空っぽ！遊んだ人を見つけたのに、ドアの外！`active` に入れて！",
        ),
        ERR_WRONG_INDENT: line(
            pt_br="Tem linha morando na casa errada! A 8 e a 9 são do `for`: um recuo! A 10 é do `if`: dois!",
            en="Some line is living in the wrong house! 8 and 9 belong to the `for`: one indent! 10 to the `if`: two!",
            ja="家をまちがえてる行があるよ！8と9は `for` の中：字下げ1つ！10は `if` の中：2つ！",
        ),
        ERR_NO_NAME: line(
            pt_br="A linha 10 procura `name`, e ninguém criou! A linha 8 começa com `name =`!",
            en="Line 10 looks for `name`, and nobody created it! Line 8 starts with `name =`!",
            ja="10行目が `name` を探してるのに、だれも作ってない！8行目は `name =` で始めて！",
        ),
        ERR_NO_REPORT: line(
            pt_br="A linha 12 quer imprimir `report`, e ele não existe! A linha 11 começa com `report =`!",
            en="Line 12 wants to print `report`, and it doesn't exist! Line 11 starts with `report =`!",
            ja="12行目は `report` を出したいのに、ない！11行目は `report =` で始めて！",
        ),
        ERR_TEXT_NUMBER: line(
            pt_br="O trenzinho de terça! As partidas são texto, e texto não se compara com número! Falta o `int()`!",
            en="Tuesday's little train! The matches are text, and text can't be compared to a number! Add `int()`!",
            ja="火曜日の電車だ！試合数は文字列で、数字とは比べられない！`int()` がいるよ！",
        ),
        ERR_WITHOUT_F: line(
            pt_br="Saíram as chaves peladas! Sem o `f` antes das aspas, o Python lê tudo como letra!",
            en="The braces came out naked! Without the `f` before the quotes, Python reads it all as letters!",
            ja="波かっこがそのまま出てる！引用符の前に `f` がないと、ぜんぶただの文字だよ！",
        ),
        ERR_KEPT_CARD: line(
            pt_br="Você guardou a ficha inteira, com gaveta e tudo! O relatório só quer o `name` limpinho!",
            en="You kept the whole card, drawers and all! The report only wants the nice clean `name`!",
            ja="カードを引き出しごと入れちゃった！レポートにほしいのは、きれいな `name` だけ！",
        ),
        ERR_ZERO_COUNTS: line(
            pt_br="Entrou gente que nunca jogou! Quem tem zero partidas não pega bolo! Confere a pergunta da linha 9!",
            en="People who never played got in! Zero matches, no cake! Check the question on line 9!",
            ja="一度も遊んでない人が入ってる！0試合の人にケーキはなし！9行目の質問を確認！",
        ),
        ERR_NAME_NOT_CLEAN: line(
            pt_br="A conta tá certa, os nomes não! Tem espaço sobrando ou letra gritando! `strip` E `lower`, linha 8!",
            en="The count is right, the names aren't! Extra spaces or shouting letters! `strip` AND `lower`, line 8!",
            ja="数は合ってる、名前がまだ！空白か大文字が残ってるよ！8行目に `strip` と `lower` の両方！",
        ),
        ERR_REPORT_DIFFERS: line(
            pt_br="Quase! Compara o esperado com o que saiu, letra por letra, e volta na linha daquele pedaço!",
            en="Almost! Compare the expected text with the output, letter by letter, and go back to that piece's line!",
            ja="おしい！期待した文と出た文を1文字ずつ比べて、ちがうところの行にもどって！",
        ),
        ERR_REPORT_PYTHON: line(
            pt_br="Travou! Última linha do terminal primeiro! Ela diz o número da linha que caiu na raid!",
            en="It crashed! Last line of the terminal first! It says which line fell in the raid!",
            ja="止まっちゃった！ターミナルの最後の行から！レイドで倒れた行の番号が書いてある！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Cinco dias em quatro linhas! Na segunda você nem sabia o que era `print`! Olha só pra você!",
            en="Five days in four lines! On Monday you didn't even know what `print` was! Look at you!",
            ja="5日間が4行に！月曜日は `print` も知らなかったのに！見てよ、自分を！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Relatório pronto! Raid com guia ainda é raid! O loot é o mesmo!",
            en="Report done! A raid with a guide is still a raid! Same loot!",
            ja="レポート完成！攻略を見てもレイドはレイド！もらえるお宝は同じ！",
        ),
    },
)
