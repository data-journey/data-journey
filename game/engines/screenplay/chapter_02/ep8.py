"""Roteiro do episódio 2.8: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.call_mother.rules import (
    ERR_ANOTHER_CARD,
    ERR_COPIED,
    ERR_NOT_CALLED,
    ERR_ONLY_SUPER,
    ERR_WRONG_DATA,
    LINE_SUPER,
)
from engines.challenges.call_mother.rules import ERR_OTHER_CARD as ERR_MOTHER_OTHER_CARD
from engines.challenges.call_mother.rules import ERR_PYTHON as ERR_MOTHER_PYTHON
from engines.challenges.suspect_account.rules import (
    ERR_NO_MOTHER,
    ERR_NO_PARENTHESES,
    ERR_PYTHON,
    ERR_WRONG_NAME,
    LINE_CLASS,
)
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_INHERITANCE, NOTE_SUPER
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.8 A ------------------------------------------------------------------------
SUSPECT_ACCOUNT = ChallengeLines(
    title=line(
        pt_br="Filha de Player",
        en="Daughter of Player",
        ja="Playerの子ども",
    ),
    prompt=line(
        pt_br=(
            "Uma conta suspeita tem tudo o que um jogador tem, e mais um motivo anotado. Não precisa de um molde "
            "do zero.\n"
            "Linha 4: faça `SuspectAccount` nascer de `Player`.\n"
            "Clique em TESTAR: a ficha nova responde pela antiga e mostra o motivo."
        ),
        en=(
            "A suspect account has everything a player has, plus a written reason. It doesn't need a mould from "
            "scratch.\n"
            "Line 4: make `SuspectAccount` be born from `Player`.\n"
            "Click TEST: the new card answers like the old one and shows the reason."
        ),
        ja=(
            "あやしいアカウントには、プレイヤーと同じものが全部ある。あとは、理由のメモだけ。"
            "型を一から作らなくていい。\n"
            "4行目：`SuspectAccount` を `Player` から生まれさせる。\n"
            "「テスト」をクリック。新しいカードが、元のカードと同じように答えて、理由も出す。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="A suspeita é um jogador com um bilhete! Se eu copiar o molde inteiro, a Yara aparece pela janela!",
            en="A suspect is a player with a note! If I copy the whole mould, Yara will come in through the window!",
            ja="あやしい子も、メモがついただけのプレイヤー！型を丸ごとコピーしたら、ヤラが窓から来ちゃう！",
        ),
        concept=line(
            pt_br=(
                "`class Filha(Mae):` cria um molde a partir de outro. A filha já nasce com os dados e os métodos "
                "da mãe.\n"
                "Dentro dela, só entra o que é novo."
            ),
            en=(
                "`class Child(Parent):` makes a mould from another one. The child is born with the parent's data "
                "and methods.\n"
                "Inside it goes only what is new."
            ),
            ja=(
                "`class Child(Parent):` は、別の型から新しい型を作る。"
                "子どもは、親のデータとメソッドを持って生まれる。\n"
                "中に書くのは、新しいものだけ。"
            ),
        ),
        example=(
            'class Snack:\n    def taste(self):\n        return "good"\n'
            'class Cookie(Snack):\n    def shape(self):\n        return "round"\n'
            "print(Cookie().taste())\n"
            "# good"
        ),
        controls=line(
            pt_br="Digitar: complete a linha 4 · Montar com blocos · TESTAR confere 3 contas · Dica.",
            en="Type: complete line 4 · Build with blocks · TEST checks 3 accounts · Hint.",
            ja="入力する：4行目を完成させる ・ ブロックで組む ・ 「テスト」で3つのアカウントを確認 ・ ヒント。",
        ),
        note_id=NOTE_INHERITANCE,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Roda! Ela vai reclamar que não sabe receber nada! É uma ficha sem mãe!",
        en="Run it! It'll complain that it can't take anything! It's a card with no mother!",
        ja="実行！「何も受け取れない」って言うよ！お母さんのいないカードだから！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Em vez de esculpir outro molde, encaixa em cima do que já existe!",
            en="Instead of carving another mould, snap it on top of the one that exists!",
            ja="新しく彫らないで、もうある型の上にはめよう！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="O nome do molde original vai entre parênteses, logo depois do nome novo. Antes dos dois-pontos.",
            en="The original mould's name goes in parentheses, right after the new name. Before the colon.",
            ja="元の型の名前を、丸かっこに入れて、新しい名前のすぐ後に。コロンの前。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola com buraco!\n`class SuspectAccount(___):`\nFalta o nome da mãe! Ele está na linha do `import`!"
            ),
            en=(
                "Cheat sheet with gaps!\n`class SuspectAccount(___):`\n"
                "The gap is the mother's name! It's on the `import` line!"
            ),
            ja=("穴あきカンペ！\n`class SuspectAccount(___):`\n穴に入るのは、お母さんの名前！`import` の行にある！"),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_CLASS,
            pt_br="Sozinha, a `SuspectAccount` só sabe guardar motivo! Nome e dias ela nunca viu!",
            en="On its own, `SuspectAccount` only knows how to keep a reason! It never saw a name or days!",
            ja="`SuspectAccount` だけだと、理由しかしまえない！名前も日数も知らない！",
        ),
        step(
            LINE_CLASS,
            pt_br="A `Player` sabe tudo isso! A linha 2 já trouxe ela pra cá!",
            en="`Player` knows all that! Line 2 already brought it here!",
            ja="`Player` なら全部知ってる！2行目で、もう来てるよ！",
        ),
        step(
            LINE_CLASS,
            pt_br="Põe a mãe entre parênteses: `(Player)`! A filha já nasce de mochila cheia!",
            en="Put the mother in parentheses: `(Player)`! The child is born with a full backpack!",
            ja="お母さんを丸かっこに：`(Player)`！子どもは、中身の入ったリュックで生まれる！",
        ),
    ),
    feedback={
        ERR_NO_MOTHER: line(
            pt_br="Ela nasceu sem mãe! Não sabe guardar nome nem dias! Diz de quem ela vem!",
            en="It was born without a mother! It can't keep a name or days! Say where it comes from!",
            ja="お母さんがいない！名前も日数もしまえない！だれの子か書いて！",
        ),
        ERR_NO_PARENTHESES: line(
            pt_br="A mãe ficou do lado de fora! Ela vai entre parênteses, colada no nome!",
            en="The mother is standing outside! She goes in parentheses, right next to the name!",
            ja="お母さんが外に立ってる！丸かっこに入れて、名前にくっつけて！",
        ),
        ERR_WRONG_NAME: line(
            pt_br="O Python não conhece essa mãe! É `Player`, com P grande! E ninguém é mãe de si mesmo!",
            en="Python doesn't know that mother! It's `Player`, capital P! And nobody is their own mother!",
            ja="Pythonはそのお母さんを知らない！大文字のPで `Player`！自分のお母さんにはなれないよ！",
        ),
        ERR_PYTHON: line(
            pt_br="O Python tropeçou! Abre parêntese, `Player`, fecha parêntese! Só isso!",
            en="Python tripped! Open parenthesis, `Player`, close parenthesis! That's all!",
            ja="Pythonがつまずいた！丸かっこを開いて、`Player`、閉じる！それだけ！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Uma palavra entre parênteses! Ela herdou tudo! Queria ter herdado alguma coisa assim!",
            en="One word in parentheses! It inherited everything! I wish I'd inherited something like that!",
            ja="丸かっこに1語だけ！それで全部受けついだ！わたしもそんな家に生まれたかった！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Nasceu com tudo! E a gente só escreveu o que é novo! Sem copiar!",
            en="Born with everything! And we only wrote what's new! No copying!",
            ja="全部持って生まれた！書いたのは新しいところだけ！コピーなし！",
        ),
    },
)

# Desafio 2.8 B ------------------------------------------------------------------------
CALL_MOTHER = ChallengeLines(
    title=line(
        pt_br="Liga pra mãe",
        en="Call Your Mother",
        ja="お母さんに電話",
    ),
    prompt=line(
        pt_br=(
            "Agora o motivo chega junto com a conta. O `__init__` novo tomou o lugar do antigo, e o nome e os dias "
            "sumiram.\n"
            "Linha 6: chame o `__init__` da mãe, com o nome e os dias.\n"
            "Clique em TESTAR: a ficha sai completa, e com o nome limpo."
        ),
        en=(
            "Now the reason arrives with the account. The new `__init__` took the old one's place, and the name "
            "and days vanished.\n"
            "Line 6: call the mother's `__init__`, with the name and the days.\n"
            "Click TEST: the card comes out complete, with a clean name."
        ),
        ja=(
            "今度は、理由もいっしょに届く。新しい `__init__` が古いほうの代わりに動いて、名前と日数が消えた。\n"
            "6行目：名前と日数を渡して、お母さんの `__init__` を呼ぶ。\n"
            "「テスト」をクリック。名前のきれいな、完成したカードが出る。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Ela saiu de casa com o bolso cheio de motivo e sem documento! Faltou ligar pra mãe antes!",
            en="It left home with a pocket full of reasons and no papers! It should have called its mother first!",
            ja="理由だけポケットに入れて、名札なしで出かけちゃった！先にお母さんに電話しなきゃ！",
        ),
        concept=line(
            pt_br=(
                "Quando a filha tem um `__init__` próprio, o da mãe não roda sozinho.\n"
                "`super()` é a mãe desta ficha. `super().__init__(dados)` pede que ela preencha a parte dela "
                "primeiro."
            ),
            en=(
                "When the child has its own `__init__`, the parent's doesn't run by itself.\n"
                "`super()` is this card's mother. `super().__init__(data)` asks her to fill in her part first."
            ),
            ja=(
                "子どもに自分の `__init__` があると、親のほうは自動では動かない。\n"
                "`super()` は、このカードのお母さん。`super().__init__(data)` で、先に親の分を書いてもらう。"
            ),
        ),
        example=(
            "class Snack:\n    def __init__(self, price):\n        self.price = price\n"
            "class Cookie(Snack):\n    def __init__(self, price, shape):\n        super().__init__(price)\n        "
            "self.shape = shape\n"
            'print(Cookie(3, "round").price)\n'
            "# 3"
        ),
        controls=line(
            pt_br="Digitar: escreva a linha 6 · Montar com blocos · TESTAR confere 3 contas · Dica.",
            en="Type: write line 6 · Build with blocks · TEST checks 3 accounts · Hint.",
            ja="入力する：6行目を書く ・ ブロックで組む ・ 「テスト」で3つのアカウントを確認 ・ ヒント。",
        ),
        note_id=NOTE_SUPER,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Roda! Ela tem motivo e não tem nome! É a pessoa mais suspeita do mundo!",
        en="Run it! It has a reason and no name! It's the most suspicious person in the world!",
        ja="実行！理由はあるのに、名前がない！世界一あやしい！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Puxa a cordinha do sino! O molde de baixo acorda e preenche a parte dele!",
            en="Pull the bell rope! The mould below wakes up and fills in its part!",
            ja="ベルのひもを引っぱって！下の型が起きて、自分の分を書いてくれる！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="`super()`, ponto, `__init__`. Nos parênteses, o que a mãe pede: o nome e os dias.",
            en="`super()`, dot, `__init__`. In the parentheses, what the mother asks for: the name and the days.",
            ja="`super()`、点、`__init__`。丸かっこには、親がほしがるもの。名前と日数。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola com buraco!\n`super().__init__(name, ___)`\nA mãe pede duas coisas! O nome já foi! Falta a outra!"
            ),
            en=(
                "Cheat sheet with gaps!\n`super().__init__(name, ___)`\n"
                "The mother asks for two things! The name is there! One to go!"
            ),
            ja=("穴あきカンペ！\n`super().__init__(name, ___)`\nお母さんがほしいものは2つ！名前はもうある！あと1つ！"),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_SUPER,
            pt_br="O `__init__` novo entrou no lugar do antigo! Ninguém mais guarda o nome!",
            en="The new `__init__` took the old one's place! Nobody keeps the name anymore!",
            ja="新しい `__init__` が古いほうと入れかわった！もうだれも名前をしまってない！",
        ),
        step(
            LINE_SUPER,
            pt_br="Chama a mãe: `super()`! E pede pra ela fazer a parte dela: `.__init__`!",
            en="Call the mother: `super()`! And ask her to do her part: `.__init__`!",
            ja="お母さんを呼ぶ：`super()`！それで、お母さんの分を頼む：`.__init__`！",
        ),
        step(
            LINE_SUPER,
            pt_br="Entrega o que ela precisa: `super().__init__(name, days)`! Depois vem o motivo!",
            en="Hand over what she needs: `super().__init__(name, days)`! The reason comes after!",
            ja="必要なものを渡す：`super().__init__(name, days)`！理由は、そのあと！",
        ),
    ),
    feedback={
        ERR_NOT_CALLED: line(
            pt_br="Ninguém ligou pra mãe! A ficha tem motivo e não tem nome! Linha 6: `super()`!",
            en="Nobody called the mother! The card has a reason and no name! Line 6: `super()`!",
            ja="だれも電話してない！理由はあるのに名前がない！6行目に `super()`！",
        ),
        ERR_COPIED: line(
            pt_br="Isso é copiar a mãe! Ela também limpa o nome e conta os dias! Chama ela com `super()`!",
            en="That's copying the mother! She also cleans the name and counts the days! Call her with `super()`!",
            ja="それはお母さんのコピー！名前をきれいにするのも、日数も、お母さんの仕事！`super()` で呼んで！",
        ),
        ERR_ANOTHER_CARD: line(
            pt_br="Você chamou a `Player` pelo nome, e ela não mexeu nesta ficha! Aqui a mãe atende por `super()`!",
            en="You called `Player` by name, and it didn't touch this card! Here the mother answers to `super()`!",
            ja="名前で `Player` を呼んでも、このカードは変わらない！ここでは `super()` って呼んで！",
        ),
        ERR_ONLY_SUPER: line(
            pt_br="Você ligou e não falou nada! Pede pra ela: `.__init__`, com o nome e os dias!",
            en="You called and said nothing! Ask her: `.__init__`, with the name and the days!",
            ja="電話して、だまってる！`.__init__` に名前と日数を渡して頼んで！",
        ),
        ERR_WRONG_DATA: line(
            pt_br="A mãe atendeu e recebeu a coisa errada! Ela quer `name` e `days`, nessa ordem!",
            en="The mother answered and got the wrong thing! She wants `name` and `days`, in that order!",
            ja="電話はつながったけど、渡すものが違う！`name` と `days`、この順番で！",
        ),
        ERR_MOTHER_PYTHON: line(
            pt_br="O Python tropeçou! `super()`, ponto, `__init__` com dois traços de cada lado, e os dados!",
            en="Python tripped! `super()`, dot, `__init__` with two underscores on each side, and the data!",
            ja="Pythonがつまずいた！`super()`、点、両側に下線2本ずつの `__init__`、それからデータ！",
        ),
        ERR_MOTHER_OTHER_CARD: line(
            pt_br="A ficha saiu com dado trocado! Passa `name` e `days` do jeito que chegaram!",
            en="The card came out with mixed-up data! Pass `name` and `days` just as they arrived!",
            ja="カードのデータが違う！届いた `name` と `days` をそのまま渡して！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Documento, dias e motivo! Ninguém é acusado sem ficha completa! Essa regra é minha!",
            en="Papers, days and reason! Nobody gets accused without a complete card! That rule is mine!",
            ja="名札、日数、理由！カードがそろうまで、だれも犯人にしない！わたしの決まり！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Ela ligou pra mãe! Agora tem nome! E o nome tá limpinho!",
            en="It called its mother! Now it has a name! And the name is squeaky clean!",
            ja="お母さんに電話できた！名前もある！しかも、ぴかぴか！",
        ),
    },
)
