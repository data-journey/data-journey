"""What the terminal says when the player's Python stops: one friendly sentence per `ErrorKind`.

No speaker: the mentor's reaction to a mistake belongs to each challenge. `{detail}` is the piece of code to blame.
"""

from engines.core.contracts import LocalizedText, resolve_localized
from engines.python_runner.errors import ErrorKind, RunError
from engines.screenplay.lines import line

PYTHON_ERROR_LINES: dict[ErrorKind, LocalizedText] = {
    ErrorKind.SYNTAX: line(
        pt_br="O Python não conseguiu ler esta linha. Confira se falta ou sobra algum sinal.",
        en="Python could not read this line. Check for a missing or extra symbol.",
        ja="Pythonがこの行を読めなかったよ。記号が足りないか、多すぎないか確かめよう。",
    ),
    ErrorKind.SYNTAX_QUOTE: line(
        pt_br="Um texto abriu aspas e não fechou.",
        en="A text opened its quotes and never closed them.",
        ja="文字列の引用符が閉じていないよ。",
    ),
    ErrorKind.SYNTAX_BRACKET: line(
        pt_br="Um parêntese, colchete ou chave está sem par.",
        en="A parenthesis, bracket or brace has no partner.",
        ja="かっこの数が合っていないよ。",
    ),
    ErrorKind.SYNTAX_COLON: line(
        pt_br="Faltaram os dois-pontos (:) no fim da linha.",
        en="The colon (:) at the end of the line is missing.",
        ja="行の終わりにコロン（:）が足りないよ。",
    ),
    ErrorKind.SYNTAX_INDENT: line(
        pt_br="O recuo desta linha não combina com a linha de cima.",
        en="This line's indentation does not match the line above.",
        ja="この行の字下げが上の行と合っていないよ。",
    ),
    ErrorKind.NAME: line(
        pt_br="O Python não conhece o nome {detail}. Ele foi criado antes? Se for um texto, faltaram as aspas.",
        en="Python does not know the name {detail}. Was it created before? If it is a text, the quotes are missing.",
        ja="Pythonは {detail} という名前を知らないよ。先に作った？文字列なら引用符が必要だよ。",
    ),
    ErrorKind.LOCAL_NAME: line(
        pt_br="A função usou uma variável antes de guardar algo nela. Guarde um valor primeiro, dentro da função.",
        en="The function used a variable before storing anything in it. Store a value first, inside the function.",
        ja="関数の中で、まだ何もしまっていない変数を使ったよ。先に関数の中で値をしまおう。",
    ),
    ErrorKind.TYPE: line(
        pt_br="Esta conta mistura tipos que não combinam, como texto e número.",
        en="This line mixes types that do not go together, such as text and number.",
        ja="文字列と数字のように、合わない型を混ぜているよ。",
    ),
    ErrorKind.VALUE: line(
        pt_br="O tipo está certo, mas o valor não serve para esta operação.",
        en="The type is right, but this operation cannot use that value.",
        ja="型は合っているけど、この値は使えないよ。",
    ),
    ErrorKind.INDEX: line(
        pt_br="Você pediu uma posição que a lista não tem. A contagem começa no zero.",
        en="You asked for a position the list does not have. Counting starts at zero.",
        ja="リストにない位置を指定したよ。番号は0から始まるよ。",
    ),
    ErrorKind.KEY: line(
        pt_br="O dicionário não tem a chave {detail}.",
        en="The dictionary has no key {detail}.",
        ja="辞書に {detail} というキーがないよ。",
    ),
    ErrorKind.ATTRIBUTE: line(
        pt_br="Este valor não tem {detail} dentro dele.",
        en="This value has no {detail} inside it.",
        ja="この値の中に {detail} はないよ。",
    ),
    ErrorKind.IMPORT_NAME: line(
        pt_br="Não deu para importar: {detail}. Confira o nome do arquivo e o da função.",
        en="Could not import this: {detail}. Check the name of the file and of the function.",
        ja="インポートできなかったよ：{detail}。ファイルと関数の名前を確かめよう。",
    ),
    ErrorKind.ZERO_DIVISION: line(
        pt_br="Não dá para dividir por zero.",
        en="You cannot divide by zero.",
        ja="0で割ることはできないよ。",
    ),
    ErrorKind.ASSERTION: line(
        pt_br="O teste esperava outra resposta.",
        en="The test expected another answer.",
        ja="テストは別の答えを期待していたよ。",
    ),
    ErrorKind.RAISED: line(
        pt_br="O raise parou o programa: {detail}",
        en="raise stopped the program: {detail}",
        ja="raise がプログラムを止めたよ：{detail}",
    ),
    ErrorKind.ARGUMENTS: line(
        pt_br="Os parênteses entregaram coisa demais ou de menos para quem foi chamado.",
        en="The parentheses handed over too much or too little to what was called.",
        ja="丸かっこで渡したものと、受け取る側がほしいものの数が合わないよ。",
    ),
    ErrorKind.NOT_YET: line(
        pt_br="Este notebook ainda não entende: {detail}. Confira se escreveu certo.",
        en="This notebook does not understand this yet: {detail}. Check the spelling.",
        ja="このノートはまだ {detail} がわからないよ。つづりを確かめよう。",
    ),
    ErrorKind.NOT_ALLOWED: line(
        pt_br="Este comando não pode ser usado aqui: {detail}.",
        en="This command cannot be used here: {detail}.",
        ja="このコマンドはここでは使えないよ：{detail}",
    ),
    ErrorKind.ENDLESS: line(
        pt_br="Este código não ia parar nunca. O notebook parou por você.",
        en="This code was never going to stop. The notebook stopped it for you.",
        ja="このコードは終わらないところだったよ。ノートが代わりに止めたよ。",
    ),
    ErrorKind.SLOW: line(
        pt_br="Este código demorou demais. O notebook parou por você.",
        en="This code took too long. The notebook stopped it for you.",
        ja="このコードは時間がかかりすぎたよ。ノートが代わりに止めたよ。",
    ),
    ErrorKind.TOO_BIG: line(
        pt_br="O resultado ficou grande demais para este notebook.",
        en="The result got too big for this notebook.",
        ja="結果が大きすぎて、このノートには入らないよ。",
    ),
    ErrorKind.OTHER: line(
        pt_br="Algo deu errado nesta linha.",
        en="Something went wrong on this line.",
        ja="この行で問題が起きたよ。",
    ),
}


# The name Python itself prints, so the player learns to recognise it. Guards of the notebook have none,
# and an error raised on purpose already carries its own.
PYTHON_ERROR_NAMES: dict[ErrorKind, str] = {
    ErrorKind.SYNTAX: "SyntaxError",
    ErrorKind.SYNTAX_QUOTE: "SyntaxError",
    ErrorKind.SYNTAX_BRACKET: "SyntaxError",
    ErrorKind.SYNTAX_COLON: "SyntaxError",
    ErrorKind.SYNTAX_INDENT: "IndentationError",
    ErrorKind.NAME: "NameError",
    ErrorKind.LOCAL_NAME: "UnboundLocalError",
    ErrorKind.TYPE: "TypeError",
    ErrorKind.ARGUMENTS: "TypeError",
    ErrorKind.VALUE: "ValueError",
    ErrorKind.INDEX: "IndexError",
    ErrorKind.KEY: "KeyError",
    ErrorKind.ATTRIBUTE: "AttributeError",
    ErrorKind.IMPORT_NAME: "ImportError",
    ErrorKind.ZERO_DIVISION: "ZeroDivisionError",
    ErrorKind.ASSERTION: "AssertionError",
}
NAME_SEPARATOR = " · "


def describe_error(error: RunError, language: str | None) -> str:
    """Python's name for the error and its friendly sentence in the active language, without the line number."""
    sentence = resolve_localized(PYTHON_ERROR_LINES[error.kind], language).format(detail=error.detail)
    name = PYTHON_ERROR_NAMES.get(error.kind)
    return f"{name}{NAME_SEPARATOR}{sentence}" if name else sentence
