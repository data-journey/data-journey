"""Roteiro do episódio 2.7: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.player_answers.rules import (
    ERR_ASKED_THE_MOULD,
    ERR_EVERYONE,
    ERR_NO_SELF,
    ERR_ONLY_NUMBER,
    ERR_OTHER_ANSWER,
    ERR_WHOLE_CARD,
    LINE_RETURN,
)
from engines.challenges.player_answers.rules import ERR_BACKWARDS as ERR_ANSWERS_BACKWARDS
from engines.challenges.player_answers.rules import ERR_BLANK as ERR_ANSWERS_BLANK
from engines.challenges.player_answers.rules import ERR_PYTHON as ERR_ANSWERS_PYTHON
from engines.challenges.player_mould.rules import (
    ERR_BACKWARDS,
    ERR_BLANK,
    ERR_NOT_KEPT,
    ERR_OTHER_CARD,
    ERR_OTHER_DRAWER,
    ERR_PYTHON,
    ERR_SAME_FOR_ALL,
    ERR_SELF_LOST,
    ERR_SWAPPED,
    LINE_COUNTRY,
    LINE_LEVEL,
)
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_CLASS, NOTE_METHOD
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.7 A ------------------------------------------------------------------------
PLAYER_MOULD = ChallengeLines(
    title=line(
        pt_br="Quatro listas, uma ficha",
        en="Four Lists, One Card",
        ja="4つのリストを、1枚のカードに",
    ),
    prompt=line(
        pt_br=(
            "As quatro listas escorregam, e cada jogador fica com o dado de outro. A ficha `Player` resolve: cada "
            "um carrega o que é seu.\n"
            "Linhas 5 e 6: guarde o nível e o país dentro da ficha, como a linha 4 já faz com o nome.\n"
            "Clique em TESTAR: cada ficha mostra os próprios dados."
        ),
        en=(
            "The four lists slip, and each player ends up with someone else's data. The `Player` card fixes it: "
            "everyone carries their own.\n"
            "Lines 5 and 6: keep the level and the country inside the card, as line 4 already does with the name.\n"
            "Click TEST: each card shows its own data."
        ),
        ja=(
            "4つのリストがずれて、データが別の人のものになる。`Player` のカードなら、自分のデータを自分で持てる。\n"
            "5行目と6行目：レベルと国を、カードの中にしまう。4行目の名前と同じやり方で。\n"
            "「テスト」をクリック。カードごとに、自分のデータが出る。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Quatro listas são quatro amigos no shopping! Um para pra ver tênis e ninguém mais se acha!",
            en="Four lists are four friends at the mall! One stops to look at shoes and nobody finds anybody!",
            ja="4つのリストは、買い物中の友だち4人！1人が靴を見はじめたら、もう会えない！",
        ),
        concept=line(
            pt_br=(
                "`class` é o molde da ficha. O `__init__` roda sozinho quando uma ficha nasce.\n"
                "`self` é a própria ficha. `self.price = price` guarda o preço dentro dela: à esquerda, a gaveta; "
                "à direita, o que chegou."
            ),
            en=(
                "`class` is the mould of the card. `__init__` runs by itself when a card is born.\n"
                "`self` is the card itself. `self.price = price` keeps the price inside it: the drawer on the "
                "left, what arrived on the right."
            ),
            ja=(
                "`class` はカードの型。`__init__` は、カードが生まれるときに自動で動く。\n"
                "`self` は、そのカード自身。`self.price = price` で、値段を中にしまう。"
                "左が引き出し、右が届いたもの。"
            ),
        ),
        example=(
            "class Snack:\n    def __init__(self, price):\n        self.price = price\n"
            "cookie = Snack(3)\n"
            "print(cookie.price)\n"
            "# 3"
        ),
        controls=line(
            pt_br="Digitar: escreva as linhas 5 e 6 · Montar com blocos · TESTAR confere 3 jogadores · Dica.",
            en="Type: write lines 5 and 6 · Build with blocks · TEST checks 3 players · Hint.",
            ja="入力する：5行目と6行目 ・ ブロックで組む ・ 「テスト」で3人を確認 ・ ヒント。",
        ),
        note_id=NOTE_CLASS,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Roda! A ficha vai dizer que não tem `level`! O nível chegou na porta e ninguém guardou!",
        en="Run it! The card will say it has no `level`! The level got to the door and nobody put it away!",
        ja="実行！カードが「`level` がない」って言うよ！レベルは玄関まで来たのに、だれもしまってない！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="A mochila tá aberta! O nome já entrou na linha 4! Falta o nível e o país!",
            en="The backpack is open! The name went in on line 4! The level and the country are missing!",
            ja="リュックは開いてる！名前は4行目で入った！あとはレベルと国！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="À esquerda, `self`, um ponto e o nome da gaveta. Depois `=`. À direita, o que chegou.",
            en="On the left, `self`, a dot and the drawer's name. Then `=`. On the right, what arrived.",
            ja="左に `self`、点、引き出しの名前。次に `=`。右に、届いたもの。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola com buraco!\n`self.level = ___`\n`self.___ = country`\n"
                "Um buraco é o que chegou! O outro é o nome da gaveta onde ele mora!"
            ),
            en=(
                "Cheat sheet with gaps!\n`self.level = ___`\n`self.___ = country`\n"
                "One gap is what arrived! The other is the name of the drawer where it lives!"
            ),
            ja=(
                "穴あきカンペ！\n`self.level = ___`\n`self.___ = country`\n"
                "1つは、届いたもの！もう1つは、しまう引き出しの名前！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_LEVEL,
            pt_br="`level = level` não guarda nada! O nível chega, olha em volta e some quando a função acaba!",
            en="`level = level` keeps nothing! The level arrives, looks around and vanishes when the function ends!",
            ja="`level = level` では何も残らない！レベルは来るけど、関数が終わると消えちゃう！",
        ),
        step(
            LINE_LEVEL,
            pt_br="Põe na mochila: `self.level = level`! `self` é esta ficha aqui, e só ela!",
            en="Put it in the backpack: `self.level = level`! `self` is this card right here, and only this one!",
            ja="リュックに入れる：`self.level = level`！`self` は、このカードのこと！",
        ),
        step(
            LINE_COUNTRY,
            pt_br="O país é igualzinho: `self.country = country`! Agora cada um anda com o que é seu!",
            en="The country works the same: `self.country = country`! Now everyone carries their own stuff!",
            ja="国も同じ：`self.country = country`！これで、みんな自分の荷物を持てる！",
        ),
    ),
    feedback={
        ERR_BLANK: line(
            pt_br="Tem linha vazia! Alguma coisa vai ficar fora da mochila!",
            en="There's an empty line! Something will be left out of the backpack!",
            ja="空の行があるよ！リュックに入らないものが出ちゃう！",
        ),
        ERR_SELF_LOST: line(
            pt_br="Você trocou a ficha pelo dado! `self` é a ficha inteira! Falta o ponto e a gaveta!",
            en="You swapped the card for the data! `self` is the whole card! It needs the dot and the drawer!",
            ja="カードがデータに化けちゃった！`self` はカード全体！点と引き出しの名前を足して！",
        ),
        ERR_BACKWARDS: line(
            pt_br="Tá ao contrário! Assim você procura na mochila antes de guardar! A gaveta vem antes do `=`!",
            en="It's backwards! You're looking in the backpack before packing! The drawer goes before the `=`!",
            ja="逆だよ！しまう前に、リュックの中を探してる！引き出しは `=` の左！",
        ),
        ERR_NOT_KEPT: line(
            pt_br="O dado chegou e não foi guardado! Sem `self.` na frente, ele some no fim da função!",
            en="The data arrived and wasn't kept! Without `self.` in front, it vanishes when the function ends!",
            ja="届いたのに、しまってない！前に `self.` がないと、関数が終わったら消えちゃう！",
        ),
        ERR_OTHER_DRAWER: line(
            pt_br="Guardou! Só que em outra gaveta! A linha 9 procura `level` e `country`, com esses nomes!",
            en="You kept it! In another drawer, though! Line 9 looks for `level` and `country`, by those names!",
            ja="しまえてる！でも、ちがう引き出し！9行目がさがすのは `level` と `country` だよ！",
        ),
        ERR_PYTHON: line(
            pt_br="O Python tropeçou! Confere: `self`, ponto, gaveta, `=` e o que chegou!",
            en="Python tripped! Check: `self`, dot, drawer, `=` and what arrived!",
            ja="Pythonがつまずいた！`self`、点、引き出し、`=`、届いたもの、の順番を見て！",
        ),
        ERR_SWAPPED: line(
            pt_br="O nível foi parar no país! É o meu script antigo de novo, só que com classe!",
            en="The level ended up in the country! It's my old script again, only classy!",
            ja="レベルと国が入れかわってる！わたしの古いスクリプトと同じことに！",
        ),
        ERR_SAME_FOR_ALL: line(
            pt_br="A Ana saiu certa, os outros não! Guarda o que chegou, não um texto fixo!",
            en="Ana came out right, the others didn't! Keep what arrived, not a fixed text!",
            ja="アナは合ってるけど、ほかの人が違う！決まった文字じゃなくて、届いたものをしまって！",
        ),
        ERR_OTHER_CARD: line(
            pt_br="A mochila tem coisa de outra pessoa! Nível em `self.level`, país em `self.country`!",
            en="The backpack has someone else's stuff! Level in `self.level`, country in `self.country`!",
            ja="リュックに別の人のものが入ってる！レベルは `self.level`、国は `self.country`！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Cada um com a própria mochila! Ninguém se perde mais! ...Por que eu não fiz isso antes?",
            en="Everyone with their own backpack! Nobody gets lost anymore! ...Why didn't I do this before?",
            ja="みんな自分のリュック！もう迷子にならない！...なんで前からこうしなかったんだろ？",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Guardou tudo! Quatro listas viraram uma ficha! Dá até pra respirar!",
            en="All packed! Four lists became one card! I can even breathe!",
            ja="全部しまえた！4つのリストが1枚のカードに！やっと息ができる！",
        ),
    },
)

# Desafio 2.7 B ------------------------------------------------------------------------
PLAYER_ANSWERS = ChallengeLines(
    title=line(
        pt_br="A ficha responde",
        en="The Card Answers",
        ja="カードが答える",
    ),
    prompt=line(
        pt_br=(
            "Cada relatório decide de um jeito quem voltou. Um método põe a regra dentro da ficha, igual para "
            "todos.\n"
            "Linha 6: devolva se esta ficha jogou mais de 1 dia.\n"
            "Clique em TESTAR: cada ficha da semana responde `True` ou `False`."
        ),
        en=(
            "Each report decides who came back in its own way. A method puts the rule inside the card, the same "
            "for everyone.\n"
            "Line 6: return whether this card played more than 1 day.\n"
            "Click TEST: each card of the week answers `True` or `False`."
        ),
        ja=(
            "だれが戻ったのか、レポートごとに決め方が違う。メソッドにすれば、決まりはカードの中。全員同じになる。\n"
            "6行目：このカードが1日より多く遊んだかどうかを返す。\n"
            "「テスト」をクリック。カードごとに `True` か `False` で答える。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Três relatórios, três regras, três respostas. Põe a regra na ficha. Ela responde sozinha.",
            en="Three reports, three rules, three answers. Put the rule in the card. It answers by itself.",
            ja="レポートが3つ、決まりも3つ、答えも3つ。決まりをカードに入れる。あとは、カードが答える。",
        ),
        concept=line(
            pt_br=(
                "Método é uma função que mora na ficha. Você chama com ponto e parênteses: `ficha.metodo()`.\n"
                "Lá dentro, `self` é a ficha que foi chamada. Para ler um dado dela, `self.` na frente."
            ),
            en=(
                "A method is a function that lives in the card. You call it with a dot and parentheses: "
                "`card.method()`.\n"
                "Inside, `self` is the card that was called. To read its data, put `self.` in front."
            ),
            ja=(
                "メソッドは、カードに住んでいる関数。点と丸かっこで呼ぶ：`card.method()`。\n"
                "中では、`self` が呼ばれたカード。そのデータを読むときは、前に `self.` をつける。"
            ),
        ),
        example=(
            "class Snack:\n    def __init__(self, price):\n        self.price = price\n    def "
            "is_cheap(self):\n        return self.price < 5\n"
            "print(Snack(3).is_cheap())\n"
            "# True"
        ),
        controls=line(
            pt_br="Digitar: escreva o pedaço da linha 6 · Montar com blocos · TESTAR confere 3 semanas · Dica.",
            en="Type: write the piece on line 6 · Build with blocks · TEST checks 3 weeks · Hint.",
            ja="入力する：6行目の続きを書く ・ ブロックで組む ・ 「テスト」で3つの週を確認 ・ ヒント。",
        ),
        note_id=NOTE_METHOD,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. Ele vai perguntar quem é `days`. Solto, não é de ninguém.",
        en="Run it. It will ask who `days` is. On its own, it belongs to no one.",
        ja="実行して。「`days` って、だれの？」と聞かれる。そのままだと、だれのものでもない。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="A ficha tem uma lampadinha! Aperta o botão e ela olha pra si mesma antes de acender!",
            en="The card has a little lamp! Press the button and it looks at itself before lighting up!",
            ja="カードに小さなランプ！ボタンを押すと、自分を見てから光る！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="O dado mora na ficha: `self`, ponto, `days`. Depois compara com 1.",
            en="The data lives in the card: `self`, dot, `days`. Then compare it with 1.",
            ja="データはカードの中。`self`、点、`days`。それから1と比べる。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=("Cola com buraco!\n`return self.___ > 1`\nFalta o dado que a ficha guardou quando nasceu!"),
            en=("Cheat sheet with gaps!\n`return self.___ > 1`\nThe gap is the data the card kept when it was born!"),
            ja=("穴あきカンペ！\n`return self.___ > 1`\n穴に入るのは、カードが生まれたとき、しまったデータ！"),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_RETURN,
            pt_br="`days` sozinho só existia no `__init__`! Quando ele acabou, o nome foi embora!",
            en="`days` alone only existed in `__init__`! When that ended, the name left!",
            ja="`days` だけだと、`__init__` の中にしかいない！終わったら、いなくなっちゃった！",
        ),
        step(
            LINE_RETURN,
            pt_br="Mas a ficha guardou uma cópia na mochila: `self.days`! É só abrir!",
            en="But the card kept it in the backpack: `self.days`! Just open it!",
            ja="でも、カードがリュックにしまってる：`self.days`！開けるだけ！",
        ),
        step(
            LINE_RETURN,
            pt_br="Agora pergunta: `self.days > 1`! A resposta é `True` ou `False`, e o `return` entrega!",
            en="Now ask: `self.days > 1`! The answer is `True` or `False`, and `return` hands it over!",
            ja="それから聞く：`self.days > 1`！答えは `True` か `False`。`return` が渡してくれる！",
        ),
    ),
    feedback={
        ERR_ANSWERS_BLANK: line(
            pt_br="O `return` não devolve nada. Diga o que a ficha responde.",
            en="`return` gives nothing back. Say what the card answers.",
            ja="`return` が何も返していない。カードの答えを書いて。",
        ),
        ERR_NO_SELF: line(
            pt_br="`days` de quem? Solto, o Python não sabe. Põe `self.` na frente.",
            en="Whose `days`? On its own, Python can't tell. Put `self.` in front.",
            ja="だれの `days`？そのままでは、Pythonに分からない。前に `self.` をつけて。",
        ),
        ERR_ASKED_THE_MOULD: line(
            pt_br="`Player` é o molde. Molde não jogou dia nenhum. Pergunte à ficha: `self`.",
            en="`Player` is the mould. Moulds never played a day. Ask the card: `self`.",
            ja="`Player` は型。型は、1日も遊んでいない。カードに聞いて。`self`。",
        ),
        ERR_WHOLE_CARD: line(
            pt_br="Você comparou a ficha inteira com um número. Diga qual dado dela: `self.days`.",
            en="You compared the whole card with a number. Say which of its data: `self.days`.",
            ja="カードを丸ごと数字と比べている。どのデータか書いて。`self.days`。",
        ),
        ERR_ANSWERS_PYTHON: line(
            pt_br="O Python parou. Confira `self`, o ponto, `days` e a comparação.",
            en="Python stopped. Check `self`, the dot, `days` and the comparison.",
            ja="Pythonが止まった。`self`、点、`days`、比べる記号を確認して。",
        ),
        ERR_ONLY_NUMBER: line(
            pt_br="Ela respondeu quantos dias. A pergunta é se voltou. Falta comparar com 1.",
            en="It answered how many days. The question is whether they came back. Compare it with 1.",
            ja="答えたのは日数。聞きたいのは、戻ったかどうか。1と比べて。",
        ),
        ERR_EVERYONE: line(
            pt_br="Todas disseram que voltaram, até a de um dia só. É mais de 1, não a partir de 1.",
            en="They all said they came back, even the one-day card. It's more than 1, not from 1.",
            ja="全員「戻った」。1日だけのカードまで。1以上ではなく、1より多い。",
        ),
        ERR_ANSWERS_BACKWARDS: line(
            pt_br="Respondeu ao contrário. `True` é para quem voltou.",
            en="It answered backwards. `True` is for who came back.",
            ja="答えが逆。`True` は、戻った人。",
        ),
        ERR_OTHER_ANSWER: line(
            pt_br="A resposta não bate com os dias da ficha. Uma comparação só: mais de 1.",
            en="The answer doesn't match the card's days. One comparison: more than 1.",
            ja="答えが、カードの日数と合わない。比べるのは1つ。1より多いか。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Uma regra, dentro da ficha. Os três relatórios vão ter que concordar. ...Vai ser estranho.",
            en="One rule, inside the card. The three reports will have to agree. ...That will be strange.",
            ja="決まりは1つ、カードの中。3つのレポートの意見がそろう。...落ち着かない。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Ela responde por si. Você não precisa explicar de quem está falando.",
            en="It answers for itself. You don't need to explain who you mean.",
            ja="自分で答えている。だれの話か、説明しなくていい。",
        ),
    },
)
