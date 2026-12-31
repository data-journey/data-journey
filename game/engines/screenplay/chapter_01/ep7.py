"""Roteiro do episódio 1.7: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.player_card.rules import (
    ERR_BY_POSITION,
    ERR_CARD_DIFFERS,
    ERR_EXTRA_SPACE,
    ERR_FIXED_NUMBER,
    ERR_NO_MATCHES,
    ERR_OTHER_FIELD,
    LINE_MATCHES,
)
from engines.challenges.player_card.rules import ERR_KEY_WITHOUT_QUOTES as ERR_CARD_KEY_WITHOUT_QUOTES
from engines.challenges.player_card.rules import ERR_NO_SUCH_KEY as ERR_CARD_NO_SUCH_KEY
from engines.challenges.player_card.rules import ERR_PYTHON as ERR_CARD_PYTHON
from engines.challenges.player_stack.rules import (
    ERR_EMPTY_BODY,
    ERR_LAST_ONLY,
    ERR_NO_INDENT,
    ERR_TOTAL_DIFFERS,
    ERR_WHOLE_STACK,
    LINE_BODY,
)
from engines.challenges.player_stack.rules import ERR_KEY_WITHOUT_QUOTES as ERR_STACK_KEY_WITHOUT_QUOTES
from engines.challenges.player_stack.rules import ERR_NO_SUCH_KEY as ERR_STACK_NO_SUCH_KEY
from engines.challenges.player_stack.rules import ERR_OTHER_FIELD as ERR_STACK_OTHER_FIELD
from engines.challenges.player_stack.rules import ERR_PYTHON as ERR_STACK_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA
from engines.data.glossary_model import NOTE_DICT, NOTE_LIST_OF_DICTS
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 1.7 A — Gaveta com Etiqueta (dicionário). Mentora: Lia, no terraço, com a boca cheia de pregadores.
PLAYER_CARD = ChallengeLines(
    title=line(pt_br="Gaveta com Etiqueta", en="Labeled Drawers", ja="ラベルつきの引き出し"),
    prompt=line(
        pt_br=(
            "A ficha do Kiko está na linha 1, num dicionário: cada campo tem uma etiqueta.\n"
            'Na linha 2, guarde em `matches` as partidas dele, pela etiqueta `"matches"`.\n'
            "Clique em TESTAR: nas 3 fichas, sai o número de partidas de cada uma."
        ),
        en=(
            "Kiko's card is on line 1, in a dictionary: every field has a label.\n"
            'On line 2, store his matches in `matches`, by the label `"matches"`.\n'
            "Click TEST: on all 3 cards, each one prints its own number of matches."
        ),
        ja=(
            "1行目は、辞書になったKikoのカード。どの項目にもラベルがついている。\n"
            '2行目で、ラベル `"matches"` を使って、彼の試合数を `matches` に入れよう。\n'
            "「テスト」をクリック。3枚のカードで、それぞれの試合数が出れば成功。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Duzentas e trinta e duas fichas e um vento com raiva! Primeiro uma ficha só, pra aquecer!",
            en="Two hundred and thirty-two cards and an angry wind! Just one card first, to warm up!",
            ja="カードが232枚、それに怒ってる風！まずは1枚だけ、ウォーミングアップ！",
        ),
        concept=line(
            pt_br=(
                "Um dicionário guarda pares entre `{` e `}`: a etiqueta (a chave), dois-pontos e o valor.\n"
                'Você pega o valor pelo nome da chave, entre aspas: `player["level"]`. Número de posição é coisa '
                "de lista."
            ),
            en=(
                "A dictionary keeps pairs between `{` and `}`: the label (the key), a colon and the value.\n"
                'You get the value by the name of its key, in quotes: `player["level"]`. Position numbers are for '
                "lists."
            ),
            ja=(
                "辞書は `{` と `}` の間にペアをしまう。ラベル（キー）、コロン、そして値。\n"
                '値はキーの名前を引用符で囲んで取り出す：`player["level"]`。場所の番号はリストのやり方。'
            ),
        ),
        example=(
            'snack = {"name": "pudding", "price": 3}\nprint(snack["name"])\n# pudding\n'
            'print(snack["price"])\n# 3'
        ),
        controls=line(
            pt_br=(
                "Digitar: mude a linha 2 · Montar com blocos: escolha a linha numa lista · TESTAR confere 3 fichas "
                "· Dica."
            ),
            en="Type: change line 2 · Build with blocks: pick the line from a list · TEST checks 3 cards · Hint.",
            ja="入力する：2行目を直す ・ ブロックで組む：行をリストから選ぶ ・ 「テスト」で3枚を確認 ・ ヒント。",
        ),
        note_id=NOTE_DICT,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br=(
            'A ficha do Kiko tá pronta! A linha 2 pede as partidas do jeito da lista. Aperta TESTAR e vê a gaveta '
            'reclamar!'
        ),
        en="Kiko's card is ready! Line 2 asks for the matches the list way. Hit TEST and hear the drawer complain!",
        ja=(
            'Kikoのカードはできてる！2行目はリストのやり方で試合数を呼んでる。「テスト」を押して、'
            '引き出しの文句を聞いて！'
        ),
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Lista é fila: chama pelo número! Dicionário é gaveta: chama pela etiqueta colada nela!",
            en="A list is a queue: call it by number! A dictionary is a drawer: call it by the label stuck on it!",
            ja="リストは行列だから、番号で呼ぶ！辞書は引き出しだから、貼ってあるラベルで呼ぶの！",
        ),
        2: say(
            MENTOR_LIA,
            pt_br="Só o que tá entre os colchetes da linha 2 muda! No lugar do 2, o nome da gaveta, entre aspas!",
            en="Only what's inside the brackets on line 2 changes! Instead of the 2, the drawer's name, in quotes!",
            ja="変えるのは2行目の角かっこの中だけ！2のかわりに、引き出しの名前を引用符で囲んで！",
        ),
        3: say(
            MENTOR_LIA,
            pt_br='Cola! A gaveta do preço:\n`price = snack["price"]`\nAgora faz com `matches` e `player`!',
            en='Cheat sheet! The price drawer:\n`price = snack["price"]`\nNow do it with `matches` and `player`!',
            ja='カンペ！値段の引き出し：\n`price = snack["price"]`\nこれを `matches` と `player` でやってみて！',
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="A linha 1 é a ficha! Cada gaveta tem etiqueta: `name`, `level` e `matches`!",
            en="Line 1 is the card! Every drawer has a label: `name`, `level` and `matches`!",
            ja="1行目がカード！引き出しにはそれぞれラベル：`name`、`level`、`matches`！",
        ),
        step(
            LINE_MATCHES,
            pt_br="Aqui tá `player[2]`! É jeito de lista, pedindo o terceiro da fila. Gaveta não faz fila!",
            en="Here it says `player[2]`! That's the list way, asking for third in line. Drawers don't queue!",
            ja="ここは `player[2]`！リストのやり方で、列の3番目を呼んでる。引き出しは並ばないよ！",
        ),
        step(
            LINE_MATCHES,
            pt_br='Troca o 2 pela etiqueta da gaveta das partidas: `"matches"`, com as aspas!',
            en='Swap the 2 for the label of the matches drawer: `"matches"`, quotes included!',
            ja='2を、試合数の引き出しのラベルに変えて：`"matches"`。引用符も忘れずに！',
        ),
        step(
            pt_br="TESTAR! São 3 fichas, pra ver se você abre a gaveta ou se decorou o número do Kiko!",
            en="TEST! There are 3 cards, to check that you open the drawer and didn't memorize Kiko's number!",
            ja="テスト！カードは3枚。引き出しを開けてるのか、Kikoの数字を覚えただけか、確かめるためだよ！",
        ),
    ),
    feedback={
        ERR_BY_POSITION: line(
            pt_br=(
                '`KeyError: 2`! A ficha procurou uma gaveta chamada 2 e não achou! Aqui ninguém tem número, só '
                'etiqueta!'
            ),
            en="`KeyError: 2`! The card looked for a drawer called 2 and found none! No numbers here, only labels!",
            ja="`KeyError: 2`！カードが「2」って引き出しを探して、見つからなかった！ここは番号じゃなくてラベルだよ！",
        ),
        ERR_CARD_KEY_WITHOUT_QUOTES: line(
            pt_br='Sem aspas, `matches` vira variável, e ela nem existe ainda! A etiqueta é texto: `"matches"`!',
            en=(
                "Without quotes, `matches` turns into a variable, and it doesn't exist yet! The label is text: "
                '`"matches"`!'
            ),
            ja='引用符がないと `matches` は変数になっちゃう。しかもまだない！ラベルは文字列：`"matches"`！',
        ),
        ERR_CARD_NO_SUCH_KEY: line(
            pt_br="Essa gaveta não existe! A etiqueta tem que ser igualzinha à da linha 1, letra por letra!",
            en="That drawer doesn't exist! The label has to match line 1 exactly, letter by letter!",
            ja="その引き出しはないよ！ラベルは1行目と1文字ずつ同じじゃないとだめ！",
        ),
        ERR_OTHER_FIELD: line(
            pt_br="Você abriu a gaveta do nível! O Kiko ganhou catorze partidas que ele nunca jogou!",
            en="You opened the level drawer! Kiko just got fourteen matches he never played!",
            ja="レベルの引き出しを開けちゃった！Kikoが、遊んでない14試合をもらっちゃったよ！",
        ),
        ERR_FIXED_NUMBER: line(
            pt_br="Deu certo pra uma ficha e errado pras outras! Não escreve o número: pede pra gaveta!",
            en="Right for one card and wrong for the others! Don't write the number: ask the drawer!",
            ja="1枚だけ合って、ほかはまちがい！数字を書かないで、引き出しに聞いて！",
        ),
        ERR_NO_MATCHES: line(
            pt_br="A linha 3 procura `matches`, e ninguém guardou nada nela! A linha 2 começa com `matches =`!",
            en="Line 3 looks for `matches`, and nobody stored anything in it! Line 2 starts with `matches =`!",
            ja="3行目が `matches` を探してるのに、だれも入れてない！2行目は `matches =` で始めて！",
        ),
        ERR_EXTRA_SPACE: line(
            pt_br="Tem um espaço sobrando no começo da linha! Aqui ela não mora dentro de ninguém, encosta na parede!",
            en="There's an extra space at the start of the line! It lives inside nothing here, so push it to the wall!",
            ja="行の頭に余分なスペースがあるよ！ここでは何の中でもないから、壁にぴったりつけて！",
        ),
        ERR_CARD_DIFFERS: line(
            pt_br="Alguma ficha saiu diferente! Olha qual teste falhou e confere a gaveta que você abriu!",
            en="Some card came out different! Look at which test failed and check the drawer you opened!",
            ja="どれかのカードがちがって出てる！失敗したテストを見て、開けた引き出しを確かめて！",
        ),
        ERR_CARD_PYTHON: line(
            pt_br="Travou! Lê o terminal e confere: o `player`, os colchetes e as aspas da etiqueta!",
            en="It crashed! Read the terminal and check: `player`, the brackets and the quotes on the label!",
            ja="止まっちゃった！ターミナルを読んで確認：`player`、角かっこ、ラベルの引用符！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Três fichas, três gavetas certas! Agora dá pra saber quem é o Kiko! E o Zeca! E a gêmea!",
            en="Three cards, three right drawers! Now we know who Kiko is! And Zeca! And the twin!",
            ja="3枚とも、正しい引き出し！これでKikoがだれかわかる！Zecaも！ふたごも！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br='Gaveta aberta! Teve cola no caminho, mas a etiqueta era a certa: `"matches"`!',
            en='Drawer open! There was a cheat sheet on the way, but it was the right label: `"matches"`!',
            ja='引き出しが開いた！カンペは使ったけど、ラベルは合ってた：`"matches"`！',
        ),
    },
)

# Desafio 1.7 B — Uma Pilha Só (lista de dicionários). Mentora: Lia, segurando a pilha contra o vento.
PLAYER_STACK = ChallengeLines(
    title=line(pt_br="Uma Pilha Só", en="One Stack", ja="ひとつの山"),
    prompt=line(
        pt_br=(
            "A pilha `players` tem uma ficha por pessoa, todas com as mesmas gavetas. O `total` e o `for` já estão "
            "prontos.\n"
            "Na linha 8, some em `total` as partidas de cada ficha. Ela fica dentro do `for`: recue a linha com Tab "
            "ou com o botão →.\n"
            "Clique em TESTAR: nas 3 pilhas, sai a soma das partidas."
        ),
        en=(
            "The `players` stack has one card per person, all with the same drawers. `total` and the `for` are "
            "ready.\n"
            "On line 8, add each card's matches to `total`. It goes inside the `for`: indent the line with Tab or "
            "the → button.\n"
            "Click TEST: on all 3 stacks, the sum of the matches comes out."
        ),
        ja=(
            "`players` の山には1人1枚のカード。どれも同じ引き出しを持っている。`total` と `for` はできている。\n"
            "8行目で、カードごとの試合数を `total` に足そう。この行は `for` の中：Tab か → ボタンで字下げする。\n"
            "「テスト」をクリック。3つの山で、試合数の合計が出れば成功。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Agora todas! Uma ficha por pessoa, uma em cima da outra, antes que o vento perceba!",
            en="Now all of them! One card per person, one on top of the other, before the wind notices!",
            ja="今度は全部！1人1枚、上に重ねて。風に気づかれる前に！",
        ),
        concept=line(
            pt_br=(
                "Uma lista pode guardar dicionários: uma ficha atrás da outra. O `for` pega uma ficha por vez, e você "
                'abre sempre a mesma gaveta: `player["matches"]`.\n'
                "O que é do `for` vai recuado: 4 espaços para a direita."
            ),
            en=(
                "A list can hold dictionaries: one card after another. The `for` takes one card at a time, and you "
                'always open the same drawer: `player["matches"]`.\n'
                "What belongs to the `for` is indented: 4 spaces to the right."
            ),
            ja=(
                "リストには辞書も入る。カードが1枚ずつ並ぶ。`for` は1枚ずつ取り出して、いつも同じ引き出しを開ける："
                '`player["matches"]`。\n'
                "`for` の中の行は字下げする。右に4スペース。"
            ),
        ),
        example=(
            'snacks = [\n    {"name": "pudding", "price": 3},\n    {"name": "pie", "price": 5},\n]\n'
            'total = 0\nfor snack in snacks:\n    total = total + snack["price"]\nprint(total)\n# 8'
        ),
        controls=line(
            pt_br=(
                "Digitar: escreva a linha 8 · Tab ou →: recua a linha · Shift+Tab ou ←: desfaz · Montar com blocos "
                "· TESTAR confere 3 pilhas · Dica."
            ),
            en=(
                "Type: write line 8 · Tab or →: indent the line · Shift+Tab or ←: undo · Build with blocks · TEST "
                "checks 3 stacks · Hint."
            ),
            ja=(
                "入力する：8行目を書く ・ Tab か →：字下げ ・ Shift+Tab か ←：もどす ・ ブロックで組む ・ "
                "「テスト」で3つの山を確認 ・ ヒント。"
            ),
        ),
        note_id=NOTE_LIST_OF_DICTS,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="A pilha do terraço tá aí! A linha 8 tá vazia, então o `for` não tem o que fazer! Aperta TESTAR e vê!",
        en="The rooftop stack is here! Line 8 is empty, so the `for` has nothing to do! Hit TEST and see!",
        ja="屋上の山はここ！8行目が空っぽだから、`for` はやることがない！「テスト」を押してみて！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                'O `for` já pega uma ficha por vez e chama ela de `player`! Falta abrir a gaveta e jogar no '
                'cofrinho!'
            ),
            en=(
                'The `for` already takes one card at a time and calls it `player`! Now open the drawer and drop it '
                'in the piggy bank!'
            ),
            ja="`for` はもう1枚ずつ取り出して、`player` って呼んでる！あとは引き出しを開けて、貯金箱に入れるだけ！",
        ),
        2: say(
            MENTOR_LIA,
            pt_br=(
                'É o cofrinho do lobby, `total = total + ...`! Só que entra a gaveta da ficha: `player["matches"]`! '
                "E recua a linha!"
            ),
            en=(
                'It\'s the lobby piggy bank, `total = total + ...`! But what goes in is the card\'s drawer: '
                '`player["matches"]`! And indent the line!'
            ),
            ja=(
                'ロビーの貯金箱、`total = total + ...` だよ！入れるのはカードの引き出し：`player["matches"]`！'
                'それと字下げ！'
            ),
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola! A soma dos preços:\n`    total = total + snack["price"]`\nAgora faz com `player` e '
                '`"matches"`!'
            ),
            en=(
                'Cheat sheet! Adding up prices:\n`    total = total + snack["price"]`\nNow do it with `player` and '
                '`"matches"`!'
            ),
            ja=(
                'カンペ！値段の合計：\n`    total = total + snack["price"]`\nこれを `player` と `"matches"` '
                'でやってみて！'
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="As linhas 1 a 5 são a pilha! Uma ficha por linha, todas com as gavetas `name` e `matches`!",
            en="Lines 1 to 5 are the stack! One card per line, all with the drawers `name` and `matches`!",
            ja="1行目から5行目が山！1行に1枚、どれも `name` と `matches` の引き出しつき！",
        ),
        step(
            pt_br="A linha 6 é o cofrinho, que começa no zero! A 7 é o `for`, que passa de ficha em ficha!",
            en="Line 6 is the piggy bank, starting at zero! Line 7 is the `for`, going card by card!",
            ja="6行目は0から始まる貯金箱！7行目は、カードを1枚ずつめくる `for`！",
        ),
        step(
            LINE_BODY,
            pt_br="A linha 8 é o que o `for` faz com cada ficha! Ela vai recuada, senão fica fora dele!",
            en="Line 8 is what the `for` does with each card! It's indented, or it ends up outside!",
            ja="8行目は、`for` がカード1枚ごとにやること！字下げしないと、外に出ちゃう！",
        ),
        step(
            LINE_BODY,
            pt_br='Escreve o cofrinho somando a gaveta `"matches"` da ficha, e aperta Tab pra recuar!',
            en='Write the piggy bank adding the card\'s `"matches"` drawer, and press Tab to indent!',
            ja='カードの `"matches"` の引き出しを足す貯金箱を書いて、Tabで字下げ！',
        ),
        step(
            pt_br="TESTAR! Três pilhas: a do terraço, a das gêmeas e a do ranking!",
            en="TEST! Three stacks: the rooftop one, the twins and the ranking!",
            ja="テスト！山は3つ：屋上の山、ふたごの山、ランキングの山！",
        ),
    ),
    feedback={
        ERR_EMPTY_BODY: line(
            pt_br="O `for` tá de braços cruzados! Ele precisa de uma linha recuada embaixo dele pra saber o que fazer!",
            en="The `for` is just standing there! It needs an indented line under it to know what to do!",
            ja="`for` が腕を組んで待ってる！何をするか知るために、下に字下げした行がいるの！",
        ),
        ERR_NO_INDENT: line(
            pt_br="A linha 8 ficou grudada na parede! Sem recuo, ela não é do `for`! Aperta Tab ou o botão →!",
            en="Line 8 is stuck to the wall! Without indentation it doesn't belong to the `for`! Press Tab or →!",
            ja="8行目が壁にくっついてる！字下げしないと `for` のものにならない！Tab か → を押して！",
        ),
        ERR_WHOLE_STACK: line(
            pt_br="Você abriu a gaveta da pilha inteira! Pilha não tem gaveta, quem tem é a ficha: `player`, sem o s!",
            en="You opened the drawer of the whole stack! A stack has no drawers, the card does: `player`, no s!",
            ja="山全体の引き出しを開けちゃった！山に引き出しはないよ。あるのはカード：`player`、sなし！",
        ),
        ERR_LAST_ONLY: line(
            pt_br=(
                'Sobrou só a última ficha! Sem o `total +`, cada ficha apaga a anterior! Lembra do cofrinho do '
                'lobby?'
            ),
            en=(
                'Only the last card is left! Without `total +`, each card erases the one before! Remember the lobby '
                'piggy bank?'
            ),
            ja="最後のカードしか残ってない！`total +` がないと、前のカードを消しちゃう！ロビーの貯金箱、覚えてる？",
        ),
        ERR_STACK_KEY_WITHOUT_QUOTES: line(
            pt_br='Etiqueta sem aspas vira variável, e `matches` não existe! A etiqueta é texto: `"matches"`!',
            en=(
                "A label without quotes turns into a variable, and `matches` doesn't exist! The label is text: "
                '`"matches"`!'
            ),
            ja='引用符のないラベルは変数になる。でも `matches` はない！ラベルは文字列：`"matches"`！',
        ),
        ERR_STACK_NO_SUCH_KEY: line(
            pt_br="Essa gaveta não existe nas fichas! A etiqueta tem que ser igualzinha à da pilha, letra por letra!",
            en="That drawer isn't on the cards! The label has to match the stack exactly, letter by letter!",
            ja="その引き出しはカードにないよ！ラベルは山と1文字ずつ同じじゃないとだめ！",
        ),
        ERR_STACK_OTHER_FIELD: line(
            pt_br="Você abriu a gaveta do nome! Kiko mais Zeca não dá número, dá dupla sertaneja!",
            en="You opened the name drawer! Kiko plus Zeca isn't a number, it's a country duo!",
            ja="名前の引き出しを開けちゃった！Kiko足すZecaは数字じゃなくて、漫才コンビだよ！",
        ),
        ERR_TOTAL_DIFFERS: line(
            pt_br="A soma saiu torta! Olha a pilha que falhou e confere o que entra no cofrinho a cada ficha!",
            en=(
                'The sum came out crooked! Look at the stack that failed and check what goes in the piggy bank each '
                'card!'
            ),
            ja="合計がずれてる！失敗した山を見て、カードごとに貯金箱に何を入れてるか確かめて！",
        ),
        ERR_STACK_PYTHON: line(
            pt_br="Travou! Lê o terminal e confere a linha 8: o `player`, os colchetes e as aspas!",
            en="It crashed! Read the terminal and check line 8: `player`, the brackets and the quotes!",
            ja="止まっちゃった！ターミナルを読んで、8行目を確認：`player`、角かっこ、引用符！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Três pilhas somadas, e o vento nem viu! O `for` não cansa e não fofoca, eu falei!",
            en=(
                "Three stacks added up, and the wind didn't even notice! The `for` never gets tired or gossips, "
                'told you!'
            ),
            ja="3つの山を合計、風にも気づかれなかった！`for` は疲れないし、うわさもしないって言ったでしょ！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Somou tudo! Teve cola no caminho, mas o cofrinho abriu a gaveta certa em cada ficha!",
            en=(
                'All added up! There was a cheat sheet on the way, but the piggy bank opened the right drawer on '
                'every card!'
            ),
            ja="全部足せた！カンペは使ったけど、貯金箱はどのカードでも正しい引き出しを開けた！",
        ),
    },
)
