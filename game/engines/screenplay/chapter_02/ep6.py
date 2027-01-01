"""Roteiro do episódio 2.6: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.read_csv.rules import (
    ERR_BLANK,
    ERR_CUT,
    ERR_LETTERS,
    ERR_NO_CSV,
    ERR_OTHER_ROWS,
    ERR_READ_THE_NAME,
    LINE_ROWS,
)
from engines.challenges.read_csv.rules import ERR_PYTHON as ERR_CSV_PYTHON
from engines.challenges.who_came_back.rules import ERR_BLANK as ERR_JSON_BLANK
from engines.challenges.who_came_back.rules import (
    ERR_EVERYONE,
    ERR_NOBODY,
    ERR_ONE_DAY_ONLY,
    ERR_OTHER_PLAYERS,
    ERR_QUOTED,
    ERR_STILL_TEXT,
    ERR_WRONG_LABEL,
    LINE_CAME_BACK,
    LINE_LOAD,
)
from engines.challenges.who_came_back.rules import ERR_PYTHON as ERR_JSON_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_CSV, NOTE_JSON
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.6 A -------------------------------------------------------------------------
READ_CSV = ChallengeLines(
    title=line(pt_br="Rei, o Breve", en="King, the Brief", ja="短命の王さま"),
    prompt=line(
        pt_br=(
            "O `split` da linha 4 corta em toda vírgula. O apelido `Rei, o Breve` tem uma no meio.\n"
            "Linha 4: troque o corte pelo leitor do `csv`, que respeita as aspas.\n"
            "Clique em TESTAR: cada jogador sai com o nome inteiro e o país certo."
        ),
        en=(
            "The `split` on line 4 cuts at every comma. The nickname `Rei, o Breve` has one in the middle.\n"
            "Line 4: swap the cut for the `csv` reader, which respects the quotes.\n"
            "Click TEST: each player comes out with the whole name and the right country."
        ),
        ja=(
            "4行目の `split` は、コンマごとに切る。`Rei, o Breve` という名前には、コンマが入っている。\n"
            "4行目：切るのをやめて、引用符を守る `csv` の読み取り役に変える。\n"
            "「テスト」をクリック。名前が切れず、国も正しく出る。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="A vírgula separa as colunas. O Rei trouxe uma no nome. Cortado, ele mora no país `o Breve`.",
            en="A comma splits the columns. The King has one in his name. Cut, he lives in the country `o Breve`.",
            ja="コンマは列の区切り。でも、王さまの名前にもコンマ。切ると、`o Breve` という国に住んでしまう。",
        ),
        concept=line(
            pt_br=(
                "`csv.reader(arquivo)` lê um arquivo aberto e dá uma lista por linha.\n"
                "O que está entre aspas fica inteiro. `with open(...) as file` abre o arquivo, com o nome `file`, "
                "e fecha no fim."
            ),
            en=(
                "`csv.reader(file)` reads an open file and gives one list per line.\n"
                "Whatever is in quotes stays whole. `with open(...) as file` opens the file, under the name `file`, "
                "and closes it at the end."
            ),
            ja=(
                "`csv.reader(file)` は、開いたファイルを読んで、1行を1つのリストにする。\n"
                "引用符の中は切らない。`with open(...) as file` は、`file` という名前で開いて、"
                "最後に閉じる。"
            ),
        ),
        example=(
            '# pets.csv: "Bob, the cat",3\nimport csv\nwith open("pets.csv") as pets:\n'
            "    for row in csv.reader(pets):\n        print(row[0])\n# Bob, the cat"
        ),
        controls=line(
            pt_br="Digitar: escreva o pedaço da linha 4 · Montar com blocos · TESTAR confere 3 arquivos · Dica.",
            en="Type: write the piece on line 4 · Build with blocks · TEST checks 3 files · Hint.",
            ja="入力する：4行目の続きを書く ・ ブロックで組む ・ 「テスト」で3つのファイルを確認 ・ ヒント。",
        ),
        note_id=NOTE_CSV,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. O Rei vai sair em dois pedaços. As aspas estavam lá para avisar.",
        en="Run it. The King will come out in two pieces. The quotes were there to warn you.",
        ja="実行して。王さまが2つに切れる。引用符が、知らせていたのに。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="A tesoura não enxerga a bolha em volta do Rei! Usa a ferramenta que tem olho!",
            en="The scissors can't see the bubble around the King! Use the tool with an eye!",
            ja="はさみには、王さまを包む泡が見えない！目のついた道具を使おう！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="`csv` já foi importado. Peça o `reader` dele com um ponto. Entre parênteses, o arquivo aberto.",
            en="`csv` is already imported. Ask for its `reader` with a dot. In parentheses, the open file.",
            ja="`csv` はインポート済み。点で `reader` を呼ぶ。丸かっこには、開いたファイル。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=("Cola com buraco!\n`csv.___(file)`\nFalta quem lê! É `read` com um sufixo de gente que trabalha!"),
            en=(
                "Cheat sheet with gaps!\n`csv.___(file)`\n"
                "The gap is whoever reads! It's `read` with the ending of a job!"
            ),
            ja=("穴あきカンペ！\n`csv.___(file)`\n穴に入るのは、読む係！`read` に、「〜する人」のおしりをつけて！"),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_ROWS,
            pt_br="O `split` passa a tesoura em toda vírgula! Até na que está dentro das aspas!",
            en="`split` runs the scissors through every comma! Even the one inside the quotes!",
            ja="`split` は全部のコンマを切る！引用符の中のコンマまで！",
        ),
        step(
            LINE_ROWS,
            pt_br="Apaga tudo e chama o leitor: `csv.reader`! A linha 2 já trouxe o `csv`!",
            en="Erase it all and call the reader: `csv.reader`! Line 2 already brought `csv`!",
            ja="全部消して、`csv.reader` を呼ぶ！`csv` は2行目でもう来てる！",
        ),
        step(
            LINE_ROWS,
            pt_br="Entrega o arquivo que a linha 3 abriu: `csv.reader(file)`! Sem aspas, é o nome dele aqui!",
            en="Hand over the file line 3 opened: `csv.reader(file)`! No quotes, that's its name here!",
            ja="3行目で開いたファイルを渡す：`csv.reader(file)`！引用符なし、それがここでの名前！",
        ),
    ),
    feedback={
        ERR_BLANK: line(
            pt_br="`rows` não recebe nada. Falta quem leia o arquivo.",
            en="`rows` gets nothing. Someone has to read the file.",
            ja="`rows` に何も入っていない。ファイルを読む役がいる。",
        ),
        ERR_CUT: line(
            pt_br="O Rei saiu partido. Cortar na vírgula não vê as aspas. Use o leitor: `csv.reader`.",
            en="The King came out split. Cutting at commas ignores the quotes. Use the reader: `csv.reader`.",
            ja="王さまが切れた。コンマで切ると、引用符を見ない。読み取り役の `csv.reader` を使って。",
        ),
        ERR_READ_THE_NAME: line(
            pt_br="Entre aspas, ele lê as letras do nome do arquivo. O arquivo aberto é `file`, sem aspas.",
            en="In quotes, it reads the letters of the file's name. The open file is `file`, no quotes.",
            ja="引用符をつけると、ファイル名の文字を読む。開いたファイルは `file`。引用符なし。",
        ),
        ERR_NO_CSV: line(
            pt_br="O Python não sabe de quem é esse `reader`. Ele mora no `csv`: `csv.reader`.",
            en="Python doesn't know whose `reader` that is. It lives in `csv`: `csv.reader`.",
            ja="だれの `reader` か、分からない。住んでいるのは `csv` の中。`csv.reader` と書く。",
        ),
        ERR_CSV_PYTHON: line(
            pt_br="O Python parou. Confira `csv`, o ponto, `reader` e o arquivo entre parênteses.",
            en="Python stopped. Check `csv`, the dot, `reader` and the file in parentheses.",
            ja="Pythonが止まった。`csv`、点、`reader`、丸かっこの中のファイルを確認して。",
        ),
        ERR_LETTERS: line(
            pt_br="Assim cada linha é um texto só, e `row[0]` é a primeira letra. Falta separar em colunas.",
            en="This way each line is one text, and `row[0]` is its first letter. It needs columns.",
            ja="これだと1行が1つの文字列。`row[0]` は最初の1文字になる。列に分けて。",
        ),
        ERR_OTHER_ROWS: line(
            pt_br="Os nomes não batem com o arquivo. Quem entrega as linhas certas é `csv.reader`.",
            en="The names don't match the file. `csv.reader` is the one that gives the right rows.",
            ja="名前がファイルと違う。正しい行をくれるのは `csv.reader`。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="O Rei voltou inteiro. Portugal. As aspas sempre estiveram lá. Ninguém tinha perguntado.",
            en="The King is whole again. Portugal. The quotes were always there. Nobody had asked.",
            ja="王さまが元どおり。国はPortugal。引用符は最初からあった。だれも見ていなかっただけ。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Inteiro. Arquivo com vírgula, leitor de CSV. Não inventa tesoura.",
            en="Whole. A file with commas, a CSV reader. Don't invent scissors.",
            ja="切れていない。コンマのファイルには、CSVの読み取り役。はさみは作らない。",
        ),
    },
)

# Desafio 2.6 B -------------------------------------------------------------------------
WHO_CAME_BACK = ChallengeLines(
    title=line(pt_br="Mais de um dia", en="More Than One Day", ja="1日より多く"),
    prompt=line(
        pt_br=(
            "O servidor manda o registro em texto. `days` diz em quantos dias a conta jogou.\n"
            "Linha 3: abra o texto com `json.loads`. Linha 6: deixe passar só quem jogou mais de 1 dia.\n"
            "Clique em TESTAR: sai a lista de quem voltou."
        ),
        en=(
            "The server sends its log as text. `days` says on how many days the account played.\n"
            "Line 3: open the text with `json.loads`. Line 6: let through only those who played more than 1 day.\n"
            "Click TEST: out comes the list of who came back."
        ),
        ja=(
            "サーバーの記録は、文字で届く。`days` は、遊んだ日数。\n"
            "3行目：`json.loads` で文字を開く。6行目：1日より多く遊んだ人だけ通す。\n"
            "「テスト」をクリック。戻ってきた人のリストが出る。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="O registro viaja dobrado, em texto. Aberto, é o que você já conhece: lista de fichas.",
            en="The log travels folded, as text. Once open, it's what you already know: a list of cards.",
            ja="記録は、文字にたたんで送られる。開けば、もう知っている形。カードのリスト。",
        ),
        concept=line(
            pt_br=(
                "`json.loads(texto)` lê o texto e monta as listas e os dicionários.\n"
                'Daí em diante é abrir a gaveta pela etiqueta, como no crachá: `ficha["days"]`.'
            ),
            en=(
                "`json.loads(text)` reads the text and builds the lists and dictionaries.\n"
                'From then on, open the drawer by its label, like the badge: `card["days"]`.'
            ),
            ja=(
                "`json.loads(text)` は文字を読んで、リストと辞書を組み立てる。\n"
                'あとは、名札と同じ。ラベルで引き出しを開ける：`card["days"]`。'
            ),
        ),
        example=(
            'import json\nletter = \'{"cat": "Mia", "age": 3}\'\npet = json.loads(letter)\n'
            'print(pet["age"] > 2)\n# True'
        ),
        controls=line(
            pt_br="Digitar: escreva nas linhas 3 e 6 · Montar com blocos · TESTAR confere 3 registros · Dica.",
            en="Type: write on lines 3 and 6 · Build with blocks · TEST checks 3 logs · Hint.",
            ja="入力する：3行目と6行目 ・ ブロックで組む ・ 「テスト」で3つの記録を確認 ・ ヒント。",
        ),
        note_id=NOTE_JSON,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. Ele vai procurar uma ficha e achar só um colchete. O texto ainda está dobrado.",
        en="Run it. It will look for a card and find only a bracket. The text is still folded.",
        ja="実行して。カードを探して、かっこの文字を見つける。まだ、たたんだまま。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="É um armário dobrado dentro de um envelope! Primeiro abre, depois mexe nas gavetas!",
            en="It's a cabinet folded inside an envelope! Open it first, then go through the drawers!",
            ja="封筒の中に、たたんだ棚！まず開いて、それから引き出し！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br='Linha 3: `json.loads`, com `text` entre parênteses. Linha 6: a gaveta `"days"`, maior que 1.',
            en='Line 3: `json.loads`, with `text` in parentheses. Line 6: the `"days"` drawer, over 1.',
            ja='3行目：`json.loads` の丸かっこに `text`。6行目：カードの `"days"` が1より大きいか。',
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola com buraco!\n`players = json.loads(___)`\n`if player["___"] > 1:`\n'
                "Primeiro o texto dobrado, sem aspas! Depois a gaveta que conta os dias!"
            ),
            en=(
                'Cheat sheet with gaps!\n`players = json.loads(___)`\n`if player["___"] > 1:`\n'
                "First the folded text, no quotes! Then the drawer that counts the days!"
            ),
            ja=(
                '穴あきカンペ！\n`players = json.loads(___)`\n`if player["___"] > 1:`\n'
                "まず、たたまれた文字。引用符なし！次に、日数の引き出し！"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_LOAD,
            pt_br="`text` é tudo letra! O `for` anda por ele de letra em letra e não acha ficha nenhuma!",
            en="`text` is all letters! The `for` walks it letter by letter and finds no card at all!",
            ja="`text` は全部文字！`for` は1文字ずつ進むから、カードが見つからない！",
        ),
        step(
            LINE_LOAD,
            pt_br="Desdobra ele: `json.loads(text)`! Agora `players` é uma lista de fichas de verdade!",
            en="Unfold it: `json.loads(text)`! Now `players` is a real list of cards!",
            ja="開こう：`json.loads(text)`！これで `players` は本物のカードのリスト！",
        ),
        step(
            LINE_CAME_BACK,
            pt_br='Abre a gaveta dos dias e compara: `player["days"] > 1`! Quem veio um dia só não passa!',
            en='Open the days drawer and compare: `player["days"] > 1`! One-day visitors don\'t get through!',
            ja='日数の引き出しを開けて比べる：`player["days"] > 1`！1日だけの人は通れない！',
        ),
    ),
    feedback={
        ERR_JSON_BLANK: line(
            pt_br="Ficou uma linha sem nada. A 3 abre o texto. A 6 faz a pergunta.",
            en="One line is empty. Line 3 opens the text. Line 6 asks the question.",
            ja="空の行がある。3行目は文字を開く。6行目は質問をする。",
        ),
        ERR_STILL_TEXT: line(
            pt_br="Ainda é texto. O `for` está andando por letras. Abra com `json.loads` na linha 3.",
            en="It's still text. The `for` is walking over letters. Open it with `json.loads` on line 3.",
            ja="まだ文字のまま。`for` が1文字ずつ進んでいる。3行目で `json.loads` を使って。",
        ),
        ERR_QUOTED: line(
            pt_br="Com aspas, ele tenta abrir a palavra, não o registro. `text` é o nome da variável. Sem aspas.",
            en="In quotes, it tries to open the word, not the log. `text` is the variable's name. No quotes.",
            ja="引用符をつけると、記録ではなく言葉を開こうとする。`text` は変数の名前。引用符なし。",
        ),
        ERR_WRONG_LABEL: line(
            pt_br='Não existe gaveta com essa etiqueta. Leia o texto da linha 2: é `"days"`, com s.',
            en='There is no drawer with that label. Read the text on line 2: it\'s `"days"`, with an s.',
            ja='そのラベルの引き出しはない。2行目を見て。`"days"`、最後に s がつく。',
        ),
        ERR_JSON_PYTHON: line(
            pt_br='O Python parou. Linha 3: `json.loads(text)`. Linha 6: a gaveta abre com `["days"]`.',
            en='Python stopped. Line 3: `json.loads(text)`. Line 6: drawers open with brackets and quotes, `["days"]`.',
            ja='Pythonが止まった。3行目は `json.loads(text)`。6行目の引き出しは `["days"]` で開ける。',
        ),
        ERR_EVERYONE: line(
            pt_br="Passou todo mundo, até quem veio um dia só. Pergunte pelos dias: mais de 1.",
            en="Everyone got through, even one-day visitors. Ask about the days: more than 1.",
            ja="全員通った。1日だけの人まで。日数を聞いて。1より多いか。",
        ),
        ERR_ONE_DAY_ONLY: line(
            pt_br="Essa é a lista de quem não voltou. Útil. Mas é a outra pergunta.",
            en="That's the list of who didn't come back. Useful. But it's the other question.",
            ja="それは、戻らなかった人のリスト。役には立つ。でも、別の質問。",
        ),
        ERR_NOBODY: line(
            pt_br="Ninguém passou, e a conta 7 jogou dois dias. O corte está alto demais. É mais de 1.",
            en="Nobody got through, and account 7 played two days. The bar is too high. It's more than 1.",
            ja="だれも通らない。アカウント7は2日遊んでいる。条件が高すぎる。1より多ければいい。",
        ),
        ERR_OTHER_PLAYERS: line(
            pt_br="A lista não bate com o registro. A pergunta é uma só: `days` é maior que 1?",
            en="The list doesn't match the log. There is only one question: is `days` greater than 1?",
            ja="リストが記録と合わない。質問は1つだけ。`days` は1より大きいか。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="A conta 7 passou. A de um dia só, não. Corte certo.",
            en="Account 7 got through. The one-day one didn't. Right cut.",
            ja="アカウント7は通った。1日だけのは通らない。正しい線引き。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Abriu, olhou a gaveta, separou. O resto do JSON é isso de novo.",
            en="You opened it, checked the drawer, sorted them. The rest of JSON is that again.",
            ja="開いて、引き出しを見て、分けた。JSONは、あとはその繰り返し。",
        ),
    },
)
