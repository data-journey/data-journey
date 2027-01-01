"""Roteiro do episódio 2.1: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.missing_level.rules import (
    ERR_BLANK_REPLACED,
    ERR_BRACKET,
    ERR_LOST_LEVEL,
    ERR_NO_LEVEL,
    ERR_NO_RESERVE,
    ERR_OTHER_RESERVE,
    LINE_LEVEL,
)
from engines.challenges.missing_level.rules import ERR_PYTHON as ERR_LEVEL_PYTHON
from engines.challenges.skip_blank.rules import (
    ERR_CATCHES_ALL,
    ERR_COUNTED_AS_PLAYER,
    ERR_NO_ACTION,
    ERR_NO_EXCEPT,
    ERR_NOT_COUNTED,
    ERR_OTHER_ERROR,
    ERR_WRONG_COUNT,
    LINE_EXCEPT,
    LINE_SKIP,
)
from engines.challenges.skip_blank.rules import ERR_PYTHON as ERR_SKIP_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_GET, NOTE_TRY_EXCEPT
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.1 A -------------------------------------------------------------------------
SKIP_BLANK = ChallengeLines(
    title=line(pt_br="O Relatório Chega ao Fim", en="The Report Reaches the End", ja="最後まで届くレポート"),
    prompt=line(
        pt_br=(
            'Uma ficha chegou com as partidas em branco. `int("")` dá `ValueError`, e o relatório para ali.\n'
            "Linha 11: diga qual erro o `except` segura. Linha 12: some 1 em `skipped`, a conta das fichas puladas.\n"
            "Clique em TESTAR: a ficha em branco é pulada e contada. Na ficha `surpresa`, o erro é outro, e o "
            "arquivo tem de parar."
        ),
        en=(
            'One card arrived with its matches blank. `int("")` gives `ValueError`, and the report stops there.\n'
            "Line 11: say which error the `except` catches. Line 12: add 1 to `skipped`, the count of skipped "
            "cards.\n"
            "Click TEST: the blank card is skipped and counted. In the `surprise` card the error is a different "
            "one, and the file must stop."
        ),
        ja=(
            '試合数が空っぽのカードが届いた。`int("")` は `ValueError` になり、レポートがそこで止まる。\n'
            "11行目：`except` が受け止めるエラーの名前を書く。12行目：とばしたカードの数 `skipped` に1を足す。\n"
            "「テスト」をクリック。空っぽのカードは、とばして数える。「想定外」のカードは別のエラーなので、"
            "ファイルは止まらなければならない。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Na sexta ela só viu ficha preenchida. Hoje veio uma em branco. Ela não pode cair por causa de uma.",
            en="On Friday it only saw filled cards. Today a blank one came. It can't fall because of one.",
            ja="金曜は、全部うまったカードだけ。今日は空っぽが1枚。1枚のために倒れてはいけない。",
        ),
        concept=line(
            pt_br=(
                "O `try` tenta as linhas de dentro. Se uma delas der o erro escrito no `except`, o Python pula para "
                "as linhas do `except` e segue.\n"
                "Um erro com outro nome continua parando o arquivo. `pass` quer dizer: não faz nada."
            ),
            en=(
                "`try` attempts the lines inside it. If one of them gives the error written in the `except`, Python "
                "jumps to the lines of the `except` and goes on.\n"
                "An error with another name still stops the file. `pass` means: do nothing."
            ),
            ja=(
                "`try` は、中の行を試す。`except` に書いた名前のエラーが出たら、`except` の中の行へ飛んで、先へ進む。\n"
                "別の名前のエラーなら、ファイルは止まる。`pass` は「何もしない」という意味。"
            ),
        ),
        example=(
            "sold = 0\nlost = 0\ntry:\n    sold = sold + 10 / 0\nexcept ZeroDivisionError:\n"
            "    lost = lost + 1\nprint(sold, lost)\n# 0 1"
        ),
        controls=line(
            pt_br="Digitar: escreva as linhas 11 e 12 · Montar com blocos · TESTAR confere 4 grupos de fichas · Dica.",
            en="Type: write lines 11 and 12 · Build with blocks · TEST checks 4 groups of cards · Hint.",
            ja="入力する：11行目と12行目を書く ・ ブロックで組む ・ 「テスト」で4組のカードを確認 ・ ヒント。",
        ),
        note_id=NOTE_TRY_EXCEPT,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda como está. Lê a última linha do erro. O nome dele é a resposta da linha 11.",
        en="Run it as it is. Read the last line of the error. Its name is the answer to line 11.",
        ja="まず、このまま実行。エラーの最後の行を読む。その名前が11行目の答え。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br=(
                "O `except` é goleiro de um chute só! Ele só pega a bola que tem o nome dele! Que nome apareceu "
                "no erro?"
            ),
            en="`except` is a goalie for one kind of shot! It only catches the ball with its name! Which name came up?",
            ja="`except` は、1種類のシュートしか取らないキーパー！名前が合うボールだけ！エラーの名前は何だった？",
        ),
        2: say(
            MENTOR_YARA,
            pt_br=(
                "11: `except`, o nome do erro do `int` e dois-pontos. 12: `skipped` recebe ele mesmo mais 1, como "
                "o `total` da linha 10."
            ),
            en=(
                "11: `except`, the name of the `int` error and a colon. 12: `skipped` gets itself plus 1, like "
                "`total` on line 10."
            ),
            ja="11：`except`、`int` のエラーの名前、コロン。12：`skipped` に自分たす1。10行目の `total` と同じ形。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola da barraquinha!\n`except ZeroDivisionError:`\n`    lost = lost + 1`\nTroca o erro pelo "
                "`ValueError` e `lost` pelo nome da conta daqui!"
            ),
            en=(
                "Food stall cheat sheet!\n`except ZeroDivisionError:`\n`    lost = lost + 1`\nSwap the error for "
                "`ValueError` and `lost` for the name of the count here!"
            ),
            ja=(
                "屋台のカンペ！\n`except ZeroDivisionError:`\n`    lost = lost + 1`\nエラーを `ValueError` に、"
                "`lost` をここの数の名前に変えて！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_EXCEPT,
            pt_br="O terminal diz `ValueError`! É o grito do `int` quando recebe um texto que não é número!",
            en="The terminal says `ValueError`! That's how `int` screams when it gets text that isn't a number!",
            ja="ターミナルに `ValueError`！`int` が、数字じゃない文字をもらったときのさけび声！",
        ),
        step(
            LINE_EXCEPT,
            pt_br="Linha 11: `except ValueError:`, com os dois-pontos! Agora só esse erro cai na rede!",
            en="Line 11: `except ValueError:`, with the colon! Now only that error falls into the net!",
            ja="11行目：`except ValueError:`、コロンも！これで、このエラーだけが網に落ちる！",
        ),
        step(
            LINE_SKIP,
            pt_br="O `pass` não faz nada! A ficha some e ninguém fica sabendo! A Yara tem alergia a isso!",
            en="`pass` does nothing! The card vanishes and nobody finds out! Yara is allergic to that!",
            ja="`pass` は何もしない！カードが消えて、だれも気づかない！ヤラはそれがアレルギー！",
        ),
        step(
            LINE_SKIP,
            pt_br="Linha 12: `skipped = skipped + 1`! Pulou uma, conta uma! E testa!",
            en="Line 12: `skipped = skipped + 1`! Skip one, count one! Then test!",
            ja="12行目：`skipped = skipped + 1`！1枚とばしたら、1つ数える！それでテスト！",
        ),
    ),
    feedback={
        ERR_NO_EXCEPT: line(
            pt_br="A linha 11 está vazia. Um `try` sem `except` é um trapézio sem rede. O Python nem deixa subir.",
            en="Line 11 is empty. A `try` without an `except` is a trapeze without a net. Python won't let you climb.",
            ja="11行目が空。`except` のない `try` は、網のない空中ブランコ。Pythonは登らせてもくれない。",
        ),
        ERR_NO_ACTION: line(
            pt_br="A linha 12 está vazia. A ficha caiu na rede, e ninguém anotou. Some 1 em `skipped`.",
            en="Line 12 is empty. The card fell into the net and nobody wrote it down. Add 1 to `skipped`.",
            ja="12行目が空。カードが網に落ちたのに、だれも書いていない。`skipped` に1を足す。",
        ),
        ERR_OTHER_ERROR: line(
            pt_br="Passou direto pela rede. O erro é `ValueError`, e a sua linha 11 espera outro. Lê o terminal.",
            en="It went straight past the net. The error is `ValueError`, and your line 11 waits for another. Read it.",
            ja="網をすり抜けた。エラーは `ValueError`。11行目は別の名前を待っている。ターミナルを読む。",
        ),
        ERR_SKIP_PYTHON: line(
            pt_br="Esse erro é novo, e é seu. Última linha do terminal primeiro: nome do erro, número da linha.",
            en="This error is new, and it's yours. Last line of the terminal first: error name, line number.",
            ja="これは新しいエラー。あなたの。まずターミナルの最後の行：エラーの名前と行番号。",
        ),
        ERR_CATCHES_ALL: line(
            pt_br=(
                "A ficha surpresa não tem o campo, e a sua rede escondeu isso. Segure só o `ValueError`. Erro que "
                "ninguém previu eu quero ver."
            ),
            en=(
                "The surprise card has no such field, and your net hid it. Catch only `ValueError`. An error nobody "
                "planned for, I want to see."
            ),
            ja="想定外のカードには項目そのものがない。それを網が隠した。受けるのは `ValueError` だけ。想定外は見たい。",
        ),
        ERR_NOT_COUNTED: line(
            pt_br="Chegou ao fim e disse que pulou zero. Mentira. Pular pode. Pular e não contar, não.",
            en="It reached the end and said it skipped zero. A lie. Skipping is fine. Skipping without counting isn't.",
            ja="最後まで行って「とばしたのは0」。うそ。とばすのはいい。数えないのは、だめ。",
        ),
        ERR_COUNTED_AS_PLAYER: line(
            pt_br=(
                "Você contou a ficha em branco como jogador. Ela não jogou. O 1 vai para `skipped`, não para `total`."
            ),
            en="You counted the blank card as a player. It didn't play. The 1 goes to `skipped`, not to `total`.",
            ja="空っぽのカードを、遊んだ人に数えた。遊んでいない。1を足すのは `total` ではなく `skipped`。",
        ),
        ERR_WRONG_COUNT: line(
            pt_br="A conta das puladas não bate. Compare os dois grupos com ficha em branco: um tem 1, o outro tem 2.",
            en="The skipped count is off. Compare the two groups with blank cards: one has 1, the other has 2.",
            ja="とばした数が合わない。空っぽのある2組を比べて。片方は1枚、もう片方は2枚。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Chegou ao fim e disse quantas pulou. ...Nove minutos. Eu já vi sênior pular calado.",
            en="It reached the end and said how many it skipped. ...Nine minutes. I've seen seniors skip in silence.",
            ja="最後まで行って、とばした数も言った。...9分。黙ってとばすシニアも見てきた。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="O relatório chegou ao fim. Com dica ou sem, a conta das puladas está lá. É o que importa.",
            en="The report reached the end. Hint or no hint, the skipped count is there. That's what matters.",
            ja="レポートは最後まで行った。ヒントがあってもなくても、とばした数は出ている。それが大事。",
        ),
    },
)

# Desafio 2.1 B -------------------------------------------------------------------------
MISSING_LEVEL = ChallengeLines(
    title=line(pt_br="A Gaveta Que Não Existe", en="The Drawer That Isn't There", ja="存在しない引き出し"),
    prompt=line(
        pt_br=(
            'Há fichas em que o campo `level` nem existe. `player["level"]` dá `KeyError` nelas.\n'
            'Linha 7: peça o nível com `.get` e dê um valor reserva, `"no level"`.\n'
            "Clique em TESTAR: quem tem nível mostra o nível, e quem não tem aparece como `no level`. Nível em "
            "branco continua em branco."
        ),
        en=(
            'Some cards don\'t even have the `level` field. On those, `player["level"]` gives `KeyError`.\n'
            'Line 7: ask for the level with `.get` and give a reserve value, `"no level"`.\n'
            "Click TEST: cards with a level show it, and the ones without it show up as `no level`. A blank level "
            "stays blank."
        ),
        ja=(
            '`level` の項目そのものがないカードがある。`player["level"]` だと `KeyError` になる。\n'
            '7行目：`.get` でレベルを頼み、予備の値 `"no level"` も渡す。\n'
            "「テスト」をクリック。レベルがあればその値、なければ `no level` と出る。空っぽのレベルは空っぽのまま。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Tem ficha sem a gaveta do nível! Com colchete, o Python faz um escândalo! Vamos pedir com educação!",
            en="Some cards don't have a level drawer! With brackets, Python makes a scene! Let's ask politely!",
            ja="レベルの引き出しがないカードがある！かっこだと、Pythonが大さわぎ！ていねいに頼もう！",
        ),
        concept=line(
            pt_br=(
                "`.get(campo, reserva)` procura o campo. Se ele existe, volta o que está lá. Se não existe, volta a "
                "reserva.\n"
                "Sem reserva, volta `None`: é o jeito de o Python dizer que não tem nada ali. Um texto vazio é "
                "diferente: o campo existe, só está em branco."
            ),
            en=(
                "`.get(field, reserve)` looks for the field. If it exists, you get what's in it. If it doesn't, you "
                "get the reserve.\n"
                "Without a reserve you get `None`: Python's way of saying there is nothing there. An empty text is "
                "different: the field exists, it's just blank."
            ),
            ja=(
                "`.get(field, reserve)` は項目（field）を探す。あれば中身が返る。なければ予備（reserve）が返る。\n"
                "予備がないと `None` が返る。「そこには何もない」という意味。空の文字列はちがう。項目はあって、"
                "中が空っぽなだけ。"
            ),
        ),
        example=(
            'snack = {"name": "pie"}\nprint(snack.get("name", "?"))\nprint(snack.get("price", "ask the cook"))\n'
            "# pie\n# ask the cook"
        ),
        controls=line(
            pt_br=(
                "Digitar: escreva o pedaço da linha 7 · Montar com blocos · TESTAR confere 3 grupos de fichas · Dica."
            ),
            en="Type: write the piece on line 7 · Build with blocks · TEST checks 3 groups of cards · Hint.",
            ja="入力する：7行目の続きを書く ・ ブロックで組む ・ 「テスト」で3組のカードを確認 ・ ヒント。",
        ),
        note_id=NOTE_GET,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Aperta TESTAR e olha o escândalo! Depois a gente pede de outro jeito!",
        en="Press TEST and watch the scene it makes! Then we ask in a different way!",
        ja="「テスト」を押して、大さわぎを見て！そのあと、別の頼み方をしよう！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="O `.get` vai até a gaveta e, se não achar, volta com o que você deixou de reserva! Nunca cai!",
            en=(
                "`.get` goes to the drawer and, if it can't find it, comes back "
                "with the reserve you left! It never falls!"
            ),
            ja="`.get` は引き出しを見に行って、なければ予備を持って帰る！ぜったい転ばない！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="`player`, ponto, `get`, parênteses. Dentro: o campo entre aspas, vírgula, a reserva entre aspas.",
            en="`player`, dot, `get`, parentheses. Inside: the field in quotes, a comma, the reserve in quotes.",
            ja="`player`、ドット、`get`、丸かっこ。中は、引用符つきの項目、コンマ、引用符つきの予備。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola da copa!\n`snack.get("price", "ask the cook")`\nTroca `snack` por `player`, `price` por '
                "`level`, e a reserva é `no level`!"
            ),
            en=(
                'Kitchen cheat sheet!\n`snack.get("price", "ask the cook")`\nSwap `snack` for `player`, `price` for '
                "`level`, and the reserve is `no level`!"
            ),
            ja=(
                '給湯室のカンペ！\n`snack.get("price", "ask the cook")`\n`snack` を `player` に、`price` を '
                "`level` に。予備は `no level`！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_LEVEL,
            pt_br="O colchete exige a gaveta! A ficha do Kiko não tem `level`, e sai `KeyError: 'level'`!",
            en="Brackets demand the drawer! Kiko's card has no `level`, and out comes `KeyError: 'level'`!",
            ja="角かっこは「引き出しを出せ！」キコのカードに `level` はない。だから `KeyError: 'level'`！",
        ),
        step(
            LINE_LEVEL,
            pt_br='Troca por `player.get("level")`! Agora não cai, mas quem não tem nível vira `None`!',
            en='Swap it for `player.get("level")`! Now it doesn\'t fall, but whoever has no level becomes `None`!',
            ja='`player.get("level")` に変える！もう転ばない。でも、レベルのない人は `None` になる！',
        ),
        step(
            LINE_LEVEL,
            pt_br='Falta a reserva! Vírgula e `"no level"`, dentro dos parênteses! Aí a pessoa aparece com nome!',
            en='The reserve is missing! A comma and `"no level"`, inside the parentheses! Then they show up properly!',
            ja='予備がまだ！丸かっこの中に、コンマと `"no level"`！これで、ちゃんと名前がつく！',
        ),
    ),
    feedback={
        ERR_NO_LEVEL: line(
            pt_br="`level` ficou sem nada do lado direito! Ele recebe o quê? Pede pra ficha com `.get`!",
            en="`level` has nothing on its right side! What does it get? Ask the card with `.get`!",
            ja="`level` の右側が空っぽ！何を入れるの？`.get` でカードに頼んで！",
        ),
        ERR_BRACKET: line(
            pt_br="Escândalo! `KeyError`! O colchete exige que a gaveta exista, e a ficha do Kiko não tem essa gaveta!",
            en="What a scene! `KeyError`! Brackets demand that the drawer exists, and Kiko's card doesn't have it!",
            ja="大さわぎ！`KeyError`！角かっこは引き出しがないと怒る！キコのカードにはないの！",
        ),
        ERR_LEVEL_PYTHON: line(
            pt_br="Tropeçou na escrita! O campo e a reserva vão entre aspas, com vírgula no meio! Olha o terminal!",
            en="A writing stumble! The field and the reserve go in quotes, with a comma between! Check the terminal!",
            ja="書き方でつまずいた！項目と予備は引用符つき、間にコンマ！ターミナルを見て！",
        ),
        ERR_NO_RESERVE: line(
            pt_br="Não caiu! Mas voltou `None`, a mão vazia do Python! Deixa uma reserva com ele: `no level`!",
            en="It didn't fall! But it came back with `None`, Python's empty hand! Leave a reserve: `no level`!",
            ja="転ばなかった！でも `None`、Pythonの空っぽの手！予備を渡しておこう：`no level`！",
        ),
        ERR_LOST_LEVEL: line(
            pt_br="Quem tinha nível perdeu o nível! Primeiro vem o campo, `level`! A reserva é a segunda!",
            en="The ones who had a level lost it! The field comes first, `level`! The reserve comes second!",
            ja="レベルがある人のレベルが消えた！先に項目の `level`！予備は2番目！",
        ),
        ERR_BLANK_REPLACED: line(
            pt_br=(
                "A Bia entregou um bilhete em branco, e você jogou fora! A gaveta dela existe! Só troca quem não tem!"
            ),
            en="Bia handed in a blank note and you threw it out! Her drawer exists! Only replace the ones without it!",
            ja="ビアの白紙のメモを捨てちゃった！引き出しはあるの！変えるのは、ない人だけ！",
        ),
        ERR_OTHER_RESERVE: line(
            pt_br='Quase! O `.get` funcionou, só a reserva tá diferente! Tem de ser `"no level"`, letra por letra!',
            en='Almost! `.get` worked, only the reserve is different! It must be `"no level"`, letter by letter!',
            ja='おしい！`.get` は動いてる。予備の言葉だけちがう！`"no level"` を1文字ずつ！',
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Ninguém caiu e ninguém sumiu! Educadíssimo! Agora dá pra contar quem chegou sem nível!",
            en="Nobody fell and nobody vanished! So polite! Now we can count who showed up without a level!",
            ja="だれも転ばない、だれも消えない！すごくていねい！これで、レベルのない人を数えられる！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Achou todo mundo! Com mapa ou sem mapa, o baú abriu igual!",
            en="You found everyone! Map or no map, the chest opened just the same!",
            ja="全員見つけた！地図があってもなくても、宝箱は同じように開く！",
        ),
    },
)
