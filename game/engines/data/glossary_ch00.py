"""Chapter 0 Notebook notes and their Manga Guide slides (IF/ELSE, `for` + accumulator, testing).

Pure data: the types live in `engines.data.glossary_model`, the catalog in `engines.data.glossary`.
Code-style tokens stay in plain English in every language (AGENTS.md / GAP-B5).
"""

from engines.core.mentors import (
    EXPR_EXPLAINING,
    EXPR_PANIC,
    EXPR_SMUG,
    MENTOR_LIA,
    MENTOR_YARA,
)
from engines.data.glossary_model import (
    NOTE_ALGO_IF_ELSE,
    NOTE_LOOP_ACCUMULATOR,
    NOTE_TESTING,
    GlossaryEntry,
    MangaPanelSlide,
)
from engines.screenplay.lines import line

CH00_ALGO_ENTRY = GlossaryEntry(
    note_id=NOTE_ALGO_IF_ELSE,
    arc=0,
    title=line(
        pt_br="Algoritmos: Entrada → IF / ELSE → Saída",
        en="Algorithms: Input → IF / ELSE → Output",
        ja="アルゴリズム：入力 → IF / ELSE → 出力",
    ),
    summary=line(
        pt_br=(
            "Um algoritmo é uma sequência exata de regras executadas de cima para baixo. No Filtro de Mochila, cada "
            "item entra com sua etiqueta rarity, passa pelas condições `if` / `elif` / `else` (a primeira verdadeira "
            "vence!) e sai com a ação LOCK_SSR, KEEP ou SELL."
        ),
        en=(
            "An algorithm is an exact sequence of rules executed top-to-bottom. In the Backpack Filter, each item "
            "enters with its rarity label, passes through `if` / `elif` / `else` checks (first match wins!), and exits "
            "with LOCK_SSR, KEEP, or SELL."
        ),
        ja=(
            "アルゴリズムとは、上から下へ順番に実行される明確なルールの列です。バックパックフィルターでは、"
            "各アイテムの rarity を `if` / `elif` / `else` で判定し（最初に一致した条件が優先）、LOCK_SSR・KEEP・SELL "
            "のいずれかを出力します。"
        ),
    ),
    key_syntax=(
        "if <priority_condition>:\n    return <action>\n"
        "elif <next_condition>:\n    return <action>\n"
        "else:\n    return <default_action>"
    ),
    slides=(
        MangaPanelSlide(
            image_tag="manga ch00_p1_input",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O que é um Algoritmo?",
                en="What Is an Algorithm?",
                ja="アルゴリズムって何？",
            ),
            caption=line(
                pt_br=(
                    "Pensa numa receita de poção no RPG! O computador não 'adivinha' sua intenção — ele só pega a "
                    "Entrada (item), aplica as Regras e devolve a Saída (ação)."
                ),
                en=(
                    "Think of an RPG potion recipe! Computers don't 'guess' what you meant — they take an Input "
                    "(item), run your Rules, and return an Output (action)."
                ),
                ja=(
                    "RPGのポーションレシピと同じ！コンピュータは気持ちを察してくれないから、入力（アイテム）→ ルール "
                    "→ 出力（アクション）をきっちり渡すんだよ！"
                ),
            ),
            alt=line(
                pt_br=(
                    "Quadrinho em três partes: uma mochila cheia de itens entra numa máquina de engrenagens, que "
                    "separa tudo em três saídas: um cofre trancado com a espada dourada, uma mochila com escudo "
                    "e arco, e um saco de moedas."
                ),
                en=(
                    "Three-part comic: a backpack full of items goes into a machine of gears, which sorts "
                    "everything into three exits: a locked safe with the golden sword, a backpack with the "
                    "shield and bow, and a bag of coins."
                ),
                ja=(
                    "3コマの図。アイテムがいっぱいのバッグが歯車の機械に入り、3つの出口に分かれる。"
                    "金の剣は鍵のかかった金庫、"
                    "盾と弓はバッグ、残りはコインの袋へ。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p2_if_else",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="A Encruzilhada do IF / ELSE",
                en="The IF / ELSE Crossroads",
                ja="IF / ELSE の分岐点",
            ),
            caption=line(
                pt_br=(
                    'A etiqueta rarity diz a raridade: "C" comum, "R" raro, "SR" super raro, "SSR" lendário. '
                    'O `if` ("se") testa uma condição. Deu falso? Desce pro `elif` ("senão, se") ou `else` ("senão").'
                ),
                en=(
                    'The rarity tag: "C" common, "R" rare, "SR" super rare, "SSR" legendary. `if` checks a '
                    'condition. False? Drop to `elif` ("else, if") or `else` ("everything else").'
                ),
                ja=(
                    'rarity はレア度よ。"C" は普通、"R" はレア、"SR" はスーパーレア、"SSR" は伝説級。'
                    "`if`（もし）が条件を判定し、違えば `elif`（そうでなくて、もし）か `else`（それ以外）に進むの。"
                ),
            ),
            alt=line(
                pt_br=(
                    "Um gato de óculos escuros examina com uma lupa a etiqueta de estrela da espada dourada, "
                    "numa encruzilhada de três caminhos: o dourado leva ao cofre, o azul leva escudo e arco à "
                    "mochila, e o de pedra leva o graveto e o slime às moedas."
                ),
                en=(
                    "A cat in sunglasses checks the star tag on the golden sword with a magnifying glass, at a "
                    "crossroads with three paths: the golden one leads to the safe, the blue one takes the "
                    "shield and bow to the backpack, and the stone one takes the stick and the slime to the "
                    "coins."
                ),
                ja=(
                    "サングラスのネコが、虫めがねで金の剣の星のタグを調べている。道は3つに分かれ、金の道は金庫へ、"
                    "青い道は盾と弓をバッグへ、"
                    "石の道は棒とスライムをコインへ運ぶ。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p3_order",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="A Pegadinha da Ordem!",
                en="The Rule-Order Trap!",
                ja="順番の落とし穴！",
            ),
            caption=line(
                pt_br=(
                    "História real: um dia eu coloquei o `else` antes de checar o SSR e quase apaguei a espada "
                    "lendária do CEO! A primeira regra que bater vence; o `else` fica sempre no final."
                ),
                en=(
                    "True story — I once put `else` before checking SSR and almost deleted the CEO's "
                    "legendary sword! First matching rule wins, so `else` always goes last."
                ),
                ja=(
                    "実話なんだけど、昔 `else` をSSRのチェックより先に置いて社長の伝説の剣を消しそうになったの！"
                    "最初に一致したルールが勝つから、`else` は必ず一番下に置こうね！"
                ),
            ),
            alt=line(
                pt_br=(
                    "Dois quadros. No errado, marcado com X vermelho, todos os itens caem juntos num triturador, "
                    "até a espada dourada, e o gato pula em desespero. No certo, com sinal verde, a máquina "
                    "guarda a espada no cofre primeiro e só o graveto e o slime viram moedas."
                ),
                en=(
                    "Two panels. In the wrong one, marked with a red X, every item falls into a shredder "
                    "together, even the golden sword, and the cat leaps in despair. In the right one, with a "
                    "green check, the machine puts the sword in the safe first and only the stick and the slime "
                    "become coins."
                ),
                ja=(
                    "2コマの比較。赤いバツのコマでは、金の剣まで全部がシュレッダーに落ち、ネコがあわてて飛びつく。"
                    "緑のチェックのコマでは、"
                    "機械がまず剣を金庫に入れ、棒とスライムだけがコインになる。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p4_spec",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="Contrato do Teste da PixelNeko",
                en="PixelNeko Test Contract",
                ja="PixelNeko テスト仕様",
            ),
            caption=line(
                pt_br=(
                    'Regras finais: "SSR" recebe "LOCK_SSR" (trancar), "R" e "SR" recebem "KEEP" (guardar), e o '
                    'resto (`else`) recebe "SELL" (vender). Sem desculpas. Abre o notebook.'
                ),
                en=(
                    'Final contract — "SSR" gets "LOCK_SSR", "R" and "SR" get "KEEP", and everything else '
                    '(`else`) gets "SELL". No excuses. Open the laptop.'
                ),
                ja=(
                    '最終仕様よ。"SSR" は "LOCK_SSR"（ロック）、"R" と "SR" は "KEEP"（残す）、それ以外（`else`）は '
                    '"SELL"（売る）。言い訳はなし。ノートPCを開きなさい。'
                ),
            ),
            alt=line(
                pt_br=(
                    "Quadro com três faixas, apresentado por um gato com prancheta: a espada dourada vai para um "
                    "escudo com cadeado, o escudo azul e o arco vão para a mochila, e o graveto e o slime vão "
                    "para o saco de moedas."
                ),
                en=(
                    "Chart with three rows, presented by a cat with a clipboard: the golden sword goes to a "
                    "shield with a padlock, the blue shield and the bow go to the backpack, and the stick and "
                    "the slime go to the bag of coins."
                ),
                ja=(
                    "クリップボードを持ったネコが紹介する3段の表。金の剣は南京錠つきの盾へ、青い盾と弓はバッグへ、"
                    "棒とスライムはコインの袋へ。"
                ),
            ),
        ),
    ),
)

CH00_LOOP_ENTRY = GlossaryEntry(
    note_id=NOTE_LOOP_ACCUMULATOR,
    arc=0,
    title=line(
        pt_br="Laço `for` + acumulador",
        en="`for` loop + accumulator",
        ja="`for` ループ + 累積変数",
    ),
    summary=line(
        pt_br=(
            "O `for item in items:` repete o bloco de dentro uma vez para cada item. Para somar, um acumulador guarda "
            "o placar: `score += coin` junta mais um valor ao que já tinha. "
            "Um `if` dentro do laço decide quem entra na soma."
        ),
        en=(
            "`for item in items:` repeats the block inside it once for every item. To add things up, an accumulator "
            "keeps the score: `score += coin` adds one more value to what was there. "
            "An `if` inside the loop decides who counts."
        ),
        ja=(
            "`for item in items:` は中のブロックをアイテムごとに1回ずつ繰り返す。合計するときは、累積変数がスコアを"
            "覚えておく：`score += coin` で今までの値に1つ足す。"
            "ループの中の `if` が、誰を合計に入れるかを決める。"
        ),
    ),
    key_syntax=("score = 0\nfor coin in coins:\n    if <condition>:\n        score += coin\nreturn score"),
    slides=(
        MangaPanelSlide(
            image_tag="manga ch00_p5_loop",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Uma conta, 200 mil mochilas",
                en="One sum, 200,000 backpacks",
                ja="計算は1回、バッグは20万個",
            ),
            caption=line(
                pt_br=(
                    "`for bag in bags:` quer dizer 'para cada mochila da fila'. O que tá recuado embaixo dele roda "
                    "de novo, mochila por mochila!"
                ),
                en=(
                    "`for bag in bags:` means 'for each backpack in line'. Whatever is indented under it runs "
                    "again, backpack by backpack!"
                ),
                ja=(
                    "`for bag in bags:` は「並んだバッグ1つずつに」って意味。下で字下げされた行が、"
                    "バッグごとにもう一度動くよ！"
                ),
            ),
            alt=line(
                pt_br=(
                    "Dois quadros. No primeiro, um gato aperta um botão azul com setas em círculo. No segundo, "
                    "uma fila de mochilas passa por uma esteira, e a mesma máquina tira moedas de cada uma."
                ),
                en=(
                    "Two panels. In the first, a cat presses a blue button with circling arrows. In the second, "
                    "a line of backpacks rides a conveyor belt, and the same machine takes coins out of each one."
                ),
                ja=(
                    "2コマ。1コマ目ではネコが、ぐるぐる矢印の青いボタンを押す。"
                    "2コマ目ではバッグの列がベルトコンベアを流れ、"
                    "同じ機械が1つずつコインを取り出す。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p6_accumulator",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="O placar: o acumulador",
                en="The scoreboard: the accumulator",
                ja="スコアボード：累積変数",
            ),
            caption=line(
                pt_br=(
                    "Uma variável guarda o placar: `score = 0` antes de começar. `score += coin` quer dizer 'soma "
                    "`coin` ao que já tinha'. Rastro: 0 → 10 → 35."
                ),
                en=(
                    "A variable keeps the score: `score = 0` before it starts. `score += coin` means 'add `coin` to "
                    "what was there'. Trace: 0 → 10 → 35."
                ),
                ja=(
                    "変数がスコアを覚えておく。始める前に `score = 0`。`score += coin` は「今までの分に "
                    "`coin` を足す」。流れ：0 → 10 → 35。"
                ),
            ),
            alt=line(
                pt_br=(
                    "Três quadros com um placar. Placar em 0: o gato segura um pote vazio. Placar em 10: o "
                    "graveto vira moedas dentro do pote. Placar em 35: o slime soma mais moedas às que já "
                    "estavam lá, e o gato comemora."
                ),
                en=(
                    "Three panels with a scoreboard. At 0, the cat holds an empty jar. At 10, the stick turns "
                    "into coins inside the jar. At 35, the slime adds more coins to the ones already there, and "
                    "the cat celebrates."
                ),
                ja=(
                    "スコアボードつきの3コマ。0では、ネコが空のびんを持つ。10では、棒がコインになってびんに入る。"
                    "35では、"
                    "スライムの分のコインがさらに加わり、ネコが大喜び。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p7_loop_trap",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="A pegadinha do auto-battle!",
                en="The auto-battle trap!",
                ja="オートバトルの落とし穴！",
            ),
            caption=line(
                pt_br=(
                    "Tudo que tá dentro do `for` acontece de novo em cada round. Pergunta sempre: isso é pra repetir "
                    "ou é uma vez só? E o `return` encerra a função na hora, mesmo no meio da luta!"
                ),
                en=(
                    "Everything inside the `for` happens again every round. Always ask: should this repeat, or happen "
                    "just once? And `return` ends the function on the spot, even mid-fight!"
                ),
                ja=(
                    "`for` の中のことは毎ラウンドくり返される。「これは毎回？それとも1回だけ？」っていつも考えて！"
                    "それと `return` は、戦闘の途中でもその場で関数を終わらせるよ！"
                ),
            ),
            alt=line(
                pt_br=(
                    "Dois erros, os dois marcados com X vermelho. No primeiro, uma roda gira, derrama o pote de "
                    "moedas a cada volta e o placar mostra 0. No segundo, o gato sai pela porta com poucas "
                    "moedas e deixa os outros itens esperando atrás da grade."
                ),
                en=(
                    "Two mistakes, both marked with a red X. In the first, a wheel turns and spills the jar of "
                    "coins on every lap, and the scoreboard shows 0. In the second, the cat leaves through the "
                    "door with a few coins while the other items wait behind the bars."
                ),
                ja=(
                    "赤いバツのついた2つの失敗例。1つ目は、車輪が回るたびにびんのコインがこぼれ、スコアは0のまま。"
                    "2つ目は、"
                    "ネコが少しのコインだけ持ってドアから出てしまい、残りのアイテムは柵の向こうで待っている。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p8_filter_sum",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="O porteiro",
                en="The doorkeeper",
                ja="門番",
            ),
            caption=line(
                pt_br=(
                    'Um `if` dentro do `for` decide quem entra na soma. `==` é "igual a", `!=` é "diferente de". '
                    "Quem entra? Tá no pedido. Abre o notebook."
                ),
                en=(
                    'An `if` inside the `for` decides who gets into the sum. `==` means "equal to", `!=` means '
                    '"different from". Who gets in? Read the request. Open the notebook.'
                ),
                ja=(
                    "`for` の中の `if` が、誰を合計に入れるかを決める。`==` は「等しい」、`!=` は「等しくない」。"
                    "誰を入れるかは依頼に書いてある。ノートPCを開いて。"
                ),
            ),
            alt=line(
                pt_br=(
                    "Uma esteira leva espada, arco, escudo, graveto e slime até um gato porteiro. Ele levanta a "
                    "cancela só para o graveto e o slime, que seguem até os potes de ouro."
                ),
                en=(
                    "A conveyor belt carries the sword, bow, shield, stick and slime to a cat working the gate. "
                    "It raises the bar only for the stick and the slime, which move on to the pots of gold."
                ),
                ja=(
                    "ベルトコンベアが剣、弓、盾、棒、スライムを門番のネコのところへ運ぶ。"
                    "ネコがバーを上げて通すのは棒とスライムだけで、"
                    "その先には金貨のつぼがある。"
                ),
            ),
        ),
    ),
)

CH00_TESTING_ENTRY = GlossaryEntry(
    note_id=NOTE_TESTING,
    arc=0,
    title=line(
        pt_br="Testes e depuração",
        en="Testing and debugging",
        ja="テストとデバッグ",
    ),
    summary=line(
        pt_br=(
            "Um teste é uma entrada conhecida mais o resultado esperado. Um verde sozinho não prova nada: teste "
            "casos diferentes (cheia, sem SSR, vazia). Cada ✗ é uma pista: compare Esperado e Obtido, mude só a "
            "linha culpada e rode tudo de novo. No Cap. 1, o `assert` compara sozinho: se for verdade, fica quieto; "
            "se não for, para o programa com `AssertionError`."
        ),
        en=(
            "A test is a known input plus the expected result. One green alone proves nothing: test different cases "
            "(full, no SSR, empty). Every ✗ is a clue: compare Expected and Got, change only the guilty line and run "
            "everything again. In Ch. 1, `assert` compares for you: if it's true, it stays quiet; if not, it stops "
            "the program with `AssertionError`."
        ),
        ja=(
            "テストとは、決まった入力と期待する結果のセット。緑が1つだけでは何も証明できないから、"
            "別のケース（全部・SSRなし・空）も試す。✗ はヒント。期待値と実際の値を比べて、犯人の行だけ直し、"
            "全部もう一度実行する。第1章の `assert` は自分で比べてくれる。正しければ静かなまま、"
            "ちがえば `AssertionError` でプログラムが止まる。"
        ),
    ),
    key_syntax=(
        "double(2)   # expected 4, got 4   -> PASS\n"
        "double(0)   # expected 0, got 0   -> PASS\n"
        "double(-1)  # expected -2, got 2  -> FAIL\n\n"
        "price = 3 + 5\n"
        "assert price == 8   # True: silent. False: AssertionError"
    ),
    slides=(
        MangaPanelSlide(
            image_tag="manga ch00_p9_test_case",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br='"Funcionou na minha máquina"',
                en='"It worked on my machine"',
                ja="「私のPCでは動いた」",
            ),
            caption=line(
                pt_br="Um teste é a entrada conhecida mais o resultado esperado. Se o obtido bater, ✓.",
                en="A test is a known input plus the expected result. If what you get matches, ✓.",
                ja="テストとは、決まった入力と期待する結果。実際の値が一致したら ✓。",
            ),
            alt=line(
                pt_br=(
                    "Três quadros. A mochila entra numa máquina. Uma balança compara a estrela dourada que saiu "
                    "com o molde azul da estrela esperada. As duas se equilibram, e o gato faz joinha ao lado de "
                    "um sinal verde."
                ),
                en=(
                    "Three panels. The backpack goes into a machine. A scale compares the golden star that came "
                    "out with the blue outline of the expected star. They balance, and the cat gives a thumbs up "
                    "next to a green check."
                ),
                ja=(
                    "3コマ。バッグが機械に入る。天びんが、出てきた金の星と、期待する青い星の型を比べる。"
                    "つり合ったので、"
                    "ネコが緑のチェックの横で親指を立てる。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p10_edge_cases",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading=line(
                pt_br="Um verde não prova nada!",
                en="One green proves nothing!",
                ja="緑1つじゃ何も証明できない！",
            ),
            caption=line(
                pt_br=(
                    "Tem que testar casos diferentes (cheia, sem SSR, vazia), porque cada bug só aparece em alguns."
                ),
                en=("You have to test different cases (full, no SSR, empty), because each bug only shows up in some."),
                ja="別のケース（全部・SSRなし・空）も試さなきゃ。バグは一部のケースでしか出てこないから。",
            ),
            alt=line(
                pt_br=(
                    "Três mochilas de teste. A cheia tem sinal verde. A que veio sem a espada dourada tem X "
                    "vermelho: um inseto mecânico dispara o alarme e o gato se assusta. A vazia, virada de "
                    "cabeça para baixo, tem sinal verde."
                ),
                en=(
                    "Three test backpacks. The full one has a green check. The one without the golden sword has "
                    "a red X: a mechanical bug sets off the alarm and startles the cat. The empty one, turned "
                    "upside down, has a green check."
                ),
                ja=(
                    "テスト用のバッグが3つ。中身が全部あるバッグは緑のチェック。金の剣がないバッグは赤いバツで、"
                    "機械の虫が警報を鳴らし、"
                    "ネコがびっくり。さかさまにした空のバッグは緑のチェック。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p11_read_failure",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Leia o ✗ como pista",
                en="Read the ✗ as a clue",
                ja="✗ はヒントとして読む",
            ),
            caption=line(
                pt_br=(
                    "Compara o Esperado com o Obtido. Veio a mais? Alguém entrou sem poder. Veio a menos? Alguém ficou "
                    "de fora, ou a função parou antes da hora."
                ),
                en=(
                    "Compare Expected with Got. Too much? Something got in that shouldn't. Too little? Something was "
                    "left out, or the function stopped early."
                ),
                ja=(
                    "期待と結果を比べる。多すぎる？入れちゃいけないものが入ってる。少なすぎる？"
                    "何かが漏れたか、関数が早く終わったのよ。"
                ),
            ),
            alt=line(
                pt_br=(
                    "Dois quadros. No primeiro, um gato detetive segue com a lupa o rastro que sai de um cartão "
                    "com X e chega a uma engrenagem quebrada. No segundo, ele aponta duas pistas: um arco "
                    "riscado e alguém saindo por uma porta no meio de um ciclo."
                ),
                en=(
                    "Two panels. In the first, a detective cat follows with a magnifying glass the trail from a "
                    "card marked X to a broken gear. In the second, it points at two clues: a crossed-out bow "
                    "and someone leaving through a door in the middle of a cycle."
                ),
                ja=(
                    "2コマ。1コマ目では、探偵ネコが虫めがねで、バツのついたカードからこわれた歯車までの跡をたどる。"
                    "2コマ目では、"
                    "2つの手がかりを指さす。線で消された弓と、くり返しの途中でドアから出ていく人。"
                ),
            ),
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p12_minimal_fix",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading=line(
                pt_br="Conserta o mínimo",
                en="Fix the minimum",
                ja="直すのは最小限",
            ),
            caption=line(
                pt_br="Muda só a linha culpada e roda tudo de novo. 6 verdes = pronto.",
                en="Change only the guilty line and run everything again. 6 greens = done.",
                ja="犯人の行だけ直して、全部もう一度実行。緑が6つで完成。",
            ),
            alt=line(
                pt_br=(
                    "Dois quadros. No primeiro, o gato troca com uma chave só a engrenagem vermelha da máquina; "
                    "o resto fica como estava. No segundo, seis luzes verdes acendem no painel, e ele comemora "
                    "com confete."
                ),
                en=(
                    "Two panels. In the first, the cat uses a wrench to replace only the machine's red gear; "
                    "everything else stays as it was. In the second, six green lights turn on across the panel, "
                    "and it celebrates with confetti."
                ),
                ja=(
                    "2コマ。1コマ目では、ネコがレンチで機械の赤い歯車だけを交換し、ほかはそのまま。2コマ目では、"
                    "パネルの緑のランプが6つともり、紙ふぶきの中で大喜び。"
                ),
            ),
        ),
    ),
)

CH00_ENTRIES = (CH00_ALGO_ENTRY, CH00_LOOP_ENTRY, CH00_TESTING_ENTRY)
