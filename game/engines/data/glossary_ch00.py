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
            "item entra com sua etiqueta rarity, passa pelas condições IF / ELIF / ELSE (a primeira verdadeira "
            "vence!) e sai com a ação LOCK_SSR, KEEP ou SELL."
        ),
        en=(
            "An algorithm is an exact sequence of rules executed top-to-bottom. In the Backpack Filter, each item "
            "enters with its rarity label, passes through IF / ELIF / ELSE checks (first match wins!), and exits "
            "with LOCK_SSR, KEEP, or SELL."
        ),
        ja=(
            "アルゴリズムとは、上から下へ順番に実行される明確なルールの列です。バックパックフィルターでは、"
            "各アイテムの rarity を IF / ELIF / ELSE で判定し（最初に一致した条件が優先）、LOCK_SSR・KEEP・SELL "
            "のいずれかを出力します。"
        ),
    ),
    key_syntax=(
        "IF <priority_condition> -> <action>\n"
        "ELIF <next_condition>   -> <action>\n"
        "ELSE                    -> <default_action>"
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
                    "Cada item chega com a etiqueta rarity: \"C\", \"R\", \"SR\" ou \"SSR\". O IF testa uma "
                    "condição; se der falso, o fluxo desce para o próximo ELIF ou ELSE."
                ),
                en=(
                    "Every item carries a rarity tag: \"C\", \"R\", \"SR\", or \"SSR\". IF checks a condition; if it "
                    "is false, execution falls through to the next ELIF or ELSE."
                ),
                ja=(
                    "各アイテムには rarity（\"C\"・\"R\"・\"SR\"・\"SSR\"）が付いているわ。IF が条件を判定し、"
                    "合わなければ次の ELIF や ELSE に進むの。"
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
                    "História real — um dia eu coloquei ELSE no topo antes de checar SSR e quase apaguei a espada "
                    "lendária do CEO! A primeira regra que bater vence; ELSE fica sempre no final."
                ),
                en=(
                    "True story — I once put ELSE at the top before checking SSR and almost deleted the CEO's "
                    "legendary sword! First matching rule wins, so ELSE always goes last."
                ),
                ja=(
                    "実話なんだけど、昔 ELSE を一番上に置いて社長の伝説の剣を消しそうになったの！"
                    "最初に一致したルールが勝つから、ELSE は必ず一番下に置こうね！"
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
                    "Regras finais do filtro — \"SSR\" recebe \"LOCK_SSR\", \"R\" e \"SR\" recebem \"KEEP\", e o "
                    "resto (ELSE) recebe \"SELL\". Sem desculpas. Abre o notebook."
                ),
                en=(
                    "Final contract — \"SSR\" gets \"LOCK_SSR\", \"R\" and \"SR\" get \"KEEP\", and everything else "
                    "(ELSE) gets \"SELL\". No excuses. Open the laptop."
                ),
                ja=(
                    "最終仕様よ。\"SSR\" は \"LOCK_SSR\"、\"R\" と \"SR\" は \"KEEP\"、それ以外（ELSE）は \"SELL\"。"
                    "言い訳はなし。ノートPCを開きなさい。"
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
            "O `for item in items:` repete o bloco de dentro uma vez para cada item. Para somar, o total começa "
            "antes do laço (`total = 0`), cresce dentro dele (`total += ...`) e é devolvido depois (`return total`). "
            "Um `if` dentro do laço decide quem entra na soma."
        ),
        en=(
            "`for item in items:` repeats the block inside it once for every item. To add things up, the total "
            "starts before the loop (`total = 0`), grows inside it (`total += ...`) and is returned after it "
            "(`return total`). An `if` inside the loop decides who counts."
        ),
        ja=(
            "`for item in items:` は中のブロックをアイテムごとに1回ずつ繰り返す。合計するときは、total "
            "をループの前で始め（`total = 0`）、中で増やし（`total += ...`）、後で返す（`return total`）。"
            "ループの中の `if` が、誰を合計に入れるかを決める。"
        ),
    ),
    key_syntax=(
        "total = 0\n"
        "for item in items:\n"
        "    if <condition>:\n"
        "        total += item[\"sell_gold\"]\n"
        "return total"
    ),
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
                    "Você escreve a conta uma vez e o `for item in items:` repete para cada item. Tipo auto-battle!"
                ),
                en=(
                    "You write the math once and `for item in items:` repeats it for every item. Like auto-battle!"
                ),
                ja=(
                    "計算は1回書くだけ。`for item in items:` がアイテムごとに繰り返してくれる。オートバトルみたいに！"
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
                    "`total = 0` antes do laço. Dentro, `total += item[\"sell_gold\"]` soma em cima do que já tinha. "
                    "Rastro: 0 → 10 → 35."
                ),
                en=(
                    "`total = 0` before the loop. Inside, `total += item[\"sell_gold\"]` adds on top of what was "
                    "there. Trace: 0 → 10 → 35."
                ),
                ja=(
                    "ループの前に `total = 0`。中で `total += item[\"sell_gold\"]` が今までの値に足していく。流れ：0 "
                    "→ 10 → 35。"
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
                    "Com o `total = 0` dentro do `for`, o placar zera a cada round. Com o `return` dentro, a luta "
                    "acaba no primeiro item."
                ),
                en=(
                    "Put `total = 0` inside the `for` and the score resets every round. Put the `return` inside and "
                    "the fight ends on the first item."
                ),
                ja=(
                    "`total = 0` を `for` の中に置くと、毎ラウンドでスコアがリセット。`return` を中に置くと、"
                    "最初のアイテムで戦闘終了。"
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
                pt_br="Um `if` dentro do `for` decide quem entra na soma. Só os C. Abre o notebook.",
                en=(
                    "An `if` inside the `for` decides who gets into the sum. Only the C items. Open the notebook."
                ),
                ja="`for` の中の `if` が、誰を合計に入れるかを決める。Cだけよ。ノートPCを開いて。",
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
            "linha culpada e rode tudo de novo."
        ),
        en=(
            "A test is a known input plus the expected result. One green alone proves nothing: test different cases "
            "(full, no SSR, empty). Every ✗ is a clue: compare Expected and Got, change only the guilty line and run "
            "everything again."
        ),
        ja=(
            "テストとは、決まった入力と期待する結果のセット。緑が1つだけでは何も証明できないから、"
            "別のケース（全部・SSRなし・空）も試す。✗ はヒント。期待値と実際の値を比べて、犯人の行だけ直し、"
            "全部もう一度実行する。"
        ),
    ),
    key_syntax=(
        "assert count_ssr(full_bag) == 1\n"
        "assert count_ssr(no_ssr_bag) == 0\n"
        "assert count_ssr([]) == 0"
    ),
    slides=(
        MangaPanelSlide(
            image_tag="manga ch00_p9_test_case",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading=line(
                pt_br="\"Funcionou na minha máquina\"",
                en="\"It worked on my machine\"",
                ja="「私のPCでは動いた」",
            ),
            caption=line(
                pt_br="Um teste é a entrada conhecida mais o resultado esperado. Se o obtido bater, ✓.",
                en="A test is a known input plus the expected result. If what you get matches, ✓.",
                ja="テストとは、決まった入力と期待する結果。実際の値が一致したら ✓。",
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
                en=(
                    "You have to test different cases (full, no SSR, empty), because each bug only shows up in some."
                ),
                ja="別のケース（全部・SSRなし・空）も試さなきゃ。バグは一部のケースでしか出てこないから。",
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
                    "Obteve 0 quando esperava 1? A condição está errada. Somou só o 1º item? O `return` está dentro "
                    "do `for`."
                ),
                en=(
                    "Got 0 when you expected 1? The condition is wrong. Only added the 1st item? The `return` is "
                    "inside the `for`."
                ),
                ja=(
                    "1のはずが0？条件が間違ってる。最初のアイテムしか足されてない？`return` が `for` の中にある。"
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
        ),
    ),
)

CH00_ENTRIES = (CH00_ALGO_ENTRY, CH00_LOOP_ENTRY, CH00_TESTING_ENTRY)
